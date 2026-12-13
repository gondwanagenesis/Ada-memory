"""WP4: geometry, invariants, controllability and transfer of learned models.

    PYTHONPATH=src python scripts/wp4_geometry.py --platform A

Uses models/data saved by wp2_world_model.py.  Everything except the probe
step works from model *predictions* only; true quantum states are used solely
to validate what was discovered (the "independent probe").
"""
from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import scipy.linalg as sla
import torch

from aletheia import models as Mo
from aletheia.platforms import platform_A, platform_B, platform_C

torch.set_default_dtype(torch.float64)
PLATFORMS = {"A": platform_A, "B": platform_B, "C": platform_C}
ZDIM = {"A": 16, "B": 16, "C": 32}


def load_models(P, out):
    n_types, n_ctx, n_out = len(P.gate_names), len(P.contexts), P.n_out
    ms = {}
    for f in sorted((out / "models").glob("*.pt")):
        name = f.stem
        if name.startswith("rssm"):
            m = Mo.LatentWorldModel(n_types, n_ctx, n_out, zdim=ZDIM[P.name])
        elif name.startswith("jepa"):
            m = Mo.JEPAWorldModel(n_types, n_ctx, n_out, zdim=ZDIM[P.name], hid=128)
        elif name == "tomography":
            m = Mo.AffineTomography(P)
        else:
            continue
        m.load_state_dict(torch.load(f), strict=False)
        m.eval()
        ms[name] = m
    return ms


class TruePlatform:
    """Exact predictions of the simulator, same interface as the models."""

    def __init__(self, P):
        self.P = P

    def logp(self, types, params, lengths):
        return torch.log(self.P.probs(self.P.simulate(types, params, lengths)).clamp(min=1e-12))


# --------------------------------------------------- predictive-state rank --
def concat(h, t):
    """Concatenate history batch h=(types, params, lengths) with test batch t
    -> all H*T combinations."""
    (ht, hp, hl), (tt, tp, tl) = h, t
    H, T = len(hl), len(tl)
    Lh, Lt = ht.shape[1], tt.shape[1]
    L = Lh + Lt
    types = torch.zeros(H, T, L, dtype=torch.long)
    params = torch.zeros(H, T, L)
    for i in range(H):
        li = int(hl[i])
        types[i, :, :li] = ht[i, :li]
        params[i, :, :li] = hp[i, :li]
        for j in range(T):
            lj = int(tl[j])
            types[i, j, li:li + lj] = tt[j, :lj]
            params[i, j, li:li + lj] = tp[j, :lj]
    lengths = (hl[:, None] + tl[None, :])
    return types.reshape(H * T, L), params.reshape(H * T, L), lengths.reshape(-1)


@torch.no_grad()
def final_probs(model, types, params, lengths, chunk=20000):
    out = []
    for s in range(0, len(lengths), chunk):
        lp = model.logp(types[s:s + chunk], params[s:s + chunk], lengths[s:s + chunk])
        idx = lengths[s:s + chunk]
        out.append(lp[torch.arange(len(idx)), idx].exp())
    return torch.cat(out)


def psr_matrix(model, hist, tests):
    H, T = len(hist[2]), len(tests[2])
    p = final_probs(model, *concat(hist, tests))           # (H*T, C, O)
    p = p[..., :-1]                                         # drop redundant last outcome
    return p.reshape(H, -1).numpy()


def effective_rank(sv, rel=1e-2):
    return int((sv / sv[0] > rel).sum())


# ----------------------------------------------------------- latent tools --
def twonn(X, rng=None):
    """TwoNN intrinsic dimension (Facco et al. 2017)."""
    from scipy.spatial import cKDTree

    tree = cKDTree(X)
    d, _ = tree.query(X, k=3)
    r1, r2 = d[:, 1], d[:, 2]
    ok = (r1 > 1e-12) & (r2 > r1)
    mu = r2[ok] / r1[ok]
    mu = np.sort(mu)
    n = len(mu)
    Femp = np.arange(1, n + 1) / n
    keep = slice(0, int(0.9 * n))
    x = np.log(mu[keep])
    y = -np.log(1 - Femp[keep])
    return float((x @ y) / (x @ x))


