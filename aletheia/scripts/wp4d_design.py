"""WP4d: information-driven experiment selection for the H0-vs-H2 question.

The proposal's experiment selector chooses interventions that discriminate
between candidate dynamics.  Here we score candidate sequences by the Fisher
information they carry about the anomaly strength eps (evaluated at eps = 0
under a tomography fit from earlier, non-blinded data), keep the most
informative ones and compare the resulting sensitivity with a random design
at the same shot budget.  Unblinded, separate from WP4b.

    PYTHONPATH=src python scripts/wp4d_design.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import torch
from torch.func import functional_call, jvp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from wp4b_blind_anomaly import NonlinearTomography, fit_h0_h2, lbfgs, total_loglik, wald_se  # noqa: E402

from aletheia import models as Mo  # noqa: E402
from aletheia.platforms import platform_A  # noqa: E402

torch.set_default_dtype(torch.float64)


def final_only(d):
    """Keep only the last prefix of each sequence (one measurement setting)."""
    T = d["mask"].shape[1]
    idx = torch.arange(T)[None, :] == d["lengths"][:, None]
    d = dict(d)
    d["mask"] = idx
    return d


def fisher_scores(h2, types, params, lengths, shots):
    names = [n for n, _ in h2.named_parameters()]
    base = {n: p.detach() for n, p in h2.named_parameters()}
    tangent = {n: torch.zeros_like(p) for n, p in base.items()}
    tangent["eps"] = torch.ones_like(base["eps"])

    def f(prm):
        return functional_call(h2, prm, (types, params, lengths)).exp()

    p, dp = jvp(f, (base,), (tangent,))
    idx = lengths
    p = p[torch.arange(len(idx)), idx]       # (B, C, O)
    dp = dp[torch.arange(len(idx)), idx]
    return (shots * (dp**2 / p.clamp(min=1e-9)).sum((1, 2))).numpy()


def fit_alternating(d, rounds=3):
    """fit_h0_h2 plus alternating re-polishes: H0 is restarted from H2's
    nuisance parameters (eps dropped) and H2 from the better H0, so that the
    likelihood ratio is not inflated by H0 stopping in a worse basin."""
    h0, h2 = fit_h0_h2(d)
    P = platform_A()
    for _ in range(rounds):
        l0, l2 = total_loglik(h0, d), total_loglik(h2, d)
        c0 = Mo.AffineTomography(P)
        c0.load_state_dict({k: v for k, v in h2.state_dict().items() if k != "eps"}, strict=False)
        lbfgs(c0, d)
        improved = False
        if total_loglik(c0, d) > l0 + 1e-6:
            h0, improved = c0, True
            c2 = NonlinearTomography(P, h0.state_dict())
            lbfgs(c2, d)
            if total_loglik(c2, d) > l2:
                h2 = c2
        if not improved:
            break
    if total_loglik(h2, d) < total_loglik(h0, d):     # H2 nests H0
        h2 = NonlinearTomography(P, h0.state_dict())
    return h0, h2


def fit_h2_gauge_fixed(h0, d):
    """H2 fitted only along directions that the data constrain under H0.

    The tomography model has exact gauge freedoms (H0's likelihood is flat
    along them), but the nonlinear term is written in the model's own frame,
    so an unrestricted H2 fit can move along gauge directions and gain
    likelihood that has nothing to do with eps.  Here the H0 parameters may
    move only in the span of the Hessian's well-determined eigenvectors at the
    H0 optimum, which pins the frame to H0's.  Returns (eps_hat, se, loglik)."""
    from torch.func import functional_call, hessian
    names = [n for n, _ in h0.named_parameters()]
    base = {n: p.detach() for n, p in h0.named_parameters()}
    sizes = [base[n].numel() for n in names]
    vec0 = torch.cat([base[n].reshape(-1) for n in names])

    def unflat(vec):
        out, i = {}, 0
        for n, k in zip(names, sizes):
            out[n] = vec[i:i + k].reshape(base[n].shape)
            i += k
        return out

    args = (d["types"], d["params"], d["lengths"])
    m = d["mask"][..., None, None].to(vec0.dtype)

    def nll0(vec):
        return -(d["counts"] * functional_call(h0, unflat(vec), args) * m).sum()

    H = hessian(nll0)(vec0)
    ev, U = torch.linalg.eigh(0.5 * (H + H.T))
    N = U[:, ev > 1e-7 * ev.abs().max()]
    h2 = NonlinearTomography(platform_A(), h0.state_dict())

    def nll2(theta):
        prm = unflat(vec0 + N @ theta[:-1])
        prm["eps"] = theta[-1]
        return -(d["counts"] * functional_call(h2, prm, args) * m).sum()

    theta = torch.zeros(N.shape[1] + 1, requires_grad=True)
    opt = torch.optim.LBFGS([theta], lr=1.0, max_iter=400, history_size=50, line_search_fn="strong_wolfe",
                            tolerance_grad=1e-11, tolerance_change=1e-15)

    def closure():
        opt.zero_grad()
        loss = nll2(theta) / (d["counts"] * m).sum()
        loss.backward()
        return loss

    opt.step(closure)
    th = theta.detach()
    Hh = hessian(nll2)(th)
    cov = torch.linalg.pinv(0.5 * (Hh + Hh.T))
    return float(th[-1]), float(torch.sqrt(cov[-1, -1].clamp(min=0))), float(-nll2(th)), int(N.shape[1])


