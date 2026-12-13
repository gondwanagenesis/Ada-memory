"""WP3c: breadth-first protocol search inside the learned model, with
predictive-state deduplication.

WP3b showed that the learned lab model scores the (withheld) exchange
protocol at ~0.99 and above every random sequence, yet beam search and CEM
fail: the objective is a needle surrounded by a 0.75 plateau.  The exact
search succeeds by merging identical lab states.  Here the same is done with
the learned model only: two action prefixes are merged when the model predicts
the same observations for them now and after a few probe actions (the
predictive-state equivalence of the proposal, section 04, coarse-grained to
the observation grid).  No simulator state is used during the search; the
exact simulator only verifies the final candidates.

    PYTHONPATH=src python scripts/wp3c_model_bfs.py   # needs results/wp3/lab_model.pt
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from wp3_inverse_search import (Lab, LabWorldModel, act_label, build_alphabet, lab_observations,  # noqa: E402
                                make_programs, objective_np)

from aletheia.lab6 import random_V  # noqa: E402

OUT = Path("results/wp3")
torch.set_default_dtype(torch.float32)
PROBES = ["UNRUN", "RUN", "X(F)", "CX(M,P)"]
CHUNK = 4096


@torch.no_grad()
def predictions(model, lab, Z):
    """Z (N, P, zd) -> outcome probs (N, P, 64), return prob (N, P)."""
    lm, lr = model.heads(Z)
    return lm.exp(), lr.exp()[..., 0]


@torch.no_grad()
def step_all(model, Z, a, prog):
    N, P, zd = Z.shape
    return model.step(Z.reshape(-1, zd), torch.full((N * P,), a, dtype=torch.long), prog.repeat(N)).reshape(N, P, zd)


@torch.no_grad()
def signature(model, lab, Z, probe_ids, prog, W):
    """64+64-bit hash of quantised predictions now and after each probe."""
    parts = []
    for Zp in [Z] + [step_all(model, Z, a, prog) for a in probe_ids]:
        pm, pr = predictions(model, lab, Zp)
        parts.append(torch.round(pm * 2).to(torch.int64).reshape(len(Z), -1))   # outcome probs on {0, 1/2, 1}
        parts.append(torch.round(pr * 4).to(torch.int64).reshape(len(Z), -1))   # return on {0, 1/4, 1/2, 1}
    q = torch.cat(parts, 1).numpy()
    return (q @ W[0][: q.shape[1]]).astype(np.int64), (q @ W[1][: q.shape[1]]).astype(np.int64)


@torch.no_grad()
def objective(model, lab, Z):
    pm, pr = predictions(model, lab, Z)
    tot = torch.zeros(len(Z))
    for i in range(lab.P):
        g = torch.as_tensor(sorted(lab.goal_set[i]))
        tot += pm[:, i][:, g].sum(-1) * pr[:, i]
    return (tot / lab.P).numpy()


def main(max_depth=5, cap=400000):
    torch.set_num_threads(2)
    t0 = time.time()
    lab = Lab(make_programs(), build_alphabet(include_swap=False, include_channels=True))
    nA, P = len(lab.alphabet), lab.P
    idx = {act_label(a): k for k, a in enumerate(lab.alphabet)}
    model = LabWorldModel(nA, P)
    sd = torch.load(OUT / "lab_model.pt")
    model.load_state_dict({k: v.float() for k, v in sd.items()})
    model.eval()
    prog = torch.arange(P)
    probe_ids = [idx[p] for p in PROBES]
    rng = np.random.default_rng(0)
    W = (rng.integers(1, 2**61, 200000, dtype=np.int64), rng.integers(1, 2**61, 200000, dtype=np.int64))

    Z = model.init(prog)[None].detach()                          # (1, P, zd)
    layers = [(None, None)]                                      # (parent, action) per frontier state
    res = {"probes": PROBES, "layers": []}
    found = []
    for d in range(1, max_depth + 1):
        last = d == max_depth
        newZ, par, act, keys, best = [], [], [], set(), []
        n_exp = 0
        for s in range(0, len(Z), CHUNK):
            Zc = Z[s:s + CHUNK]
            for a in range(nA):
                Za = step_all(model, Zc, a, prog)
                n_exp += len(Za)
                obj = objective(model, lab, Za)
                hit = np.flatnonzero(obj > 0.9)
                for h in hit:
                    best.append((float(obj[h]), s + int(h), a))
                if last:
                    continue
                h1, h2 = signature(model, lab, Za, probe_ids, prog, W)
                keep = []
                for j, kk in enumerate(zip(h1.tolist(), h2.tolist())):
                    if kk not in keys:
                        keys.add(kk)
                        keep.append(j)
                if keep:
                    newZ.append(Za[keep]), par.append(np.arange(s, s + len(Zc))[keep]), act.append(np.full(len(keep), a))
        # reconstruct and verify candidates predicted to succeed
        cands = []
        for score, p_i, a in sorted(best, reverse=True)[:200]:
            seq, i = [a], p_i
            for dd in range(d - 1, 0, -1):
                pp, aa = layers[dd]
                seq.append(int(aa[i]))
                i = int(pp[i])
            seq = seq[::-1]
            _, ret, succ = lab_observations(lab, np.array([seq]))
            true = float(objective_np(succ[0, -1], ret[0, -1]))
            cands.append({"seq": [act_label(lab.alphabet[k]) for k in seq], "pred": score, "true_objective": true})
        n_true = sum(c["true_objective"] > 0.99 for c in cands)
        info = {"depth": d, "expansions": n_exp, "candidates_pred_gt_0.9": len(best), "verified_true_solutions": n_true,
                "false_positives_among_verified": len(cands) - n_true, "top": cands[:10]}
        if not last:
            Z = torch.cat(newZ)
            P_, A_ = np.concatenate(par), np.concatenate(act)
            if len(Z) > cap:                                     # never triggered in the reported run
                sel = rng.choice(len(Z), cap, replace=False)
                Z, P_, A_ = Z[sel], P_[sel], A_[sel]
                info["capped"] = True
            layers.append((P_, A_))
            info["distinct_predictive_states"] = int(len(Z))
        res["layers"].append(info)
        print(json.dumps({k: v for k, v in info.items() if k != "top"}), round(time.time() - t0), "s", flush=True)
        if n_true:
            for c in cands:
                if c["true_objective"] > 0.99:
                    seq = [idx[x] for x in c["seq"]]
                    c["verify_fresh_programs"] = lab.verify(seq, [random_V(np.random.default_rng(99 + j)) for j in range(30)])
                    found.append(c)
            print("found:", [c["seq"] for c in found][:5], flush=True)
            break
    res["found"] = found
    res["runtime_s"] = time.time() - t0
    (OUT / "wp3c_model_bfs.json").write_text(json.dumps(res, indent=1, default=float))
    print("done in", round(res["runtime_s"]), "s")


if __name__ == "__main__":
    main()
