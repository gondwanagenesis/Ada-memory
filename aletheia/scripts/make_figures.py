"""Summary figures for the report, built from results/*.json only.

    PYTHONPATH=src python scripts/make_figures.py
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

R = Path("results")
FIG = R / "figures"
FIG.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False})
C = {"truth": "#222222", "tomography": "#4C5B8A", "rssm": "#C9822B", "jepa": "#5E9C76", "classical": "#9A9A9A",
     "lookup": "#C7C7C7", "transfer": "#B5525C"}


def wp2():
    plats = [p for p in "ABC" if (R / f"wp2/{p}/metrics.json").exists()]
    fig, axes = plt.subplots(1, len(plats), figsize=(4.1 * len(plats), 3.4), sharey=False)
    axes = np.atleast_1d(axes)
    tests = [("test_id", "in-distribution"), ("test_long", "longer sequences"), ("test_param", "unseen parameters")]
    for ax, p in zip(axes, plats):
        m = json.loads((R / f"wp2/{p}/metrics.json").read_text())["models"]
        keep = ["marginal", "last_action"] + sorted((k for k in m if k.startswith("classical")), key=lambda k: int(k.split("K")[1])) + \
               ["tomography"] + [k for k in ("rssm_ensemble", "rssm_seed0", "jepa_seed0") if k in m]
        keep = [k for k in keep if m.get(k)]
        x = np.arange(len(keep))
        w = 0.27
        for j, (t, lab) in enumerate(tests):
            vals = [max(m[k][t]["excess_nll"], 1e-5) for k in keep]
            ax.bar(x + (j - 1) * w, vals, w, label=lab, color=["#4C5B8A", "#C9822B", "#5E9C76"][j])
        ax.set_yscale("log")
        for i, k in enumerate(keep):
            if max(m[k][t]["excess_nll"] for t, _ in tests) < 3e-5:
                ax.text(i, 1.4e-5, "≈0", ha="center", fontsize=7)
        ax.set_xticks(x, [k.replace("classical_", "cl ").replace("_seed0", "").replace("_", " ") for k in keep], rotation=60, ha="right")
        ax.set_title(f"platform {p} ({'2 qubits' if p == 'C' else '1 qubit'})")
        ax.set_ylabel("excess NLL vs truth (nats/shot)")
        ax.set_ylim(1e-5, 1)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", ncol=3, frameon=False, fontsize=8)
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    fig.savefig(FIG / "wp2_predictive_performance.png", dpi=170)
    plt.close(fig)


def wp3():
    f = R / "wp3/wp3_results.json"
    if not f.exists():
        return
    r = json.loads(f.read_text())
    fig, ax = plt.subplots(figsize=(5.0, 3.3))
    for cls, col, lab in (("relabel", "#C9822B", "branch label flipped (Violaris family)"),
                          ("keep", "#4C5B8A", "label kept (local recomputation)")):
        rows = r["A2_mitm"][cls]
        L = [x["length"] for x in rows if x["n_sequences"] > 0]
        n = [x["n_sequences"] for x in rows if x["n_sequences"] > 0]
        ax.semilogy(L, n, "o-", color=col, label=lab)
    dec = [(s["depth"], s["success_decohered"]) for s in r["A1_forward"] if s["success_decohered"] > 0]
    if dec:
        ax.semilogy(*zip(*dec), "x", color="#B5525C", ms=8, label="pass message test but decohered")
    ax.set_xlabel("protocol length (operations after step 3)")
    ax.set_ylabel("number of exact solutions")
    ax.set_title("Exhaustive search over the six-qubit lab")
    ax.legend(frameon=False, fontsize=7)
    fig.tight_layout()
    fig.savefig(FIG / "wp3_solution_counts.png", dpi=170)
    plt.close(fig)


def wp4b():
    f = R / "wp4b/unblinded.json"
    if not f.exists():
        return
    u = json.loads(f.read_text())
    rows = u["rows"]
    fig, ax = plt.subplots(figsize=(5.2, 3.4))
    for i, r0 in enumerate(rows):
        lo, hi = r0["ci95"]
        col = "#B5525C" if r0["call_parametric"] else "#4C5B8A"
        ax.errorbar(i, r0["eps_combined"], yerr=[[r0["eps_combined"] - lo], [hi - r0["eps_combined"]]], fmt="o", color=col, capsize=3)
        ax.plot(i, r0["eps_true"], "k_", ms=14, mew=2)
    ax.axhline(0, color="grey", lw=0.6)
    ax.set_xticks(range(len(rows)), [r0["dataset"] for r0 in rows])
    ax.set_ylabel("ε  (state-dependent precession)")
    ax.set_title("Blinded injections: estimate ± 95% CI (black: truth)\nred = anomaly called (both halves p<10⁻³)", fontsize=8)
    ax.set_yscale("symlog", linthresh=1e-3)
    fig.tight_layout()
    fig.savefig(FIG / "wp4b_blinded.png", dpi=170)
    plt.close(fig)


def wp4c():
    f = R / "wp4/wp4c_transfer.json"
    if not f.exists():
        return
    r = json.loads(f.read_text())["budgets"]
    ns = sorted(int(n) for n in r)
    fig, ax = plt.subplots(figsize=(4.8, 3.3))
    def series(prefix):
        return [np.mean([v["test_id"] for k, v in r[str(n)].items() if k.startswith(prefix)]) for n in ns]
    ax.loglog(ns, series("transfer_from_A"), "o-", color=C["transfer"], label="A's frozen core + new action encoder")
    ax.loglog(ns, series("scratch"), "s-", color=C["rssm"], label="world model from scratch")
    ax.loglog(ns, [r[str(n)]["tomography"]["test_id"] for n in ns], "^-", color=C["tomography"], label="tomography (textbook structure)")
    ax.loglog(ns, [r[str(n)]["random_frozen_core"]["test_id"] for n in ns], "x--", color=C["classical"], label="random frozen core (control)")
    ax.set_xlabel("training sequences on platform B")
    ax.set_ylabel("excess NLL on B (nats/shot)")
    ax.set_title("Transfer of learned geometry A → B")
    ax.legend(frameon=False, fontsize=7)
    fig.tight_layout()
    fig.savefig(FIG / "wp4c_transfer.png", dpi=170)
    plt.close(fig)


if __name__ == "__main__":
    wp2()
    wp3()
    wp4b()
    wp4c()
    print("figures in", FIG)
