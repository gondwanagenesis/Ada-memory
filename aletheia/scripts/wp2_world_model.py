"""WP2: predictive world models vs tomography and classical baselines.

    PYTHONPATH=src python scripts/wp2_world_model.py --platform A [--quick]

Per platform: generate train/val/test data (counts only), train the learned
models (RSSM-style latent dynamics, JEPA-style), a GST-style tomography MLE,
classical finite-state models of increasing size and two lookup baselines,
then evaluate on in-distribution, longer-sequence and unseen-parameter tests.
Saves results/wp2/<platform>/metrics.json and model weights for WP4.
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import numpy as np
import torch

from aletheia import models as Mo
from aletheia.platforms import platform_A, platform_B, platform_C

PLATFORMS = {"A": platform_A, "B": platform_B, "C": platform_C}

CONFIG = {
    # n_train, shots, rssm (zdim, steps, seeds), jepa (steps, seeds), classical Ks
    "A": dict(n_train=8000, shots=50, zdim=16, rssm_steps=4000, seeds=3, jepa_steps=2500, jepa_seeds=2, Ks=[2, 4, 8, 16, 32]),
    "B": dict(n_train=8000, shots=50, zdim=16, rssm_steps=4000, seeds=3, jepa_steps=2500, jepa_seeds=1, Ks=[4, 16, 32]),
    "C": dict(n_train=12000, shots=50, zdim=32, rssm_steps=5000, seeds=3, jepa_steps=0, jepa_seeds=0, Ks=[16, 64]),
}


def make_data(P, cfg, seed=0):
    rng = np.random.default_rng(seed)
    return {
        "train": P.dataset(cfg["n_train"], (0, 8), cfg["shots"], rng),
        "val": P.dataset(1000, (0, 8), cfg["shots"], rng),
        "test_id": P.dataset(2000, (0, 8), cfg["shots"], rng),
        "test_long": P.dataset(1000, (12, 24), cfg["shots"], rng),
        "test_param": P.dataset(2000, (1, 8), cfg["shots"], rng, param_mode="test"),
    }


def strip(ev):
    return {k: v for k, v in ev.items() if k != "reliability"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--platform", default="A")
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--threads", type=int, default=1)
    ap.add_argument("--polish-tomography", action="store_true",
                    help="re-fit the tomography baseline with Adam + full-batch L-BFGS and update metrics")
    args = ap.parse_args()
    torch.set_num_threads(args.threads)
    if args.polish_tomography:
        P = PLATFORMS[args.platform]()
        out = Path("results/wp2") / P.name
        data = torch.load(out / "data.pt")
        results = json.loads((out / "metrics.json").read_text())
        t0 = time.time()
        tomo = Mo.AffineTomography(P)
        Mo.train(tomo, data["train"], steps=1500, lr=1e-2, val=data["val"], log_every=500)
        Mo.lbfgs_polish(tomo, data["train"])
        r = {"n_params": Mo.n_params(tomo), "train_s": round(time.time() - t0, 1), "fit": "Adam 1500 + full-batch L-BFGS"}
        for t in ["test_id", "test_long", "test_param"]:
            ev = Mo.evaluate(tomo, data[t])
            r[t] = strip(ev)
            if t == "test_id":
                r["reliability"] = ev["reliability"]
        results["models"]["tomography_adam_only"] = results["models"].get("tomography")
        results["models"]["tomography"] = r
        torch.save(tomo.state_dict(), out / "models" / "tomography.pt")
        (out / "metrics.json").write_text(json.dumps(results, indent=1))
        print(P.name, "tomography polished:", {t: round(r[t]["excess_nll"], 5) for t in ["test_id", "test_long", "test_param"]})
        return
    cfg = dict(CONFIG[args.platform])
    if args.quick:
        cfg.update(n_train=2000, rssm_steps=300, seeds=1, jepa_steps=200, jepa_seeds=min(1, cfg["jepa_seeds"]), Ks=cfg["Ks"][:1])
    P = PLATFORMS[args.platform]()
    out = Path("results/wp2") / P.name
    (out / "models").mkdir(parents=True, exist_ok=True)
    data = make_data(P, cfg)
    torch.save({k: {kk: vv for kk, vv in v.items()} for k, v in data.items()}, out / "data.pt")
    n_types, n_ctx, n_out = len(P.gate_names), len(P.contexts), P.n_out
    tests = ["test_id", "test_long", "test_param"]
    results = {"platform": P.name, "config": cfg, "models": {}}

    def record(name, model, t0, extra=None):
        r = {"n_params": Mo.n_params(model), "train_s": round(time.time() - t0, 1)}
        for t in tests:
            ev = Mo.evaluate(model, data[t])
            r[t] = strip(ev)
            if t == "test_id":
                r["reliability"] = ev["reliability"]
        if extra:
            r.update(extra)
        results["models"][name] = r
        print(f"[{P.name}] {name:16s} params={r['n_params']:7d} " + " ".join(
            f"{t}: xNLL={r[t]['excess_nll']:.4f} TV={r[t]['tv_to_truth']:.3f}" for t in tests), flush=True)
        (out / "metrics.json").write_text(json.dumps(results, indent=1))

    t0 = time.time()
    for b in (Mo.MarginalBaseline(), Mo.LastActionBaseline()):
        b.fit(data["train"])
        record(b.kind, b, t0)

    t0 = time.time()
    tomo = Mo.AffineTomography(P)
    Mo.train(tomo, data["train"], steps=1500 if not args.quick else 200, lr=1e-2, val=data["val"], log_every=500)
    record("tomography", tomo, t0)
    torch.save(tomo.state_dict(), out / "models" / "tomography.pt")

    for K in cfg["Ks"]:
        t0 = time.time()
        m = Mo.ClassicalFSM(n_types, n_ctx, n_out, K=K)
        Mo.train(m, data["train"], steps=2500 if not args.quick else 200, lr=5e-3, val=data["val"], log_every=1000)
        record(f"classical_K{K}", m, t0, {"K": K})

    for s in range(cfg["seeds"]):
        t0 = time.time()
        m = Mo.LatentWorldModel(n_types, n_ctx, n_out, zdim=cfg["zdim"])
        Mo.train(m, data["train"], steps=cfg["rssm_steps"], lr=2e-3, seed=s, val=data["val"], log_every=1000)
        record(f"rssm_seed{s}", m, t0, {"seed": s})
        torch.save(m.state_dict(), out / "models" / f"rssm_seed{s}.pt")

    for s in range(cfg["jepa_seeds"]):
        t0 = time.time()
        m = Mo.JEPAWorldModel(n_types, n_ctx, n_out, zdim=cfg["zdim"], hid=128)
        Mo.train(m, data["train"], steps=cfg["jepa_steps"], lr=2e-3, seed=100 + s, val=data["val"], log_every=1000)
        record(f"jepa_seed{s}", m, t0, {"seed": s})
        torch.save(m.state_dict(), out / "models" / f"jepa_seed{s}.pt")

    # seed-ensemble of RSSMs: average predicted probabilities
    class Ensemble:
        kind = "ensemble"

        def __init__(self, ms):
            self.ms = ms

        def logp(self, *a):
            return torch.log(torch.stack([m.logp(*a).exp() for m in self.ms]).mean(0))

    ms = []
    for s in range(cfg["seeds"]):
        m = Mo.LatentWorldModel(n_types, n_ctx, n_out, zdim=cfg["zdim"])
        m.load_state_dict(torch.load(out / "models" / f"rssm_seed{s}.pt"))
        ms.append(m)
    if len(ms) > 1:
        record("rssm_ensemble", Ensemble(ms), time.time())
        # epistemic spread vs error: does ensemble disagreement flag extrapolation?
        spread = {}
        with torch.no_grad():
            for t in tests:
                d = data[t]
                ps = torch.stack([m.logp(d["types"], d["params"], d["lengths"]).exp() for m in ms])
                sel = d["mask"][..., None].expand(-1, -1, ps.shape[3])
                sd = ps.std(0).mean(-1)[sel]
                err = (0.5 * (ps.mean(0) - d["true_probs"]).abs().sum(-1))[sel]
                spread[t] = {"mean_ensemble_sd": sd.mean().item(),
                             "spearman_sd_vs_error": float(np.corrcoef(np.argsort(np.argsort(sd.numpy())), np.argsort(np.argsort(err.numpy())))[0, 1])}
        results["ensemble_uncertainty"] = spread
    (out / "metrics.json").write_text(json.dumps(results, indent=1))
    print("done", P.name)


if __name__ == "__main__":
    main()
