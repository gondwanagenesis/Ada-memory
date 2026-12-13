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
            lr_single = 2 * (total_loglik(a2, d) - total_loglik(a0, d))
            a0, a2 = fit_alternating(d)
            lr = 2 * (total_loglik(a2, d) - total_loglik(a0, d))
            se = wald_se(a2, d)
            rows.append({"eps_true": eps, "design": name, "eps_hat": float(a2.eps), "se": se, "LR": lr,
                         "LR_single_pass_fit": lr_single})
            print(rows[-1], flush=True)
    # 4. null calibration: fresh eps = 0 data sets on each design
    calib = []
    for rep in range(6):
        for name, ix in (("random", rnd), ("designed", top)):
            ix = torch.as_tensor(ix.copy())
            d = run_design(P0, ty[ix], pa[ix], le[ix], shots, rng)
            a0, a2 = fit_alternating(d)
            calib.append({"rep": rep, "design": name, "eps_hat": float(a2.eps),
                          "LR": 2 * (total_loglik(a2, d) - total_loglik(a0, d))})
            print("null", calib[-1], flush=True)
    res["null_calibration"] = calib
    for name in ("random", "designed"):
        lrs = np.array([c["LR"] for c in calib if c["design"] == name])
        res[f"null_LR_mean_{name}"] = float(lrs.mean())      # chi2_1 => 1
        res[f"null_frac_LR_gt_3.84_{name}"] = float((lrs > 3.84).mean())
    res["runs"] = rows
    se_r = np.mean([r["se"] for r in rows if r["design"] == "random"])
    se_d = np.mean([r["se"] for r in rows if r["design"] == "designed"])
    res["se_ratio_random_over_designed"] = float(se_r / se_d)
    res["equivalent_shot_multiplier"] = float((se_r / se_d) ** 2)
    (out / "wp4d_design.json").write_text(json.dumps(res, indent=1))
    print(json.dumps({k: v for k, v in res.items() if k != "runs"}, indent=1))


if __name__ == "__main__":
    main()