def participation_ratio(X):
    ev = np.linalg.eigvalsh(np.cov(X.T))
    ev = np.clip(ev, 0, None)
    return float(ev.sum() ** 2 / (ev**2).sum())


def linear_cka(X, Y):
    X = X - X.mean(0)
    Y = Y - Y.mean(0)
    return float(np.linalg.norm(X.T @ Y) ** 2 / (np.linalg.norm(X.T @ X) * np.linalg.norm(Y.T @ Y)))


def r2_linear(X, Y, split=0.5):
    n = len(X)
    k = int(n * split)
    Xa = np.c_[X, np.ones(n)]
    W, *_ = np.linalg.lstsq(Xa[:k], Y[:k], rcond=None)
    pred = Xa[k:] @ W
    return float(1 - ((pred - Y[k:]) ** 2).sum() / ((Y[k:] - Y[k:].mean(0)) ** 2).sum())


def r2_knn(X, Y, k_nn=10, split=0.5):
    from scipy.spatial import cKDTree

    n = len(X)
    k = int(n * split)
    tree = cKDTree(X[:k])
    _, idx = tree.query(X[k:], k=k_nn)
    pred = Y[:k][idx].mean(1)
    return float(1 - ((pred - Y[k:]) ** 2).sum() / ((Y[k:] - Y[k:].mean(0)) ** 2).sum())


# ----------------------------------------------------- invariants & Lie ----
def quad_features(Y):
    n, d = Y.shape
    iu = np.triu_indices(d)
    quad = (Y[:, :, None] * Y[:, None, :])[:, iu[0], iu[1]]
    return np.c_[quad, Y], iu


def find_invariant(pairs_by_action, names):
    """Largest set of actions sharing a conserved quadratic form q(y).
    Returns per-subset conservation ratio (RMS change / spread)."""
    feats = {a: (quad_features(y0)[0], quad_features(y1)[0]) for a, (y0, y1) in pairs_by_action.items()}
    allf = np.concatenate([f[0] for f in feats.values()])
    B = np.cov(allf.T) + 1e-10 * np.eye(allf.shape[1])
    results = []
    for r in range(len(names), 0, -1):
        for S in itertools.combinations(names, r):
            D = np.concatenate([feats[a][1] - feats[a][0] for a in S])
            A = D.T @ D / len(D)
            ev, evec = sla.eigh(A, B)
            results.append({"actions": list(S), "ratio": float(np.sqrt(max(ev[0], 0))), "w": evec[:, 0]})
    return results


def per_action_ratio(pairs_by_action, w):
    out = {}
    allf = np.concatenate([quad_features(y0)[0] for y0, _ in pairs_by_action.values()])
    spread = (allf @ w).std()
    for a, (y0, y1) in pairs_by_action.items():
        d = quad_features(y1)[0] @ w - quad_features(y0)[0] @ w
        out[a] = float(np.sqrt((d**2).mean()) / spread)
    return out


def quadric_from_w(w, d):
    iu = np.triu_indices(d)
    nq = len(iu[0])
    Q = np.zeros((d, d))
    Q[iu] = w[:nq]
    Q = 0.5 * (Q + Q.T)
    b = w[nq:]
    return Q, b


def lie_closure_dim(gens, tol=0.05, max_iter=4):
    """Dimension of the real Lie algebra generated by matrices `gens`."""
    def normalize(m):
        n = np.linalg.norm(m)
        return m / n if n > 1e-12 else None

    basis = [normalize(g) for g in gens if normalize(g) is not None]
    dims = []
    for _ in range(max_iter):
        M = np.stack([b.reshape(-1) for b in basis])
        sv = np.linalg.svd(M, compute_uv=False)
        rank = int((sv / sv[0] > tol).sum())
        dims.append(rank)
        new = []
        for a, b in itertools.combinations(basis, 2):
            c = normalize(a @ b - b @ a)
            if c is not None:
                new.append(c)
        # keep an orthonormal spanning set to control growth
        M = np.stack([b.reshape(-1) for b in basis + new])
        U, sv, Vt = np.linalg.svd(M, full_matrices=False)
        keep = sv / sv[0] > tol
        d = basis[0].shape[0]
        basis = [v.reshape(d, d) for v in Vt[keep]]
        if len(dims) > 1 and dims[-1] == dims[-2] and len(basis) == dims[-1]:
            break
    M = np.stack([b.reshape(-1) for b in basis])
    sv = np.linalg.svd(M, compute_uv=False)
    return int((sv / sv[0] > tol).sum()), dims


