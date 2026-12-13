"""WP4b post-hoc sensitivity analysis (NOT pre-registered): gauge-fixed H2.

The pre-registered H2 fit lets every tomography parameter move, including
gauge directions along which H0 is flat but the nonlinear term (written in the
model's frame) is not.  WP4d found that this inflates the null LR on small
designs.  This script repeats the WP4b parametric analysis on the same eight
datasets with the H2 fit restricted to the directions H0's Hessian identifies
(see wp4d_design.fit_h2_gauge_fixed), applies the same pre-registered decision
rule, and compares with the revealed truth.  Run after unblinding only.

    PYTHONPATH=src python scripts/wp4b_posthoc_gauge.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import torch
from scipy import stats

sys.path.insert(0, str(Path(__file__).resolve().parent))
from wp4b_blind_anomaly import fit_h0_h2, total_loglik  # noqa: E402
from wp4d_design import fit_h2_gauge_fixed  # noqa: E402

torch.set_default_dtype(torch.float64)
OUT = Path("results/wp4b")


def main():
    torch.set_num_threads(2)
    truth = {r["dataset"]: r for r in json.loads((OUT / "unblinded.json").read_text())["rows"]}
    rows = []
    for name in sorted(truth, key=lambda s: int(s[1:])):
        halves = torch.load(OUT / f"{name}.pt")
        row = {"dataset": name, "eps_true": truth[name]["eps_true"], "preregistered_eps_combined": truth[name]["eps_combined"],
               "preregistered_call": truth[name]["call_parametric"]}
        for h in ("discovery", "replication"):
            d = halves[h]
            h0, _ = fit_h0_h2(d)
            e, se, l2, k = fit_h2_gauge_fixed(h0, d)
            lr = 2 * (l2 - total_loglik(h0, d))
            row[h] = {"eps_hat": e, "se": se, "LR": lr, "p_LR": float(stats.chi2.sf(max(lr, 0), 1)), "n_identified": k}
        a, b = row["discovery"], row["replication"]
        row["call"] = bool(a["p_LR"] < 1e-3 and b["p_LR"] < 1e-3 and np.sign(a["eps_hat"]) == np.sign(b["eps_hat"]))
        w = np.array([1 / a["se"] ** 2, 1 / b["se"] ** 2])
        comb = float((w * np.array([a["eps_hat"], b["eps_hat"]])).sum() / w.sum())
        cse = float(1 / np.sqrt(w.sum()))
        row.update({"eps_combined": comb, "ci95": [comb - 1.96 * cse, comb + 1.96 * cse],
                    "covered": bool(abs(comb - row["eps_true"]) <= 1.96 * cse)})
        rows.append(row)
        print(name, json.dumps({k: row[k] for k in ("eps_true", "eps_combined", "ci95", "call", "preregistered_eps_combined")}), flush=True)
    nz = [r for r in rows if r["eps_true"] != 0]
    res = {"note": "post-hoc sensitivity analysis, not pre-registered; same data and decision rule as WP4b",
           "rows": rows,
           "false_positives": sum(r["call"] for r in rows if r["eps_true"] == 0),
           "detected": sum(r["call"] for r in nz), "n_anomalous": len(nz),
           "coverage": float(np.mean([r["covered"] for r in rows])),
           "shrunk_toward_zero": sum(abs(r["eps_combined"]) < abs(r["eps_true"]) for r in nz),
           "same_sign_as_truth": sum(np.sign(r["eps_combined"]) == np.sign(r["eps_true"]) for r in nz)}
    (OUT / "posthoc_gauge_fixed.json").write_text(json.dumps(res, indent=1, default=float))
    print(json.dumps({k: v for k, v in res.items() if k != "rows"}, default=float))


if __name__ == "__main__":
    main()
