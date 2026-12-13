"""WP3b: diagnose and extend the learned-model protocol search.

The beam search in wp3_inverse_search.py scores prefixes by the final
objective; prefixes of the true protocol score poorly (sparse reward), so a
failure there does not tell us whether the *model* knows the protocol.  Here:

  1. ranking diagnostic: the learned model's predicted objective for the exact
     minimal solutions (from the exhaustive search) vs 200k random sequences;
  2. cross-entropy-method (CEM) search over whole sequences of length 5 and 8,
     scored by the learned model, top candidates verified exactly;
  3. the same CEM driven by the exact simulator (oracle) and a random-search
     reference, to separate model error from search difficulty.

    PYTHONPATH=src python scripts/wp3b_model_search.py
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from wp3_inverse_search import (Lab, act_label, build_alphabet, lab_observations, lab_observations_state, make_programs,  # noqa: E402
                                model_objective, objective_np, train_lab_model)

from aletheia.lab6 import random_V  # noqa: E402

OUT = Path("results/wp3")
torch.set_default_dtype(torch.float64)


def true_objective(lab, seqs):
    _, ret, succ = lab_observations(lab, np.asarray(seqs))
    return objective_np(succ[:, -1], ret[:, -1])


def cem(score_fn, verify_fn, nA, L, rng, pop=20000, elite=0.01, iters=30, smooth=0.7, verify_top=5):
    probs = np.full((L, nA), 1.0 / nA)
    n_verified, n_scored = 0, 0
    seen = set()
    for it in range(iters):
        seqs = np.stack([rng.choice(nA, pop, p=probs[l]) for l in range(L)], 1)
        s = score_fn(seqs)
        n_scored += pop
        order = np.argsort(-s)
        el = seqs[order[: int(pop * elite)]]
        new = np.stack([np.bincount(el[:, l], minlength=nA) / len(el) for l in range(L)])
        probs = smooth * new + (1 - smooth) * probs
        # verify the best distinct candidates
        for idx in order[: 50]:
            key = tuple(seqs[idx])
            if key in seen:
                continue
            seen.add(key)
            n_verified += 1
            if verify_fn(seqs[idx]) > 0.99:
                return {"found": True, "iteration": it, "seq": list(map(int, seqs[idx])), "verifications": n_verified, "scored": n_scored}
            if len(seen) % verify_top == 0:
                break
    return {"found": False, "verifications": n_verified, "scored": n_scored}


def main():
    torch.set_num_threads(3)
    t0 = time.time()
    programs = make_programs()
    alphabet = build_alphabet(include_swap=False, include_channels=True)
    lab = Lab(programs, alphabet)
    nA = len(alphabet)
    informative = [i for i, t in enumerate(lab.tables) if t["m"][0] != t["m"][1]]
    idx = {act_label(a): k for k, a in enumerate(alphabet)}
    prev = json.loads((OUT / "wp3_results.json").read_text())
    # known exact solutions from the exhaustive search (coherent ones only)
    known = {}
    for st in prev["A1_forward"]:
        for e in st.get("examples") or []:
            if not e["decohered"]:
                known.setdefault(len(e["seq"]), []).append([idx[x] for x in e["seq"]])
    keep = {r["length"]: [idx[x] for x in r["example"]] for r in prev["A2_mitm"]["keep"] if "example" in r and r["length"] <= 9}
    res = {"known_solutions_by_length": {L: len(v) for L, v in known.items()}, "keep_examples": list(keep)}

    mpath = OUT / "lab_model.pt"
    print("training learned lab model (exchange family withheld)", flush=True)
    model, n_withheld, n_kept = train_lab_model(lab, 30000, 10, shots=100, steps=12000, informative=informative)
    torch.save(model.state_dict(), mpath)
    res["n_withheld"] = n_withheld
    model.eval()

    def mscore(seqs):
        out = []
        for s in range(0, len(seqs), 20000):
            out.append(model_objective(model, lab, torch.as_tensor(seqs[s:s + 20000])).numpy())
        return np.concatenate(out)

    # 1. ranking diagnostic: where do known solutions sit among random sequences of equal length?
    rng = np.random.default_rng(0)
    ranking = {}
    groups = [(f"relabel_L{L}", L, v) for L, v in sorted(known.items())] + [(f"keep_L{L}", L, [v]) for L, v in sorted(keep.items())]
    for name, L, sols in groups:
        rand = rng.integers(0, nA, (200000, L))
        s_rand = mscore(rand)
        s_sol = mscore(np.array(sols))
        top = rand[np.argsort(-s_rand)[:20]]
        ranking[name] = {
            "n_solutions": len(sols),
            "pred_objective_solutions": s_sol.tolist(),
            "true_objective_solutions": true_objective(lab, sols).tolist(),
            "pred_objective_random_quantiles": {str(q): float(np.quantile(s_rand, q)) for q in (0.5, 0.9, 0.99, 0.999, 1.0)},
            "fraction_random_scoring_at_or_above_min_solution": float((s_rand >= s_sol.min()).mean()),
            "true_objective_of_model_top20_random": true_objective(lab, top).tolist(),
        }
    res["ranking"] = ranking
    print(json.dumps(res["ranking"], indent=1)[:1500], flush=True)

    # 2./3. CEM with learned model vs exact oracle
    verify = lambda s: float(true_objective(lab, [s])[0])
    exact_score = lambda seqs: true_objective(lab, seqs)
    runs = []
    for L in (5, 8):
        for seed in range(3):
            for name, fn in (("learned_model", mscore), ("exact_oracle", exact_score)):
                r = cem(fn, verify, nA, L, np.random.default_rng(100 + seed))
                r.update({"L": L, "seed": seed, "scorer": name})
                if r.get("found"):
                    s = r.pop("seq")
                    r["labels"] = [act_label(alphabet[k]) for k in s]
                    r["verify_fresh_programs"] = lab.verify(s, [random_V(np.random.default_rng(99)) for _ in range(30)])
                    r["relabel"] = bool(lab.relabels(lab_observations_state(lab, s))[0])
                runs.append(r)
                print(r, flush=True)
    res["cem_runs"] = runs
    res["random_search_reference"] = prev["random_search_reference"]
    res["runtime_s"] = time.time() - t0
    (OUT / "wp3b_model_search.json").write_text(json.dumps(res, indent=1, default=float))
    print("done in", round(res["runtime_s"]), "s")


if __name__ == "__main__":
    main()
