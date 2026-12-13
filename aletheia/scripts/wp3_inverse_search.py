"""WP3: inverse protocol search with the branch-exchange family withheld.

Part A (ground truth): exhaustive search over gate sequences acting on the
    six-qubit lab after steps 1-3, using an exact classical tracker.
    A1 forward enumeration to depth 5 (all actions incl. MEAS/RESET);
    A2 meet-in-the-middle over unitary actions to depth 8, split by whether
       the branch label is flipped ("relabel") or not ("keep").
Part B (learned): train a latent world model on random action sequences from
    which every sequence that performs the exchange has been removed, then
    run beam search on the model's predictions and verify candidates exactly.

    PYTHONPATH=src python scripts/wp3_inverse_search.py [--quick]
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as Fn

from aletheia import lab6
from aletheia.lab6 import V_from_pair, random_V
from aletheia.labsearch import Lab, act_label, build_alphabet, unique_rows

OUT = Path("results/wp3")


def make_programs(seed=2027, n_random=4):
    progs = [V_from_pair(a, b) for a, b in [(0, 0), (0, 1), (1, 0), (1, 1)]]
    rng = np.random.default_rng(seed)
    while len(progs) < 4 + n_random:
        V = random_V(rng)
        t = lab6.message_table(V)
        if t["m"][0] != t["m"][1]:
            progs.append(V)
    return progs


# ------------------------------------------------------------ Part A1 ----
def forward_layers(lab, max_depth, unitary_only=False, keep_last=False):
    """Layered enumeration with de-duplication and exact path counts.
    The final layer is streamed action by action (not stored) unless keep_last."""
    ks = [k for k, a in enumerate(lab.alphabet) if not (unitary_only and a[0] in ("MEAS", "RESET"))]
    S = lab.s0[None].astype(np.uint8)
    Fl = np.zeros((1, lab.P), bool)
    C = np.ones(1, dtype=np.float64)
    layers = [(S, Fl, C, None, None)]
    stats = []
    for d in range(1, max_depth + 1):
        last = d == max_depth and not keep_last
        st = {"depth": d, "sequences": 0.0, "success": 0.0, "success_coherent_relabel": 0.0,
              "success_coherent_keep": 0.0, "success_decohered": 0.0, "examples_raw": []}
        keepS, keepF, keepC, keepP, keepA = [], [], [], [], []
        for k in ks:
            s2, f2p = lab.apply(S.astype(np.int64), Fl, k)
            f2 = f2p.any(-1)
            succ = lab.success(s2)
            rel = lab.relabels(s2)
            st["sequences"] += float(C.sum())
            st["success"] += float(C[succ].sum())
            st["success_coherent_relabel"] += float(C[succ & ~f2 & rel].sum())
            st["success_coherent_keep"] += float(C[succ & ~f2 & ~rel].sum())
            st["success_decohered"] += float(C[succ & f2].sum())
            for i in np.flatnonzero(succ)[: max(0, 3000 - len(st["examples_raw"]))]:
                st["examples_raw"].append((int(i), int(k), bool(f2[i]), bool(rel[i])))
            if not last:
                keepS.append(s2.astype(np.uint8)), keepF.append(f2p), keepC.append(C)
                keepP.append(np.arange(len(S))), keepA.append(np.full(len(S), k))
        if not last:
            cS, cF, cC = np.concatenate(keepS), np.concatenate(keepF), np.concatenate(keepC)
            cP, cA = np.concatenate(keepP), np.concatenate(keepA)
            first, inv = unique_rows(cS, cF)
            nC = np.zeros(len(first))
            np.add.at(nC, inv, cC)
            st["distinct_states"] = int(len(first))
            layers.append((cS[first], cF[first], nC, cP[first], cA[first]))
            S, Fl, C = cS[first], cF[first], nC
        stats.append(st)
        print(f"  depth {d}: sequences={st['sequences']:.3g} success={st['success']:.0f} "
              f"(relabel {st['success_coherent_relabel']:.0f}, keep {st['success_coherent_keep']:.0f}, "
              f"decohered {st['success_decohered']:.0f}) distinct={st.get('distinct_states', '-')}", flush=True)
    return layers, stats


def path_of(layers, depth, par, act):
    """par indexes the states of layer depth-1; act is the final action."""
    seq = [act]
    idx = par
    for d in range(depth - 1, 0, -1):
        _, _, _, P, A = layers[d]
        seq.append(int(A[idx]))
        idx = int(P[idx])
    return seq[::-1]


# ------------------------------------------------------------ Part A2 ----
def backward_layers(lab, goal, max_depth):
    ks = [k for k, a in enumerate(lab.alphabet) if a[0] not in ("MEAS", "RESET")]
    S = goal[None].astype(np.uint8)
    C = np.ones(1)
    layers = [(S, C)]
    for d in range(1, max_depth + 1):
        cS, cC = [], []
        for k in ks:
            cS.append(lab.inverse_apply(S.astype(np.int64), k).astype(np.uint8)), cC.append(C)
        cS, cC = np.concatenate(cS), np.concatenate(cC)
        first, inv = unique_rows(cS)
        nC = np.zeros(len(first))
        np.add.at(nC, inv, cC)
        S, C = cS[first], nC
        layers.append((S, C))
    return layers


def _keys(S):
    flat = np.ascontiguousarray(S.reshape(len(S), -1))
    return flat.view(np.dtype((np.void, flat.shape[1]))).reshape(-1)


def mitm_counts(fwd, bwd, L):
    df = (L + 1) // 2
    db = L - df
    Sf, Cf = fwd[df][0], fwd[df][2]
    Sb, Cb = bwd[db]
    kf, kb = _keys(Sf), _keys(Sb)
    common, i_f, i_b = np.intersect1d(kf, kb, return_indices=True)
    return float((Cf[i_f] * Cb[i_b]).sum()), (df, db, i_f, i_b)


def mitm_example(lab, fwd_layers, bwd_goal, L, split):
    """Recover one concrete sequence through the first meeting state."""
    df, db, i_f, i_b = split
    if len(i_f) == 0:
        return None
    seq_f = path_of(fwd_layers, df, int(fwd_layers[df][3][i_f[0]]), int(fwd_layers[df][4][i_f[0]])) if df > 0 else []
    # backward: greedy descent from the meeting state to the goal
    state = fwd_layers[df][0][i_f[0]][None].astype(np.int64)
    ks = [k for k, a in enumerate(lab.alphabet) if a[0] not in ("MEAS", "RESET")]
    seq_b = []
    for remaining in range(db, 0, -1):
        found = False
        for k in ks:
            s2, _ = lab.apply(state, np.zeros((1, lab.P), bool), k)
            # reachable from goal in remaining-1 inverse steps?
            if remaining - 1 == 0:
                ok = (s2[0] == bwd_goal).all()
            else:
                ok = s2.astype(np.uint8).tobytes() in _bwd_set(remaining - 1)
            if ok:
                seq_b.append(k)
                state = s2
                found = True
                break
        if not found:
            return None
    return seq_f + seq_b


BWD_CACHE = {}
_BWD_SETS = {}


def _bwd_set(level):
    key = (id(BWD_CACHE[level][0]), level)
    if key not in _BWD_SETS:
        S = BWD_CACHE[level][0]
        _BWD_SETS[key] = {row.tobytes() for row in S}
    return _BWD_SETS[key]


# ------------------------------------------------------------- Part B ----
class LabWorldModel(nn.Module):
    """Latent dynamics over action tokens; program id enters z0 and transitions.
    Heads: 64-way computational-basis outcome and binary return test."""

    def __init__(self, n_actions, n_programs, zdim=96, hid=384, emb=48):
        super().__init__()
        self.ae = nn.Embedding(n_actions, emb)
        self.pe = nn.Embedding(n_programs, emb)
        self.z0 = nn.Sequential(nn.Linear(emb, hid), nn.SiLU(), nn.Linear(hid, zdim))
        self.F = nn.Sequential(nn.Linear(zdim + 2 * emb, hid), nn.SiLU(), nn.Linear(hid, hid), nn.SiLU(), nn.Linear(hid, zdim))
        self.norm = nn.LayerNorm(zdim)
        self.Dm = nn.Sequential(nn.Linear(zdim, hid), nn.SiLU(), nn.Linear(hid, 64))
        self.Dr = nn.Sequential(nn.Linear(zdim, hid // 2), nn.SiLU(), nn.Linear(hid // 2, 2))

    def init(self, prog):
        return self.z0(self.pe(prog))

    def step(self, z, acts, prog):
        return self.norm(z + self.F(torch.cat([z, self.ae(acts), self.pe(prog)], -1)))

    def heads(self, z):
        return Fn.log_softmax(self.Dm(z), -1), Fn.log_softmax(self.Dr(z), -1)

    def rollout(self, acts, prog):
        z = self.init(prog)
        zs = [z]
        for t in range(acts.shape[1]):
            z = self.step(z, acts[:, t], prog)
            zs.append(z)
        return torch.stack(zs, 1)


def lab_observations(lab, seqs):
    """Exact outcome distribution (64) and return probability per prefix,
    for every program.  seqs (B, L) int."""
    B, L = seqs.shape
    P = lab.P
    S = np.repeat(lab.s0[None], B, 0).astype(np.int64)
    Fl = np.zeros((B, P), bool)
    dist = np.zeros((B, L + 1, P, 64))
    ret = np.zeros((B, L + 1, P))
    succ = np.zeros((B, L + 1, P))
    states = [S.copy()]
    flags = [Fl.copy()]
    for t in range(L):
        nS, nF = S.copy(), Fl.copy()
        for k in np.unique(seqs[:, t]):
            m = seqs[:, t] == k
            nS[m], nF[m] = lab.apply(S[m], Fl[m], int(k))
        S, Fl = nS, nF
        states.append(S.copy()), flags.append(Fl.copy())
    for t in range(L + 1):
        S, Fl = states[t], flags[t]
        bi = np.arange(B)[:, None]
        pi = np.arange(P)[None, :]
        np.add.at(dist, (bi, t, pi, S[..., 0]), 0.5)
        np.add.at(dist, (bi, t, pi, S[..., 1]), 0.5)
        for i in range(P):
            g0, g1 = lab.goal_keep[i]
            succ[:, t, i] = 0.5 * (np.isin(S[:, i, 0], [g0, g1]).astype(float) + np.isin(S[:, i, 1], [g0, g1]))
        # controller undo: inverse of every unitary in the prefix, then steps 3..1
        U = S.copy()
        for j in range(t - 1, -1, -1):
            for k in np.unique(seqs[:, j]):
                if lab.alphabet[int(k)][0] in ("MEAS", "RESET"):
                    continue
                m = seqs[:, j] == k
                U[m] = lab.inverse_apply(U[m], int(k))
        # undo prefix: CX(M,P), V^dagger, CX(Q,R), CX(Q,F)
        cx = lambda s, c, tq: s ^ np.where(s & (1 << (5 - c)), 1 << (5 - tq), 0)
        U = cx(U, 4, 5)
        U = lab.iperm[lab._pidx, U]
        U = cx(cx(U, 0, 1), 0, 2)
        good = np.isin(U, [0, 32]).astype(float)                          # (B,P,2)
        coh = (0.5 * good.sum(-1)) ** 2
        dec = 0.25 * good.sum(-1)
        ret[:, t] = np.where(Fl, dec, coh)
    return dist, ret, succ


def objective_np(succ, ret):
    return (succ * ret).mean(-1)


def train_lab_model(lab, n_seq, L, shots, steps, seed=0, informative=None):
    rng = np.random.default_rng(seed)
    nA = len(lab.alphabet)
    seqs = rng.integers(0, nA, (n_seq, L))
    lengths = rng.integers(1, L + 1, n_seq)
    dist, ret, succ = lab_observations(lab, seqs)
    T = np.arange(L + 1)[None, :] <= lengths[:, None]
    # withhold the exchange family: drop every sequence with a valid prefix
    # that performs the exchange for all observer programs at once
    hit = (succ >= 0.99).all(-1)
    withheld = (hit & T).any(1)
    keep = ~withheld
    print(f"  generated {n_seq} sequences; withheld {withheld.sum()} that perform the exchange", flush=True)
    seqs, lengths, dist, ret, T = seqs[keep], lengths[keep], dist[keep], ret[keep], T[keep]
    # finite-shot observations
    flatp = dist.reshape(-1, 64)
    cm = np.stack([rng.multinomial(shots, p / p.sum()) for p in flatp]).reshape(dist.shape).astype(float)
    cr1 = rng.binomial(shots, np.clip(ret, 0, 1)).astype(float)
    cr = np.stack([cr1, shots - cr1], -1)
    model = LabWorldModel(nA, lab.P)
    opt = torch.optim.AdamW(model.parameters(), lr=1.5e-3, weight_decay=1e-5)
    sched = torch.optim.lr_scheduler.OneCycleLR(opt, max_lr=1.5e-3, total_steps=steps, pct_start=0.05)
    seqs_t = torch.as_tensor(seqs)
    cm_t, cr_t, T_t = torch.as_tensor(cm), torch.as_tensor(cr), torch.as_tensor(T)
    N = len(seqs)
    g = torch.Generator().manual_seed(seed)
    torch.manual_seed(seed)
    for it in range(steps):
        bi = torch.randint(0, N, (128,), generator=g)
        pi = torch.randint(0, lab.P, (128,), generator=g)
        zs = model.rollout(seqs_t[bi], pi)
        lm, lr_ = model.heads(zs)
        cmb = cm_t[bi, :, pi]          # (b, T, 64)
        crb = cr_t[bi, :, pi]
        m = T_t[bi].to(zs.dtype)[..., None]
        loss = -((cmb * lm * m).sum() + (crb * lr_ * m).sum()) / (m.sum() * 2 * shots)
        loss.backward()
        nn.utils.clip_grad_norm_(model.parameters(), 2.0)
        opt.step(), opt.zero_grad(), sched.step()
        if it % 1000 == 0 or it == steps - 1:
            print(f"  lab-model step {it} loss {loss.item():.4f}", flush=True)
    return model, int(withheld.sum()), int(keep.sum())


@torch.no_grad()
def model_objective(model, lab, seqs):
    """Predicted mean over programs of P(success) * P(return)."""
    B, L = seqs.shape
    tot = torch.zeros(B)
    for i in range(lab.P):
        prog = torch.full((B,), i)
        z = model.init(prog)
        for t in range(L):
            z = model.step(z, seqs[:, t], prog)
        lm, lr_ = model.heads(z)
        g = torch.as_tensor(sorted(lab.goal_set[i]))
        ps = lm.exp()[:, g].sum(-1)
        tot += ps * lr_.exp()[:, 0]
    return tot / lab.P


@torch.no_grad()
def model_beam_search(model, lab, max_depth=8, width=512, top_verify=10):
    nA = len(lab.alphabet)
    beams = torch.zeros((1, 0), dtype=torch.long)
    log = []
    n_model_evals = 0
    found = None
    n_verified = 0
    for d in range(1, max_depth + 1):
        cand = torch.cat([beams.repeat_interleave(nA, 0), torch.arange(nA).repeat(len(beams))[:, None]], 1)
        score = model_objective(model, lab, cand)
        n_model_evals += len(cand) * lab.P
        order = torch.argsort(score, descending=True)
        beams = cand[order[:width]]
        top = cand[order[:top_verify]]
        verified = []
        for s in top.tolist():
            dist, ret, succ = lab_observations(lab, np.array([s]))
            true_obj = float(objective_np(succ[0, -1], ret[0, -1]))
            n_verified += 1
            verified.append({"seq": [act_label(lab.alphabet[k]) for k in s], "pred": float(score[order[top.tolist().index(s)]]), "true_objective": true_obj})
            if found is None and true_obj > 0.99:
                found = {"depth": d, "seq": s, "labels": [act_label(lab.alphabet[k]) for k in s],
                         "verifications_used": n_verified, "model_evals": n_model_evals}
        log.append({"depth": d, "best_pred": float(score[order[0]]), "top": verified})
        print(f"  beam depth {d}: best predicted {float(score[order[0]]):.3f}; top verified true obj "
              f"{max(v['true_objective'] for v in verified):.3f}", flush=True)
        if found is not None and d >= found["depth"] + 1:
            break
    return found, log


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--fwd_depth", type=int, default=6)
    ap.add_argument("--mitm_depth", type=int, default=5)
    args = ap.parse_args()
    torch.set_num_threads(2)
    torch.set_default_dtype(torch.float64)
    OUT.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    programs = make_programs()
    alphabet = build_alphabet(include_swap=False, include_channels=True)
    lab = Lab(programs, alphabet)
    informative = [i for i, t in enumerate(lab.tables) if t["m"][0] != t["m"][1]]
    res = {"alphabet_size": len(alphabet), "alphabet": [act_label(a) for a in alphabet],
           "n_programs": lab.P, "informative_programs": informative}

    # ---- A1
    print("A1: forward enumeration")
    fdepth = 4 if args.quick else args.fwd_depth
    layers, stats = forward_layers(lab, fdepth)
    for st in stats:
        exs = []
        seen = set()
        for (par, act, fl, rel) in st.pop("examples_raw"):
            seq = path_of(layers, st["depth"], par, act)
            key = tuple(seq)
            if key in seen:
                continue
            seen.add(key)
            exs.append({"seq": [act_label(alphabet[k]) for k in seq], "decohered": fl, "relabel": rel, "_seq": seq})
        # exact verification of a sample
        for e in exs[:12]:
            e["verify"] = lab.verify(e["_seq"])
        for e in exs:
            e.pop("_seq")
        st["examples"] = exs[:60]
        st["n_distinct_success_examples"] = len(exs)
    res["A1_forward"] = stats

    # ---- A2
    print("A2: meet-in-the-middle over unitary actions")
    md = 3 if args.quick else args.mitm_depth
    ulayers, _ = forward_layers(lab, md, unitary_only=True, keep_last=True)
    a2 = {}
    for cls, goal in (("relabel", lab.goal_relabel), ("keep", lab.goal_keep)):
        bl = backward_layers(lab, goal, md)
        BWD_CACHE.clear()
        BWD_CACHE.update({i: bl[i] for i in range(len(bl))})
        rows = []
        for L in range(1, 2 * md + 1):
            cnt, split = mitm_counts(ulayers, bl, L)
            ex = mitm_example(lab, ulayers, goal, L, split) if cnt > 0 else None
            row = {"length": L, "n_sequences": cnt}
            if ex is not None:
                row["example"] = [act_label(alphabet[k]) for k in ex]
                row["verify"] = lab.verify(ex)
                # generality: verify on 30 fresh random observer programs
                rng = np.random.default_rng(99)
                fresh = [random_V(rng) for _ in range(30)]
                row["verify_fresh_programs"] = lab.verify(ex, fresh)
            rows.append(row)
            print(f"  {cls:7s} L={L}: {cnt:.0f} sequences" + (f"  e.g. {' '.join(row['example'])}" if ex else ""), flush=True)
        a2[cls] = rows
    res["A2_mitm"] = a2

    # final-state identity of the two classes
    def final_state(seq, V):
        from aletheia.qsim import Statevector, op as qop
        from aletheia.lab6 import F as FF, M as MM, P as PP, Q as QQ, R as RR
        pre = [qop("h", QQ), qop("cx", QQ, FF), qop("cx", QQ, RR)] + V + [qop("cx", MM, PP)]
        return Statevector(6).run(pre + lab.to_circuit(seq, V)).vec()

    try:
        ex_rel = next(r for r in a2["relabel"] if "example" in r)["example"]
        ex_keep = next(r for r in a2["keep"] if "example" in r)["example"]
        lab_idx = {act_label(a): k for k, a in enumerate(alphabet)}
        fid = []
        for V in programs + [random_V(np.random.default_rng(5)) for _ in range(20)]:
            a, b = final_state([lab_idx[x] for x in ex_rel], V), final_state([lab_idx[x] for x in ex_keep], V)
            fid.append(abs(np.vdot(a, b)) ** 2)
        res["final_state_fidelity_relabel_vs_keep"] = {"min": float(min(fid)), "max": float(max(fid))}
        print("  fidelity of final states (relabel vs keep):", min(fid), max(fid))
    except StopIteration:
        pass

    # ---- B
    print("B: learned world model with the exchange family withheld")
    steps = 800 if args.quick else 12000
    n_seq = 4000 if args.quick else 30000
    model, n_withheld, n_kept = train_lab_model(lab, n_seq, 10, shots=100, steps=steps, informative=informative)
    # held-out prediction quality on fresh random (non-exchange) sequences
    rng = np.random.default_rng(123)
    test = rng.integers(0, len(alphabet), (2000, 10))
    dist, ret, succ = lab_observations(lab, test)
    with torch.no_grad():
        tv = []
        rerr = []
        for i in range(lab.P):
            zs = model.rollout(torch.as_tensor(test), torch.full((2000,), i))
            lm, lr_ = model.heads(zs)
            tv.append((0.5 * (lm.exp() - torch.as_tensor(dist[:, :, i])).abs().sum(-1)).mean().item())
            rerr.append((lr_.exp()[..., 0] - torch.as_tensor(ret[:, :, i])).abs().mean().item())
    res["B_model"] = {"n_train_sequences": n_kept, "n_withheld": n_withheld,
                      "heldout_tv_outcomes": float(np.mean(tv)), "heldout_abs_err_return": float(np.mean(rerr)),
                      "n_params": sum(p.numel() for p in model.parameters())}
    print("  held-out TV", np.mean(tv), "return err", np.mean(rerr))
    found, log = model_beam_search(model, lab, max_depth=8 if not args.quick else 6)
    if found is not None:
        found["verify"] = lab.verify(found["seq"])
        rng = np.random.default_rng(99)
        found["verify_fresh_programs"] = lab.verify(found["seq"], [random_V(rng) for _ in range(30)])
        found["relabel"] = bool(lab.relabels(lab_observations_state(lab, found["seq"]))[0])
        found.pop("seq")
    res["B_search"] = {"found": found, "log": log}
    # random-search reference: probability that a uniformly random length-d
    # sequence is a coherent solution, from the exhaustive counts
    ref = {}
    for st in res["A1_forward"]:
        d = st["depth"]
        good = st["success_coherent_relabel"] + st["success_coherent_keep"]
        ref[d] = {"p_random_solution": good / st["sequences"],
                  "expected_random_draws": (st["sequences"] / good) if good else None}
    res["random_search_reference"] = ref
    res["runtime_s"] = time.time() - t0
    (OUT / "wp3_results.json").write_text(json.dumps(res, indent=1, default=float))
    print(json.dumps(res["B_search"]["found"], indent=1, default=float))
    print(f"done in {res['runtime_s']:.0f}s")


def lab_observations_state(lab, seq):
    S = lab.s0[None].astype(np.int64)
    Fl = np.zeros((1, lab.P), bool)
    for k in seq:
        S, Fl = lab.apply(S, Fl, k)
    return S


if __name__ == "__main__":
    main()
