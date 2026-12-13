"""WP4b: blinded injection of a state-dependent (nonlinear) term.

Stage 1 (--generate): draws 8 hidden anomaly strengths eps from OS entropy,
    simulates platform A with a state-dependent z-precession during WAIT
    (phi = eps * tau * <Z>, the kind of term H2 refers to), saves the datasets
    as D1..D8 (discovery + replication halves) and writes the key to
    results/wp4b/sealed/key.json.  Only the SHA-256 of the key is printed.
Stage 2 (--analyse): never opens the key.  For each dataset runs the
    pre-registered tests (prereg/WP4b_preregistration.md) and writes calls.
Stage 3 (--unblind): opens the key and scores the calls.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path

import numpy as np
import torch
from scipy import stats

from aletheia import models as Mo
from aletheia.platforms import platform_A

torch.set_default_dtype(torch.float64)
OUT = Path("results/wp4b")
SEALED = OUT / "sealed"
N_DATASETS = 8
N_HALF = 4000
SHOTS = 50


class NonlinearTomography(Mo.AffineTomography):
    """H2: H0 plus a state-dependent precession about z during WAIT."""

    def __init__(self, platform, h0_state=None):
        super().__init__(platform)
        if h0_state is not None:
            self.load_state_dict(h0_state, strict=False)
        self.eps = torch.nn.Parameter(torch.zeros(()))
        self.wait = platform.gate_names.index("WAIT")

    def states(self, types, params, lengths):
        B, L = types.shape
        v = torch.cat([torch.ones(1), self.v0]).expand(B, -1)
        vs = [v]
        for t in range(L):
            R = self.action_ptms(types[:, t], params[:, t])
            nv = torch.einsum("bij,bj->bi", R, v)
            m = (types[:, t] == self.wait).to(nv.dtype)
            phi = self.eps * params[:, t] * nv[:, 3] * m
            x, y = nv[:, 1], nv[:, 2]
            nv = torch.stack([nv[:, 0], torch.cos(phi) * x - torch.sin(phi) * y,
                              torch.sin(phi) * x + torch.cos(phi) * y, nv[:, 3]], 1)
            v = torch.where((t < lengths)[:, None], nv, v)
            vs.append(v)
        return torch.stack(vs, 1)


def total_loglik(model, d):
    with torch.no_grad():
        lp = model.logp(d["types"], d["params"], d["lengths"])
    m = d["mask"][..., None, None].to(lp.dtype)
    return float((d["counts"] * lp * m).sum())


def per_sequence_nll(model, d):
    with torch.no_grad():
        lp = model.logp(d["types"], d["params"], d["lengths"])
    m = d["mask"][..., None, None].to(lp.dtype)
    return -(d["counts"] * lp * m).sum((1, 2, 3)).numpy()


def generate():
    SEALED.mkdir(parents=True, exist_ok=True)
    seed = int.from_bytes(os.urandom(8), "little")
    rng = np.random.default_rng(seed)
    n_null = 3
    mags = np.exp(rng.uniform(np.log(1e-3), np.log(1e-1), N_DATASETS - n_null))
    eps = np.concatenate([np.zeros(n_null), mags * rng.choice([-1, 1], N_DATASETS - n_null)])
    rng.shuffle(eps)
    key = {f"D{i+1}": float(e) for i, e in enumerate(eps)}
    key["_seed"] = seed  # lets anyone regenerate the datasets after unblinding
    for i, e in enumerate(eps):
        P = platform_A(anomaly_eps=float(e))
        drng = np.random.default_rng(rng.integers(1 << 62))
        halves = {h: P.dataset(N_HALF, (0, 8), SHOTS, drng) for h in ("discovery", "replication")}
        for h in halves.values():  # strip ground truth before saving
            h.pop("true_states"), h.pop("true_probs")
        torch.save(halves, OUT / f"D{i+1}.pt")
    blob = json.dumps(key, sort_keys=True).encode()
    (SEALED / "key.json").write_bytes(blob)
    digest = hashlib.sha256(blob).hexdigest()
    (OUT / "key_sha256.txt").write_text(digest + "\n")
    print("generated", N_DATASETS, "datasets; key sha256:", digest)


def _nll_full(model, d):
    lp = model.logp(d["types"], d["params"], d["lengths"])
    m = d["mask"][..., None, None].to(lp.dtype)
    return -(d["counts"] * lp * m).sum() / (d["counts"] * m).sum()


def lbfgs(model, d, iters=400):
    opt = torch.optim.LBFGS([p for p in model.parameters()], lr=1.0, max_iter=iters, history_size=50,
                            line_search_fn="strong_wolfe", tolerance_grad=1e-11, tolerance_change=1e-15)

    def closure():
        opt.zero_grad()
        loss = _nll_full(model, d)
        loss.backward()
        return loss

    opt.step(closure)
    return model


def fit_h0_h2(d, warm_steps=800):
    """Exact (full-batch) maximum-likelihood fits of the nested models."""
    P = platform_A()
    h0 = Mo.AffineTomography(P)
    Mo.train(h0, d, steps=warm_steps, lr=1e-2, verbose=False, seed=0)   # reach the basin
    lbfgs(h0, d)
    h2 = NonlinearTomography(P, h0.state_dict())
    lbfgs(h2, d)
    return h0, h2


def wald_se(h2, d):
    """Standard error of eps from the observed information (full Hessian of
    the total negative log-likelihood over all model parameters)."""
    from torch.func import functional_call, hessian

    names = [n for n, _ in h2.named_parameters()]
    base = {n: p.detach() for n, p in h2.named_parameters()}
    sizes = [base[n].numel() for n in names]
    vec0 = torch.cat([base[n].reshape(-1) for n in names])

    def f(vec):
        out, i = {}, 0
        for n, k in zip(names, sizes):
            out[n] = vec[i:i + k].reshape(base[n].shape)
            i += k
        lp = functional_call(h2, out, (d["types"], d["params"], d["lengths"]))
        m = d["mask"][..., None, None].to(lp.dtype)
        return -(d["counts"] * lp * m).sum()

    Hm = hessian(f)(vec0)
    idx = sum(sizes[: names.index("eps")])
    Hm = 0.5 * (Hm + Hm.T)
    # The tomography model has exact gauge freedoms (null directions of the
    # Hessian).  Pseudo-invert on the well-determined eigenspace only.
    ev, U = torch.linalg.eigh(Hm)
    keep = ev > 1e-7 * ev.abs().max()
    cov = (U[:, keep] / ev[keep]) @ U[:, keep].T
    return float(torch.sqrt(cov[idx, idx].clamp(min=0)))


def analyse(rssm_steps=2500, only=None, tag="all"):
    calls = {}
    for i in (only if only is not None else range(N_DATASETS)):
        name = f"D{i+1}"
        halves = torch.load(OUT / f"{name}.pt")
        row = {}
        for h in ("discovery", "replication"):
            d = halves[h]
            h0, h2 = fit_h0_h2(d)
            lr_stat = 2 * (total_loglik(h2, d) - total_loglik(h0, d))
            se = wald_se(h2, d)
            eps_hat = float(h2.eps)
            row[h] = {"LR": lr_stat, "p_LR": float(stats.chi2.sf(max(lr_stat, 0), 1)), "eps_hat": eps_hat,
                      "eps_se": se, "eps_ci95": [eps_hat - 1.96 * se, eps_hat + 1.96 * se]}
        # model-agnostic test: generic world model trained on discovery half vs
        # linear theory (H0 fit on discovery) on the replication half
        dd, dr = halves["discovery"], halves["replication"]
        P = platform_A()
        h0d = Mo.AffineTomography(P)
        Mo.train(h0d, dd, steps=800, lr=1e-2, verbose=False)
        lbfgs(h0d, dd)
        wm = Mo.LatentWorldModel(len(P.gate_names), 3, 2, zdim=16)
        Mo.train(wm, dd, steps=rssm_steps, lr=2e-3, verbose=False, seed=3)
        diff = per_sequence_nll(h0d, dr) - per_sequence_nll(wm, dr)  # >0: generic model better
        t, p_two = stats.ttest_1samp(diff, 0.0)
        p_one = float(p_two / 2 if t > 0 else 1 - p_two / 2)
        row["agnostic"] = {"mean_nll_gain_per_seq": float(diff.mean()), "t": float(t), "p_one_sided": p_one}
        disc, rep = row["discovery"], row["replication"]
        row["call_parametric"] = bool(disc["p_LR"] < 1e-3 and rep["p_LR"] < 1e-3 and np.sign(disc["eps_hat"]) == np.sign(rep["eps_hat"]))
        row["call_agnostic"] = bool(p_one < 1e-3)
        # combined 95% bound from both halves (inverse-variance weighted)
        w = np.array([1 / disc["eps_se"] ** 2, 1 / rep["eps_se"] ** 2])
        e = np.array([disc["eps_hat"], rep["eps_hat"]])
        comb = float((w * e).sum() / w.sum())
        comb_se = float(1 / np.sqrt(w.sum()))
        row["eps_combined"] = comb
        row["eps_combined_ci95"] = [comb - 1.96 * comb_se, comb + 1.96 * comb_se]
        row["abs_eps_upper95"] = float(abs(comb) + 1.96 * comb_se)
        calls[name] = row
        print(name, "parametric call:", row["call_parametric"], "agnostic call:", row["call_agnostic"],
              f"eps={comb:.2e}±{1.96*comb_se:.1e}", f"agnostic gain={diff.mean():.3f} p={p_one:.1e}", flush=True)
        (OUT / f"calls_{tag}.json").write_text(json.dumps(calls, indent=1))
    return calls


def unblind():
    blob = (SEALED / "key.json").read_bytes()
    digest = hashlib.sha256(blob).hexdigest()
    committed = (OUT / "key_sha256.txt").read_text().strip()
    key = json.loads(blob)
    calls = {}
    for f in sorted(OUT.glob("calls_*.json")):
        calls.update(json.loads(f.read_text()))
    (OUT / "calls.json").write_text(json.dumps(calls, indent=1))
    rows = []
    for name, eps in key.items():
        if name.startswith("_"):
            continue
        c = calls[name]
        lo, hi = c["eps_combined_ci95"]
        rows.append({"dataset": name, "eps_true": eps, "eps_combined": c["eps_combined"], "ci95": [lo, hi],
                     "covered": lo <= eps <= hi, "call_parametric": c["call_parametric"], "call_agnostic": c["call_agnostic"],
                     "truth_anomalous": eps != 0.0})
    summary = {
        "key_hash_matches_commitment": digest == committed,
        "rows": sorted(rows, key=lambda r: abs(r["eps_true"])),
        "false_positives_parametric": sum(r["call_parametric"] and not r["truth_anomalous"] for r in rows),
        "false_positives_agnostic": sum(r["call_agnostic"] and not r["truth_anomalous"] for r in rows),
        "detected_parametric": sum(r["call_parametric"] and r["truth_anomalous"] for r in rows),
        "detected_agnostic": sum(r["call_agnostic"] and r["truth_anomalous"] for r in rows),
        "n_anomalous": sum(r["truth_anomalous"] for r in rows),
        "ci_coverage": sum(r["covered"] for r in rows) / len(rows),
    }
    (OUT / "unblinded.json").write_text(json.dumps(summary, indent=1))
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--generate", action="store_true")
    ap.add_argument("--analyse", action="store_true")
    ap.add_argument("--unblind", action="store_true")
    ap.add_argument("--threads", type=int, default=2)
    ap.add_argument("--only", default=None, help="comma-separated dataset numbers, e.g. 1,2")
    a = ap.parse_args()
    torch.set_num_threads(a.threads)
    OUT.mkdir(parents=True, exist_ok=True)
    if a.generate:
        generate()
    if a.analyse:
        only = [int(x) - 1 for x in a.only.split(",")] if a.only else None
        analyse(only=only, tag=a.only.replace(",", "-") if a.only else "all")
    if a.unblind:
        unblind()
