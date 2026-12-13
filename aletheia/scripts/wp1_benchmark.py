"""WP1: six-qubit branch-exchange benchmark.

Outputs results/wp1/*.json and results/wp1/*.png.  Run from aletheia/:
    PYTHONPATH=src python scripts/wp1_benchmark.py [--quick]
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

from aletheia import lab6
from aletheia.lab6 import F, M, N, ProtocolOptions, V_from_pair, evaluate, message_table, protocol, random_V
from aletheia.qsim import DensityMatrix, Statevector, inverse, op

OUT = Path("results/wp1")
PAIRS = [(0, 0), (0, 1), (1, 0), (1, 1)]
VARIANTS = {
    "coherent": ProtocolOptions(),
    "omit_swap": ProtocolOptions(omit_swap=True),
    "omit_uncompute": ProtocolOptions(omit_uncompute=True),
    "dephased": ProtocolOptions(dephase_after_prep=0.0),
    "single_branch": ProtocolOptions(superposed=False),
}


def ideal_section() -> dict:
    out = {}
    for m0, m1 in PAIRS:
        V = V_from_pair(m0, m1)
        row = {}
        for name, o in VARIANTS.items():
            r = evaluate(V, o)
            row[name] = {"success": round(r["success"], 12), "return_zero": round(r["return_zero"], 12)}
            if name == "coherent":
                row["coherent"]["distribution"] = {
                    format(i, "06b"): round(float(p), 12) for i, p in enumerate(r["probs"]) if p > 1e-12
                }
        out[f"{m0}{m1}"] = row
    return out


def held_out_programs(n=200, seed=2026) -> dict:
    rng = np.random.default_rng(seed)
    succ, ret, ret_deph, informative = [], [], [], 0
    for _ in range(n):
        V = random_V(rng)
        t = message_table(V)
        informative += t["m"][0] != t["m"][1]
        r = evaluate(V)
        d = evaluate(V, ProtocolOptions(dephase_after_prep=0.0))
        succ.append(r["success"]), ret.append(r["return_zero"]), ret_deph.append(d["return_zero"])
    return {
        "n_programs": n,
        "n_informative(m0!=m1)": int(informative),
        "success_min": float(np.min(succ)),
        "return_zero_min": float(np.min(ret)),
        "dephased_return_zero_max": float(np.max(ret_deph)),
    }


def environment_sweep() -> dict:
    """One uncontrolled which-way record with overlap gamma = cos(theta/2)."""
    V = V_from_pair(0, 1)
    thetas = np.linspace(0, np.pi, 25)
    rows = []
    for th in thetas:
        o = ProtocolOptions(env_theta=(float(th),))
        unc = evaluate(V, o)
        ctl = evaluate(V, o, control_env=True)
        # fringe visibility: scan relative branch phase, controller undoes lab only
        # interferometer phase is scanned in the forward circuit only; the
        # controller's undo is the inverse of the phase-free circuit
        fr = []
        n = N + 1
        undo = [g for g in inverse(protocol(V, o)) if not lab6.is_env_op(g)]
        for ph in np.linspace(0, 2 * np.pi, 17)[:-1]:
            fwd = protocol(V, ProtocolOptions(env_theta=(float(th),), phase=float(ph)))
            r2 = DensityMatrix(n).run(fwd).run(undo)
            fr.append(float(r2.probs().reshape(2**N, -1)[0].sum()))
        fr = np.array(fr)
        vis = (fr.max() - fr.min()) / (fr.max() + fr.min())
        # which-way distinguishability = trace distance between the two env records
        e0 = np.array([1, 0], complex)
        e1 = np.array([np.cos(th / 2), np.sin(th / 2)], complex)
        D = float(np.sqrt(1 - abs(np.vdot(e0, e1)) ** 2))
        # does an uncontrolled record betray the exchange?  after step 6 the
        # environment still points at the ORIGINAL branch b = 1 - F_final.
        n = N + 1
        rho = DensityMatrix(n).run(protocol(V, o)).matrix()
        # Helstrom guess of original branch from E, compared with final F
        p_detect = 0.5 * (1 + D)
        rows.append({
            "theta": float(th), "gamma": float(np.cos(th / 2)),
            "success": unc["success"], "return_lab_uncontrolled_env": unc["return_zero_lab"],
            "return_controlled_env": ctl["return_zero"], "visibility": float(vis),
            "distinguishability": D, "V2_plus_D2": float(vis**2 + D**2),
            "p_exchange_detected_by_env": p_detect,
            "trace_check": float(np.real(np.trace(rho))),
        })
    return {"rows": rows}


def scaling_section() -> dict:
    """Coherent recovery when k records are created and only some are controlled.
    Exact statevector for k <= 8, compared with prod cos(theta_i/2)."""
    V = V_from_pair(0, 1)
    res = []
    for th in (0.2, 0.5, 1.0):
        for k in range(0, 9):
            o = ProtocolOptions(env_theta=(th,) * k)
            n = N + k
            circ = protocol(V, o)
            sv = Statevector(n).run(circ)
            for n_ctrl in sorted({0, k // 2, k}):
                ctrl = set(range(N, N + n_ctrl))
                undo = [g for g in inverse(circ) if not lab6.is_env_op(g) or all(q in ctrl or q < N for q in g.qubits)]
                s2 = Statevector(n, sv.vec()).run(undo)
                p_lab = float(s2.probs().reshape(2**N, -1)[0].sum())
                theory = 0.5 * (1 + np.cos(th / 2) ** (k - n_ctrl))
                res.append({"theta": th, "k_records": k, "k_controlled": n_ctrl, "return_lab": p_lab, "theory": float(theory)})
    # extrapolation: records needed to drive coherence below 1e-3 for weak coupling
    extrap = []
    for th in (1e-3, 1e-2, 1e-1):
        k_needed = np.log(1e-3) / np.log(np.cos(th / 2))
        extrap.append({"theta": th, "uncontrolled_records_for_gamma_1e-3": float(k_needed)})
    return {"rows": res, "extrapolation": extrap}


# ------------------------------------------------------------- noisy runs --
def _qc(circ, n, measure=True):
    qc = lab6.to_qiskit(circ, n)
    if measure:
        qc.measure_all()
    return qc


def _variant_circuits(V, name):
    """Returns list of (weight, protocol circuit, return-test circuit)."""
    o = VARIANTS[name]
    if name == "dephased":
        # Pauli-twirl realisation of full dephasing: a random Z on Q that the
        # controller does NOT know about, so its undo is the inverse of the
        # coherent circuit.  (v1 of this script wrongly undid the Z as well;
        # see results/wp1/DEVIATIONS.md.)
        out = []
        coherent = protocol(V, ProtocolOptions())
        for z in (False, True):
            base = coherent[:3] + [op("z", 0)] + coherent[3:] if z else list(coherent)
            out.append((0.5, base, base + inverse(coherent)))
        return out
    c = protocol(V, o)
    return [(1.0, c, c + inverse(c))]


def _probs_from_counts(counts, n):
    p = np.zeros(2**n)
    tot = sum(counts.values())
    for k, v in counts.items():
        p[int(k.replace(" ", ""), 2)] += v / tot  # qiskit: qubit 0 is the LAST char
    # reverse bit order to our MSB=qubit0 convention
    idx = np.array([int(format(i, f"0{n}b")[::-1], 2) for i in range(2**n)])
    return p[idx]


def noisy_section(backend_name, runs=10, shots=4000, n_random=20) -> dict:
    from qiskit import transpile
    from qiskit_aer import AerSimulator
    from qiskit_ibm_runtime import fake_provider

    backend = getattr(fake_provider, backend_name)()
    sim = AerSimulator.from_backend(backend)
    out = {"backend": backend.name, "runs": runs, "shots": shots, "pairs": {}}

    def run_metric(circs_weighted, V, seed):
        succ_mask = lab6.success_mask(V)
        s_tot, r_tot = 0.0, 0.0
        for w, c, cr in circs_weighted:
            sh = int(shots * w)
            tq = transpile([_qc(c, N), _qc(cr, N)], backend, optimization_level=1, seed_transpiler=7)
            res = sim.run(tq, shots=sh, seed_simulator=seed).result()
            p1 = _probs_from_counts(res.get_counts(0), N)
            p2 = _probs_from_counts(res.get_counts(1), N)
            s_tot += w * p1[succ_mask].sum()
            r_tot += w * p2[0]
        return s_tot, r_tot

    for m0, m1 in PAIRS:
        V = V_from_pair(m0, m1)
        pr = {}
        for name in VARIANTS:
            cw = _variant_circuits(V, name)
            vals = np.array([run_metric(cw, V, 1000 + r) for r in range(runs)])
            tq = transpile(_qc(cw[0][1], N), backend, optimization_level=1, seed_transpiler=7)
            pr[name] = {
                "success_runs": vals[:, 0].tolist(), "return_runs": vals[:, 1].tolist(),
                "success_mean": float(vals[:, 0].mean()), "return_mean": float(vals[:, 1].mean()),
                "two_qubit_gates": int(sum(v for k, v in tq.count_ops().items() if k in ("ecr", "cz", "cx"))),
                "depth": int(tq.depth()),
            }
        out["pairs"][f"{m0}{m1}"] = pr

    # held-out random programs
    rng = np.random.default_rng(2026)
    rnd = []
    for i in range(n_random):
        V = random_V(rng)
        cw = _variant_circuits(V, "coherent")
        vals = np.array([run_metric(cw, V, 2000 + r) for r in range(3)])
        tq = transpile(_qc(cw[0][1], N), backend, optimization_level=1, seed_transpiler=7)
        n2q = int(sum(v for k, v in tq.count_ops().items() if k in ("ecr", "cz", "cx")))
        t = message_table(V)
        rnd.append({"i": i, "len_V": len(V), "two_qubit_gates": n2q, "informative": t["m"][0] != t["m"][1],
                    "success_mean": float(vals[:, 0].mean()), "return_mean": float(vals[:, 1].mean())})
    out["random_programs"] = rnd
    return out


def implementation_check() -> dict:
    """Run the exact circuits used for the noisy runs on a noiseless simulator
    and compare with the ideal density-matrix predictions."""
    from qiskit import transpile
    from qiskit_aer import AerSimulator

    sim = AerSimulator(method="statevector")
    worst = 0.0
    rows = {}
    for m0, m1 in PAIRS:
        V = V_from_pair(m0, m1)
        mask = lab6.success_mask(V)
        for name, o in VARIANTS.items():
            ideal = evaluate(V, o)
            s_tot, r_tot = 0.0, 0.0
            for w, c, cr in _variant_circuits(V, name):
                res = sim.run(transpile([_qc(c, N), _qc(cr, N)], sim), shots=20000, seed_simulator=3).result()
                s_tot += w * _probs_from_counts(res.get_counts(0), N)[mask].sum()
                r_tot += w * _probs_from_counts(res.get_counts(1), N)[0]
            dev = max(abs(s_tot - ideal["success"]), abs(r_tot - ideal["return_zero"]))
            worst = max(worst, dev)
            rows[f"{m0}{m1}/{name}"] = {"success": s_tot, "return": r_tot, "ideal_success": ideal["success"], "ideal_return": ideal["return_zero"]}
    return {"max_abs_deviation": worst, "pass(<0.02)": worst < 0.02, "rows": rows}


def corrected_P2(backend_name, runs=10, shots=4000) -> dict:
    """Post-hoc re-run of the dephased control only, with the corrected
    construction; same seeds, shots and test as pre-registered."""
    from qiskit import transpile
    from qiskit_aer import AerSimulator
    from qiskit_ibm_runtime import fake_provider

    backend = getattr(fake_provider, backend_name)()
    sim = AerSimulator.from_backend(backend)
    out = {}
    for m0, m1 in PAIRS:
        V = V_from_pair(m0, m1)
        mask = lab6.success_mask(V)
        cw = _variant_circuits(V, "dephased")
        tq = [transpile([_qc(c, N), _qc(cr, N)], backend, optimization_level=1, seed_transpiler=7) for _, c, cr in cw]
        vals = []
        for r in range(runs):
            s_tot, r_tot = 0.0, 0.0
            for (w, _, _), t in zip(cw, tq):
                res = sim.run(t, shots=int(shots * w), seed_simulator=1000 + r).result()
                s_tot += w * _probs_from_counts(res.get_counts(0), N)[mask].sum()
                r_tot += w * _probs_from_counts(res.get_counts(1), N)[0]
            vals.append((s_tot, r_tot))
        vals = np.array(vals)
        out[f"{m0}{m1}"] = {"success_runs": vals[:, 0].tolist(), "return_runs": vals[:, 1].tolist(),
                            "success_mean": float(vals[:, 0].mean()), "return_mean": float(vals[:, 1].mean())}
    return out


def welch_ci(a, b, alpha):
    a, b = np.asarray(a), np.asarray(b)
    d = a.mean() - b.mean()
    va, vb = a.var(ddof=1) / len(a), b.var(ddof=1) / len(b)
    se = np.sqrt(va + vb)
    if se == 0:
        return d, d, d
    dof = (va + vb) ** 2 / (va**2 / (len(a) - 1) + vb**2 / (len(b) - 1))
    h = stats.t.ppf(1 - alpha / 2, dof) * se
    return d, d - h, d + h


def evaluate_preregistered(noisy) -> dict:
    alpha = 0.05 / 4
    verdict = {}
    P = noisy["pairs"]
    p1 = []
    for k in ("01", "10"):
        d, lo, hi = welch_ci(P[k]["coherent"]["success_runs"], P[k]["omit_swap"]["success_runs"], alpha)
        p1.append({"pair": k, "diff": d, "ci": [lo, hi], "pass": lo > 0})
    p2, p3, p4 = [], [], []
    for k in P:
        d, lo, hi = welch_ci(P[k]["coherent"]["return_runs"], P[k]["dephased"]["return_runs"], alpha)
        p2.append({"pair": k, "diff": d, "ci": [lo, hi], "pass": lo > 0})
        d3 = P[k]["coherent"]["success_mean"] - P[k]["dephased"]["success_mean"]
        p3.append({"pair": k, "diff": d3, "pass": abs(d3) < 0.03})
        d4 = P[k]["coherent"]["success_mean"] - P[k]["single_branch"]["success_mean"]
        p4.append({"pair": k, "diff": d4, "pass": abs(d4) < 0.03})
    rnd = noisy["random_programs"]
    rho, pval = stats.spearmanr([r["two_qubit_gates"] for r in rnd], [r["success_mean"] for r in rnd])
    verdict["P1_exchange"] = {"tests": p1, "pass": all(t["pass"] for t in p1)}
    verdict["P2_return_witnesses_coherence"] = {"tests": p2, "pass": all(t["pass"] for t in p2)}
    verdict["P3_success_blind_to_coherence"] = {"tests": p3, "pass": all(t["pass"] for t in p3)}
    verdict["P4_no_second_branch_needed"] = {"tests": p4, "pass": all(t["pass"] for t in p4)}
    verdict["P5_heldout_programs"] = {"spearman_rho": float(rho), "p": float(pval), "pass": bool(rho < 0 and pval < 0.05)}
    return verdict


# ---------------------------------------------------------------- figures --
def figures(ideal, env, scal, noisy_all):
    OUT.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False})
    names = list(VARIANTS)
    # fig 1: success / return, ideal vs noisy, informative pair 01
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.2), sharey=True)
    for ax, metric, label in ((axes[0], "success", "exchange success"), (axes[1], "return", "return to |000000⟩")):
        x = np.arange(len(names))
        w = 0.8 / (1 + len(noisy_all))
        key = "success" if metric == "success" else "return_zero"
        ax.bar(x - 0.4 + w / 2, [ideal["01"][n][key] for n in names], w, label="ideal", color="#4C5B8A")
        for j, (bn, nz) in enumerate(noisy_all.items()):
            fix = nz.get("P2_corrected_post_hoc", {}).get("dephased_v2", {})
            runs = [fix["01"][f"{metric}_runs"] if (n == "dephased" and fix) else nz["pairs"]["01"][n][f"{metric}_runs"] for n in names]
            m = [np.mean(r) for r in runs]
            e = [1.96 * np.std(r, ddof=1) / np.sqrt(len(r)) for r in runs]
            ax.bar(x - 0.4 + w * (j + 1.5), m, w, yerr=e, label=bn, color=["#C9822B", "#5E9C76"][j % 2])
        ax.set_xticks(x, [n.replace("_", "\n") for n in names])
        ax.set_title(f"{label} (messages m0=0, m1=1)")
        ax.set_ylim(0, 1.05)
    axes[0].legend(frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(OUT / "fig1_variants.png", dpi=160)
    plt.close(fig)

    # fig 2: environment records
    r = env["rows"]
    th = [x["theta"] for x in r]
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.2))
    ax = axes[0]
    ax.plot(th, [x["visibility"] for x in r], label="fringe visibility V = |γ|")
    ax.plot(th, [x["distinguishability"] for x in r], label="which-way distinguishability D")
    ax.plot(th, [x["V2_plus_D2"] for x in r], "k--", lw=1, label="V² + D²")
    ax.set_xlabel("record strength θ  (γ = cos θ/2)")
    ax.legend(frameon=False, fontsize=8)
    ax.set_title("Englert duality for one environment record")
    ax = axes[1]
    ax.plot(th, [x["success"] for x in r], label="exchange success")
    ax.plot(th, [x["return_lab_uncontrolled_env"] for x in r], label="return, env NOT controlled")
    ax.plot(th, [x["return_controlled_env"] for x in r], label="return, env controlled")
    ax.plot(th, [x["p_exchange_detected_by_env"] for x in r], ":", label="P(env reveals exchange)")
    ax.set_xlabel("record strength θ")
    ax.set_ylim(0, 1.05)
    ax.legend(frameon=False, fontsize=8, loc="lower left")
    ax.set_title("What an uncontrolled record changes")
    fig.tight_layout()
    fig.savefig(OUT / "fig2_environment.png", dpi=160)
    plt.close(fig)

    # fig 3: scaling
    fig, ax = plt.subplots(figsize=(4.8, 3.2))
    for thv, c in zip((0.2, 0.5, 1.0), ("#4C5B8A", "#C9822B", "#5E9C76")):
        rows = [x for x in scal["rows"] if x["theta"] == thv and x["k_controlled"] == 0]
        ax.plot([x["k_records"] for x in rows], [2 * x["return_lab"] - 1 for x in rows], "o", color=c, label=f"θ={thv}")
        ks = np.linspace(0, 8, 50)
        ax.plot(ks, np.cos(thv / 2) ** ks, "-", color=c, lw=1)
    ax.set_xlabel("uncontrolled environment records k")
    ax.set_ylabel("recoverable coherence 2·P(return)−1")
    ax.set_title("Coherence decays as ∏ cos(θᵢ/2)")
    ax.legend(frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(OUT / "fig3_scaling.png", dpi=160)
    plt.close(fig)

    if noisy_all:
        fig, ax = plt.subplots(figsize=(4.8, 3.2))
        for (bn, nz), c in zip(noisy_all.items(), ("#C9822B", "#5E9C76")):
            rr = nz["random_programs"]
            ax.scatter([x["two_qubit_gates"] for x in rr], [x["success_mean"] for x in rr], s=14, color=c, label=bn)
        ax.set_xlabel("transpiled two-qubit gates")
        ax.set_ylabel("exchange success (noise model)")
        ax.set_title("20 held-out observer programs")
        ax.legend(frameon=False, fontsize=8)
        fig.tight_layout()
        fig.savefig(OUT / "fig4_heldout_noise.png", dpi=160)
        plt.close(fig)


def crosscheck_qiskit() -> float:
    """Max |amplitude difference| between our simulator and qiskit's."""
    from qiskit.quantum_info import Statevector as QSV

    rng = np.random.default_rng(7)
    worst = 0.0
    Vs = [V_from_pair(*p) for p in PAIRS] + [random_V(rng) for _ in range(30)]
    for V in Vs:
        for o in (ProtocolOptions(), ProtocolOptions(omit_swap=True), ProtocolOptions(env_theta=(0.7, 1.9))):
            n = lab6.n_qubits(o)
            c = protocol(V, o)
            ours = Statevector(n).run(c).vec()
            theirs = QSV(lab6.to_qiskit(c, n)).data
            idx = np.array([int(format(i, f"0{n}b")[::-1], 2) for i in range(2**n)])
            worst = max(worst, float(np.max(np.abs(ours - theirs[idx]))))
    return worst


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true", help="skip noisy simulation")
    ap.add_argument("--backends", default="FakeBrisbane,FakeTorino")
    ap.add_argument("--refresh-env", action="store_true", help="recompute environment sweep + figures only")
    ap.add_argument("--correct-p2", action="store_true",
                    help="load wp1_results.json, add implementation check and corrected P2 (post hoc)")
    args = ap.parse_args()
    if args.refresh_env:
        res = json.loads((OUT / "wp1_results.json").read_text())
        res["environment"] = environment_sweep()
        (OUT / "wp1_results.json").write_text(json.dumps(res, indent=1, default=float))
        figures(res["ideal"], res["environment"], res["scaling"], res["noisy"])
        r = res["environment"]["rows"]
        print("max |V - gamma|:", max(abs(x["visibility"] - abs(x["gamma"])) for x in r),
              " max |V^2+D^2-1|:", max(abs(x["V2_plus_D2"] - 1) for x in r))
        return
    if args.correct_p2:
        res = json.loads((OUT / "wp1_results.json").read_text())
        res["implementation_check_v2"] = implementation_check()
        print("implementation check (v2 circuits, noiseless):", res["implementation_check_v2"]["max_abs_deviation"])
        alpha = 0.05 / 4
        for bn, nz in res["noisy"].items():
            fix = corrected_P2(bn)
            tests = []
            for k in nz["pairs"]:
                d, lo, hi = welch_ci(nz["pairs"][k]["coherent"]["return_runs"], fix[k]["return_runs"], alpha)
                tests.append({"pair": k, "diff": d, "ci": [lo, hi], "pass": lo > 0,
                              "dephased_v2_return_mean": fix[k]["return_mean"]})
            nz["P2_corrected_post_hoc"] = {"dephased_v2": fix, "tests": tests, "pass": all(t["pass"] for t in tests),
                                           "note": "deviation from pre-registration; see DEVIATIONS.md"}
            # P3 re-checked with the corrected dephased circuits (success read-out is unchanged by the fix)
            nz["P3_recheck_v2"] = [{"pair": k, "diff": nz["pairs"][k]["coherent"]["success_mean"] - fix[k]["success_mean"]} for k in fix]
            print(bn, "corrected P2:", "PASS" if nz["P2_corrected_post_hoc"]["pass"] else "FAIL",
                  {t["pair"]: (round(t["diff"], 3), round(t["dephased_v2_return_mean"], 3)) for t in tests})
        (OUT / "wp1_results.json").write_text(json.dumps(res, indent=1, default=float))
        figures(res["ideal"], res["environment"], res["scaling"], res["noisy"])
        return
    OUT.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    res = {"ideal": ideal_section()}
    res["held_out_programs_ideal"] = held_out_programs()
    res["environment"] = environment_sweep()
    res["scaling"] = scaling_section()
    res["crosscheck_max_abs_diff_vs_qiskit"] = crosscheck_qiskit()
    noisy_all = {}
    if not args.quick:
        for bn in args.backends.split(","):
            nz = noisy_section(bn)
            nz["preregistered_verdicts"] = evaluate_preregistered(nz)
            noisy_all[bn] = nz
    res["noisy"] = noisy_all
    res["runtime_s"] = time.time() - t0
    (OUT / "wp1_results.json").write_text(json.dumps(res, indent=1, default=float))
    figures(res["ideal"], res["environment"], res["scaling"], noisy_all)
    # console summary
    print("cross-check vs qiskit:", res["crosscheck_max_abs_diff_vs_qiskit"])
    for k, row in res["ideal"].items():
        print(k, {n: (row[n]["success"], row[n]["return_zero"]) for n in VARIANTS})
    print("held-out ideal:", res["held_out_programs_ideal"])
    for bn, nz in noisy_all.items():
        print("==", bn)
        for k, pr in nz["pairs"].items():
            print(k, {n: (round(v["success_mean"], 3), round(v["return_mean"], 3), v["two_qubit_gates"]) for n, v in pr.items()})
        for h, v in nz["preregistered_verdicts"].items():
            print(" ", h, "PASS" if v["pass"] else "FAIL")
    print(f"done in {res['runtime_s']:.1f}s")


if __name__ == "__main__":
    main()