def invariant_analysis(P, m, hist, tests):
    """(c) conserved quadratic form and (d) Lie closure, from predictions only."""
    # ---- (c) invariants from model predictions only --------------------
    k_dim = P.d - 1 if P.n == 1 else min(P.d - 1, 15)
    Pi_ref = psr_matrix(m, hist, tests)
    mu = Pi_ref.mean(0)
    U, S, Vt = np.linalg.svd(Pi_ref - mu, full_matrices=False)
    proj = Vt[:k_dim].T

    def coords(types, params, lengths):
        Pi = psr_matrix(m, (types, params, lengths), tests)
        return (Pi - mu) @ proj

    inv = {}
    if P.n == 1:
        h2 = P.sample_sequences(250, (0, 8), np.random.default_rng(21))
        y0 = coords(*h2)
        pairs = {}
        for t, gname in enumerate(P.gate_names):
            ht, hp, hl = h2
            nt, npar = ht.clone(), hp.clone()
            nt = torch.cat([nt, torch.zeros(len(hl), 1, dtype=torch.long)], 1)
            npar = torch.cat([npar, torch.zeros(len(hl), 1)], 1)
            prm = np.zeros(len(hl))
            if gname in P.continuous:
                lo, hi = P.continuous[gname][2]
                prm = np.random.default_rng(t).uniform(lo, hi, len(hl))
            for i in range(len(hl)):
                nt[i, int(hl[i])] = t
                npar[i, int(hl[i])] = prm[i]
            y1 = coords(nt, npar, hl + 1)
            pairs[gname] = (y0, y1)
        subsets = find_invariant(pairs, P.gate_names)
        # (i) pre-specified rule: largest action set with conservation ratio < 0.05
        fixed = None
        for r in range(len(P.gate_names), 1, -1):
            cands = [s for s in subsets if len(s["actions"]) == r and s["ratio"] < 0.05]
            if cands:
                fixed = min(cands, key=lambda s: s["ratio"])
                break
        # (ii) threshold-free leave-one-out contrast: which single action, when
        # removed, leaves the remaining actions with a shared conserved form?
        full = len(P.gate_names)
        loo = {next(a for a in P.gate_names if a not in s["actions"]): s for s in subsets if len(s["actions"]) == full - 1}
        excluded = min(loo, key=lambda a: loo[a]["ratio"])
        others = sorted(loo[a]["ratio"] for a in loo if a != excluded)
        best = loo[excluded]
        st = P.simulate(*h2)
        purity_true = (st[torch.arange(len(h2[2])), h2[2]][:, 1:] ** 2).sum(-1).numpy()
        w = best["w"]
        q = quad_features(y0)[0] @ w
        corr = float(np.corrcoef(q, purity_true)[0, 1])
        Q, b = quadric_from_w(w, k_dim)
        inv = {
            "fixed_threshold_rule": {"threshold": 0.05, "selected": fixed["actions"] if fixed else None,
                                     "ratio": fixed["ratio"] if fixed else None},
            "leave_one_out_ratios": {a: loo[a]["ratio"] for a in loo},
            "non_conserving_action": excluded,
            "conserving_actions": best["actions"], "joint_ratio": best["ratio"],
            "contrast_next_best_over_best": others[0] / best["ratio"],
            "per_action_ratio": per_action_ratio(pairs, w),
            "corr_with_true_purity": corr,
            "Q_eigenvalues": np.linalg.eigvalsh(Q).tolist(),
            "ranked_subsets": [{"actions": s["actions"], "ratio": s["ratio"]} for s in sorted(subsets, key=lambda s: s["ratio"]) if len(s["actions"]) >= 2],
        }
        # ---- (d) controllability in the metric defined by the invariant ----
        sgn = np.sign(np.linalg.eigvalsh(Q).mean())
        Qp = sgn * Q
        if (np.linalg.eigvalsh(Qp) > 0).all():
            center = -0.5 * np.linalg.solve(Qp, sgn * b)
            Wm = sla.sqrtm(Qp).real
            gens, orth = [], {}
            for gname, (a0, a1) in pairs.items():
                if gname not in best["actions"] or gname in P.continuous:
                    continue
                X0 = (a0 - center) @ Wm.T
                X1 = (a1 - center) @ Wm.T
                Mfit, *_ = np.linalg.lstsq(np.c_[X0, np.ones(len(X0))], X1, rcond=None)
                Mlin = Mfit[:-1].T
                orth[gname] = float(np.linalg.norm(Mlin.T @ Mlin - np.eye(k_dim)) / np.sqrt(k_dim))
                L = sla.logm(Mlin)
                if np.iscomplexobj(L) and np.abs(L.imag).max() > 1e-6:
                    continue
                L = np.real(L)
                gens.append(0.5 * (L - L.T))
            dim, trace = lie_closure_dim(gens) if gens else (0, [])
            inv["orthogonality_defect_in_invariant_metric"] = orth
            inv["lie_closure_dim"] = dim
            inv["lie_closure_trace"] = trace
            inv["expected_lie_dim"] = 3
        else:
            inv["note"] = "invariant quadratic form is indefinite; no metric"
        inv["n_subsets_tested"] = len(subsets)
        print("invariant:", {k: v for k, v in inv.items() if k not in ("Q_eigenvalues", "ranked_subsets")})
    return inv, coords