def run_design(P, types, params, lengths, shots, rng):
    states = P.simulate(types, params, lengths)
    probs = P.probs(states)
    flat = probs.reshape(-1, P.n_out).numpy()
    counts = np.stack([rng.multinomial(shots, q / q.sum()) for q in flat]).reshape(probs.shape)
    T = types.shape[1] + 1
    mask = torch.arange(T)[None, :] == lengths[:, None]
    return {"types": types, "params": params, "lengths": lengths, "counts": torch.as_tensor(counts, dtype=torch.float64),
            "mask": mask, "shots": shots}


def main():
    torch.set_num_threads(2)
    out = Path("results/wp4")
    rng = np.random.default_rng(2028)
    shots, n_design, pool = 50, 2000, 30000
    # 1. pilot data (eps = 0) -> H0 fit used to plan the experiment
    P0 = platform_A()
    pilot = P0.dataset(1500, (0, 8), shots, rng)
    h0, _ = fit_h0_h2(pilot)
    h2_plan = NonlinearTomography(P0, h0.state_dict())
    # 2. candidate pool and scores
    ty, pa, le = P0.sample_sequences(pool, (1, 8), rng)
    scores = fisher_scores(h2_plan, ty, pa, le, shots)
    top = np.argsort(scores)[::-1][:n_design]
    rnd = rng.choice(pool, n_design, replace=False)
    res = {"pool": pool, "n_design": n_design, "shots_per_context": shots,
           "mean_fisher_random": float(scores[rnd].mean()), "mean_fisher_designed": float(scores[top].mean())}
    # characterise the designed sequences
    wait = P0.gate_names.index("WAIT")
    def describe(ix):
        t, p, l = ty[ix], pa[ix], le[ix]
        valid = torch.arange(t.shape[1])[None, :] < l[:, None]
        total_wait = (p * ((t == wait) & valid)).sum(1)
        return {"mean_length": float(l.double().mean()), "mean_total_wait": float(total_wait.mean()),
                "frac_actions_wait": float(((t == wait) & valid).sum() / valid.sum())}
    res["random_design_profile"] = describe(torch.as_tensor(rnd.copy()))
    res["designed_profile"] = describe(torch.as_tensor(top.copy()))
    # 3. run both designs on the true platform for several eps, fit, compare SE
    rows = []
    for eps in (0.0, 0.01, 0.03):
        P = platform_A(anomaly_eps=eps)
        for name, ix in (("random", rnd), ("designed", top)):
            ix = torch.as_tensor(ix.copy())
            d = run_design(P, ty[ix], pa[ix], le[ix], shots, rng)
            a0, a2 = fit_h0_h2(d)
            l0 = total_loglik(a0, d)
            lr = 2 * (total_loglik(a2, d) - l0)
            se = wald_se(a2, d)
            e_gf, se_gf, l2_gf, k = fit_h2_gauge_fixed(a0, d)
            rows.append({"eps_true": eps, "design": name, "eps_hat": float(a2.eps), "se": se, "LR": lr,
                         "eps_hat_gauge_fixed": e_gf, "se_gauge_fixed": se_gf, "LR_gauge_fixed": 2 * (l2_gf - l0),
                         "n_identified_directions": k})
            print(rows[-1], flush=True)
    # 4. null calibration: fresh eps = 0 data sets on each design
    calib = []
    for rep in range(6):
        for name, ix in (("random", rnd), ("designed", top)):
            ix = torch.as_tensor(ix.copy())
            d = run_design(P0, ty[ix], pa[ix], le[ix], shots, rng)
            a0, a2 = fit_h0_h2(d)
            l0 = total_loglik(a0, d)
            e_gf, se_gf, l2_gf, k = fit_h2_gauge_fixed(a0, d)
            calib.append({"rep": rep, "design": name, "eps_hat": float(a2.eps), "LR": 2 * (total_loglik(a2, d) - l0),
                          "eps_hat_gauge_fixed": e_gf, "se_gauge_fixed": se_gf, "LR_gauge_fixed": 2 * (l2_gf - l0)})
            print("null", calib[-1], flush=True)
    res["null_calibration"] = calib
    for name in ("random", "designed"):
        for key in ("LR", "LR_gauge_fixed"):
            lrs = np.array([c[key] for c in calib if c["design"] == name])
            res[f"null_{key}_mean_{name}"] = float(lrs.mean())          # chi2_1 => 1
            res[f"null_{key}_frac_gt_3.84_{name}"] = float((lrs > 3.84).mean())
    res["note_alternating_refits"] = ("An earlier run re-polished H0 from H2's nuisance parameters (3 alternations); "
                                      "the LR did not change (8.83 and 5.64 for the first two null fits), so H0 "
                                      "non-convergence is not the cause of large null LRs.")
    res["runs"] = rows
    se_r = np.mean([r["se_gauge_fixed"] for r in rows if r["design"] == "random"])
    se_d = np.mean([r["se_gauge_fixed"] for r in rows if r["design"] == "designed"])
    res["se_ratio_random_over_designed"] = float(se_r / se_d)
    res["equivalent_shot_multiplier"] = float((se_r / se_d) ** 2)
    (out / "wp4d_design.json").write_text(json.dumps(res, indent=1))
    print(json.dumps({k: v for k, v in res.items() if k != "runs"}, indent=1))


if __name__ == "__main__":
    main()
