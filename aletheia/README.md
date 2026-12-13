# Project Aletheia: pilot implementation (WP1–WP4, simulation only)

This directory carries out the computational work packages of the research
proposal *Project Aletheia: Physics-native intelligence and the Everett
communication problem* (v1.0, 13 Dec 2026). Results and caveats are in
[`REPORT.md`](REPORT.md).

Everything here runs on a laptop CPU. No quantum hardware, no experimental
archive and no language model was used. "Device" noise comes from Qiskit Aer
noise models built from published calibration snapshots of two IBM backends.

## Layout

```
src/aletheia/
  qsim.py        NumPy statevector + density-matrix simulator (cross-checked against Qiskit)
  lab6.py        six-qubit Wigner's-friend lab, Violaris branch-exchange protocol, controls
  labsearch.py   exact classical tracker of the lab for protocol search
  platforms.py   simulated measurement platforms A, B (one qubit) and C (two qubits)
  models.py      latent world model (RSSM-style), JEPA-style model, classical finite-state
                 models, gate-set-tomography MLE, lookup baselines, training and evaluation
scripts/
  wp1_benchmark.py        WP1  circuit benchmark, controls, environment records, noise models
  wp2_world_model.py      WP2  predictive models vs tomography and classical baselines
  wp3_inverse_search.py   WP3  exhaustive + learned-model-guided protocol search (exchange family withheld)
  wp4_geometry.py         WP4  predictive-state rank, latent geometry, invariants, controllability
  wp4b_blind_anomaly.py   WP4b blinded injection of a state-dependent (nonlinear) term
  wp4c_transfer.py        WP4c transfer of learned geometry to a second platform
  wp3b_model_search.py    WP3b why the learned search failed: ranking diagnostic + CEM search
  wp3c_model_bfs.py       WP3c search inside the learned model with predictive-state deduplication
  wp4d_design.py          WP4d Fisher-information experiment design, null calibration, gauge-fixed H2
  wp4b_posthoc_gauge.py   WP4b post-hoc (not pre-registered) re-analysis with the gauge-fixed H2
  make_figures.py         summary figures in results/figures/
site/index.html           the published results page (self-contained HTML)
prereg/                   pre-registrations, committed before the corresponding runs
results/                  JSON results and figures (model weights and datasets are git-ignored)
tests/                    consistency tests (simulator vs Qiskit, tracker vs density matrix, ...)
```

## Reproduce

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
export PYTHONPATH=src
python scripts/wp1_benchmark.py                 # ~15 min (noise-model runs dominate)
python scripts/wp1_benchmark.py --correct-p2    # post-hoc correction, see results/wp1/DEVIATIONS.md
for P in A B C; do python scripts/wp2_world_model.py --platform $P; done
for P in A B C; do python scripts/wp2_world_model.py --platform $P --polish-tomography; done
python scripts/wp3_inverse_search.py
python scripts/wp3b_model_search.py             # needs results/wp3/wp3_results.json; saves lab_model.pt
python scripts/wp3c_model_bfs.py                # needs results/wp3/lab_model.pt
for P in A B C; do python scripts/wp4_geometry.py --platform $P; done
python scripts/wp4c_transfer.py
python scripts/wp4b_blind_anomaly.py --generate   # new hidden key (OS entropy)
python scripts/wp4b_blind_anomaly.py --analyse
python scripts/wp4b_blind_anomaly.py --unblind
python scripts/wp4d_design.py
python scripts/wp4b_posthoc_gauge.py              # post hoc, after unblinding
python scripts/make_figures.py
PYTHONPATH=src:scripts python -m pytest -q tests
```

The blinded datasets used for the reported WP4b run can be regenerated from
the seed in `results/wp4b/sealed_key_revealed.json`, which was published only
after unblinding. Its SHA-256 matches the commitment in `key_sha256.txt`,
which was committed before the analysis.
