# WP1 pre-registration: six-qubit branch-exchange benchmark

Written and committed **before** any noisy simulation was run. The ideal
(noiseless) numbers below come from exact density-matrix calculation, which is
deterministic, so they are predictions, not results. The git history shows the
order: this file is committed first, then `scripts/wp1_benchmark.py` output.

## What is being tested

Violaris's branch-exchange protocol (arXiv:2601.08102 v3, Fig. 2) on registers
Q, R, F, A, M, P. Observer dynamics `V(m0, m1) = CX(F→A) · [X(M) if m0] · [CX(F→M) if m0≠m1]`.
This is a reversible information-processing demonstration. It is not a device
for contacting another world. Nothing below can count as evidence for Everett
over other interpretations with the same unitary predictions.

## Circuit variants (each for all four message pairs)

| Variant | Definition |
|---|---|
| `coherent` | full protocol, steps 1–6 |
| `omit_swap` | step 5 (flip Q, R, F) removed |
| `omit_uncompute` | step 4 (V†) removed |
| `dephased` | equal mixture of the coherent circuit with and without Z on Q after step 1 (= full dephasing of the branch) |
| `single_branch` | Q prepared in \|0⟩ instead of \|+⟩: there is only one branch |

Two read-outs per variant: **success** = P(Q=R=F=b, A=a_b, M=m_b, P=m_{1−b}) after
step 6; **return** = P(000000) after the controller applies the inverse of every
unitary in the circuit (including the preparation).

## Ideal predictions (exact)

| Variant | success (m0≠m1) | success (m0=m1) | return |
|---|---|---|---|
| coherent | 1.00 | 1.00 | 1.00 |
| omit_swap | 0.00 | 1.00 | 1.00 |
| omit_uncompute | 0.50 (0,1) / 0.00 (1,0) | 0.50 (0,0) / 0.00 (1,1) | 1.00 |
| dephased | 1.00 | 1.00 | 0.50 |
| single_branch | 1.00 | 1.00 | 1.00 |

Pairs with m0 = m1 cannot tell an exchange from no exchange and are reported
but excluded from the exchange test.

## Noise models

Aer noise models built from two calibration snapshots in
`qiskit-ibm-runtime 0.52.1`: `FakeBrisbane` (Eagle, ECR) and `FakeTorino` (Heron, CZ).
Transpile at `optimization_level=1`, `seed_transpiler=7`. These are fixed snapshots
of past device calibrations, not live hardware.

Shots: 4000 per circuit per run. 10 runs with simulator seeds 1000–1009. For
`dephased`, each run uses 2000 shots of each of the two circuits.

## Hypotheses and tests (per backend)

Per-run means; 95 % Welch CI on differences across the 10 runs; Bonferroni
over the 4 message pairs where a hypothesis is tested per pair (α = 0.0125).

* **P1 (exchange works):** success(coherent) − success(omit_swap) > 0 for both
  m0≠m1 pairs; CI excludes 0.
* **P2 (coherence is witnessed only by the return test):** return(coherent) −
  return(dephased) > 0 for all 4 pairs; CI excludes 0.
* **P3 (message assignment is blind to coherence):** |success(coherent) −
  success(dephased)| < 0.03 for all pairs.
* **P4 (no second branch needed for the output):** |success(coherent) −
  success(single_branch)| < 0.03 for all pairs.
* **P5 (held-out programs):** 20 random F-controlled reversible programs V
  (RNG seed 2026, depth 1–12, gates from {X, CX, CCX, SWAP} on F, A, M with F
  never a target). Ideal success = 1 for every one. Under noise, success falls
  with transpiled two-qubit gate count: Spearman ρ < 0, p < 0.05.

## Analysis rules

* No re-running with new seeds after looking at results. A failed prediction is
  reported as failed.
* Noise-induced errors are classified as errors, never as "communication".
* No physical claim beyond "the circuit behaves as unitary QM plus the stated
  noise model predicts" can follow from any outcome of this benchmark.