# ------------------------------------------------------------------ main ----
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--platform", default="A")
    ap.add_argument("--n_hist", type=int, default=300)
    ap.add_argument("--n_tests", type=int, default=120)
    args = ap.parse_args()
    torch.set_num_threads(2)
    P = PLATFORMS[args.platform]()
    out = Path("results/wp2") / P.name
    res_dir = Path("results/wp4")
    res_dir.mkdir(parents=True, exist_ok=True)
    models = load_models(P, out)
    models["truth"] = TruePlatform(P)
    rng = np.random.default_rng(7)
    hist = P.sample_sequences(args.n_hist, (0, 8), rng)
    tests = P.sample_sequences(args.n_tests, (0, 3), rng)
    res = {"platform": P.name, "true_operational_dim": P.d - 1}

    # ---- (a) predictive-state rank -------------------------------------
    spectra = {}
    for name, m in models.items():
        Pi = psr_matrix(m, hist, tests)
        sv = np.linalg.svd(Pi, compute_uv=False)
        spectra[name] = (sv / sv[0]).tolist()[:24]
    # classical models re-instantiated from metrics? (weights not saved) -> rank bound K
    res["psr_spectra"] = spectra
    # noise floor: same matrix from finite-shot frequencies of the true platform (50 shots)
    Pi_true = psr_matrix(models["truth"], hist, tests)
    Pi_noisy = np.random.default_rng(1).binomial(50, np.clip(Pi_true, 0, 1)) / 50
    sv_noisy = np.linalg.svd(Pi_noisy, compute_uv=False)
    res["psr_spectrum_empirical_50shots"] = (sv_noisy / sv_noisy[0]).tolist()[:24]
    gap_rank = {}
    for name, s in spectra.items():
        s = np.array(s)
        ratios = s[:-1] / np.maximum(s[1:], 1e-16)
        gap_rank[name] = int(np.argmax(ratios[:20]) + 1)
    res["psr_rank_by_largest_gap"] = gap_rank
    # added after platform C: ignore the trivial first (normalisation) component
    res["psr_rank_largest_gap_excluding_first_POSTHOC"] = {
        name: int(np.argmax((np.array(s)[1:-1] / np.maximum(np.array(s)[2:], 1e-16))[:20]) + 2) for name, s in
        list(spectra.items()) + [("raw_data_50shots", res["psr_spectrum_empirical_50shots"])]}
    print("PSR rank (largest spectral gap):", gap_rank)

    # ---- (b) latent geometry ---------------------------------------------
    big = P.dataset(4000, (0, 8), 1, np.random.default_rng(11))
    T = big["types"].shape[1]
    sel = big["mask"]
    true_v = big["true_states"][sel][:, 1:].numpy()
    lat = {}
    with torch.no_grad():
        for name, m in models.items():
            if hasattr(m, "latents"):
                z = m.latents(big["types"], big["params"], big["lengths"])
                lat[name] = z[sel].numpy()
    geo = {}
    for name, Z in lat.items():
        sub = np.random.default_rng(0).choice(len(Z), min(6000, len(Z)), replace=False)
        geo[name] = {
            "zdim": Z.shape[1],
            "twonn_intrinsic_dim": twonn(Z[sub]),
            "pca_participation_ratio": participation_ratio(Z),
            "probe_linear_R2_to_true_state": r2_linear(Z, true_v),
            "probe_knn_R2_to_true_state": r2_knn(Z[sub], true_v[sub]),
        }
    geo["truth_state_twonn"] = twonn(true_v[np.random.default_rng(0).choice(len(true_v), min(6000, len(true_v)), replace=False)])
    names = list(lat)
    cka = {f"{a}~{b}": linear_cka(lat[a], lat[b]) for a, b in itertools.combinations(names, 2)}
    aff = {f"{a}->{b}": r2_linear(lat[a], lat[b]) for a, b in itertools.permutations(names, 2)}
    res["latent_geometry"] = geo
    res["cross_model_linear_CKA"] = cka
    res["cross_model_affine_R2"] = aff
    print(json.dumps(geo, indent=1))

    # ---- (c)+(d) invariants and controllability --------------------------
    res["invariants"] = {}
    coords = None
    if P.n == 1:
        for ref in [n for n in ("rssm_seed0", "tomography", "truth") if n in models]:
            print("invariant analysis with predictor:", ref)
            inv, c = invariant_analysis(P, models[ref], hist, tests)
            res["invariants"][ref] = inv
            if ref == "rssm_seed0":
                coords = c

    # ---- figure: PSR spectra -------------------------------------------
    fig, ax = plt.subplots(figsize=(5.2, 3.4))
    for name, s in spectra.items():
        style = "k-" if name == "truth" else "-"
        ax.semilogy(np.arange(1, len(s) + 1), np.maximum(s, 1e-16), style, marker="o", ms=3, lw=1.2 if name != "truth" else 2, label=name)
    ax.semilogy(np.arange(1, len(res["psr_spectrum_empirical_50shots"]) + 1), res["psr_spectrum_empirical_50shots"], ":", color="grey", label="raw data (50 shots)")
    ax.axvline(P.d, color="grey", lw=0.8, ls="--")
    ax.set_xlabel("singular value index")
    ax.set_ylabel("σ_k / σ_1")
    ax.set_ylim(1e-8, 1.5)
    ax.set_title(f"Platform {P.name}: predictive-state spectrum (d = {P.d})")
    ax.legend(fontsize=7, frameon=False)
    fig.tight_layout()
    fig.savefig(res_dir / f"fig_psr_{P.name}.png", dpi=160)
    plt.close(fig)

    # ---- figure: learned ball (first 3 PSR coordinates) ------------------
    if P.n == 1:
        y = coords(*hist)
        st = P.simulate(*hist)
        rr = st[torch.arange(len(hist[2])), hist[2]][:, 1:].numpy()
        fig = plt.figure(figsize=(7.5, 3.4))
        ax = fig.add_subplot(1, 2, 1, projection="3d")
        ax.scatter(y[:, 0], y[:, 1], y[:, 2], c=np.linalg.norm(rr, axis=1), s=5, cmap="viridis")
        ax.set_title("model-derived predictive coordinates", fontsize=8)
        ax = fig.add_subplot(1, 2, 2, projection="3d")
        ax.scatter(rr[:, 0], rr[:, 1], rr[:, 2], c=np.linalg.norm(rr, axis=1), s=5, cmap="viridis")
        ax.set_title("true Bloch vectors (probe only)", fontsize=8)
        fig.tight_layout()
        fig.savefig(res_dir / f"fig_ball_{P.name}.png", dpi=160)
        plt.close(fig)
        res["psr_to_bloch_affine_R2"] = r2_linear(y, rr)

    (res_dir / f"wp4_{P.name}.json").write_text(json.dumps(res, indent=1, default=float))
    print("saved", res_dir / f"wp4_{P.name}.json")


if __name__ == "__main__":
    main()
