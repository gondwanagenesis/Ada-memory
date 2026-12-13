# Project Aletheia: pilot report (WP1–WP4, simulation only)

*Report on the computational work packages of "Project Aletheia: Physics-native
intelligence and the Everett communication problem" (v1.0, 13 Dec 2026).
Everything was run on a 4-core CPU in simulation. No quantum processor,
experimental archive or language model was used. Numbers come from
`results/**.json`; scripts and seeds are listed in [`README.md`](README.md).*

## Summary

| work package | proposal's gate | outcome |
|---|---|---|
| **WP1** circuit benchmark | Reproduce the six-qubit protocol and the inverse control, with controls, pre-registration, a noise model and CIs | **Met in simulation.** All ideal values match exactly. Under two IBM noise models, 4 of 5 pre-registered tests passed as run. One (P2) failed because of an implementation bug; the bug is disclosed and the corrected re-run passes post hoc. No hardware was used. |
| **WP2** predictive model | Report held-out likelihood, calibration and extrapolation against tomography and classical baselines | **Met.** A 0.1 M-parameter latent model is within about 2×10⁻⁴ nats/shot of the true generating distribution in distribution and beats every classical finite-state baseline. It does **not** match tomography with the correct gate set (tomography is essentially exact by construction on one qubit) and extrapolates worse to unseen control parameters. On two qubits it beats a polished tomography fit in distribution (0.0012 vs 0.0093), which itself did not reach its estimation floor, but loses on unseen parameters. |
| **WP3** inverse search | Withhold the branch-swap family; check whether the model recovers an equivalent protocol | **Met, with a caveat on method.** Exact search over a 50-action alphabet proves the minimal length is 5; every minimal solution is Violaris's protocol, and a second, label-keeping class appears from length 8. The learned model, never shown an exchange, scores the protocol at 0.99, above all 200 000 random sequences. Searching inside the model organised by predictive state recovers 9 minimal solutions, all verified exactly on fresh programs. Beam search and CEM fail, even with a perfect simulator, because the objective is deceptive. |
| **WP4** geometry and transfer | Latent dimension, invariants, controllability and noise sensitivity across seeds; independent probes; second platform | **Met on one qubit, not on two.** All models recover predictive-state rank 4, latents are affine images of the Bloch ball (R² up to 0.99), purity is rediscovered as the invariant broken only by idle, and the Lie closure has dimension 3. Transfer to a second platform helps with little data and hurts with more. On two qubits, the learned models match the first 16 singular values of the predictive state but show no cutoff after them. A blinded injection test had 0/3 false positives and detected 1/5 injected anomalies (the strongest). Choosing experiments by information cut the standard error by 3.4× (about 11× in shots). It also exposed an anti-conservative gauge flaw in the H₂ test, which was fixed and calibrated. |
| WP5 new-physics tests | Conditional on 1–4; needs a laboratory partner | **Not run.** Only the literature check was done (§6). |

What this pilot **does not** show:
- It shows nothing about a communication channel to an uncontrolled branch. Every successful exchange here is ordinary unitary control of every record (H₁ ⊂ H₀), as the proposal anticipates.
- No hardware was used. The "device" results come from Qiskit Aer noise models built from published calibration snapshots of IBM Brisbane and Torino. The proposal's own condition was "verify hardware access; if unavailable, stay in simulation".
- The learned model's geometry was validated on systems whose true state space is known. That is the point of a pilot, but it is not evidence of a "universal" geometry.

---

## 1. WP1: six-qubit branch-exchange benchmark

**Setup.** Violaris's protocol (arXiv:2601.08102 v3) runs on registers Q, R, F, A, M, P:
1. H(Q), then copy Q's basis record to F and R.
2. Apply V controlled by F.
3. Copy M to P.
4. Apply V†.
5. Flip Q, R and F.
6. Apply V again.

It was run in an independent NumPy simulator (`src/aletheia/qsim.py`, `lab6.py`). The cross-check against Qiskit agrees to a maximum amplitude difference of 0.0 over 102 circuits.

The controls:
- four message pairs;
- omitted swap;
- omitted uncompute;
- dephased mixture;
- 200 random held-out reversible observer programs;
- a **single-branch control** that the proposal does not list: Q prepared in |0⟩, so there is no second branch.

Noisy runs used Aer noise models from the FakeBrisbane (Eagle, ECR) and FakeTorino (Heron, CZ) snapshots: 10 runs × 4000 shots per circuit. Everything was pre-registered in `prereg/WP1_preregistration.md` (commit `066dd19`) before the noisy runs.

**Ideal results.** All match the pre-registration exactly.

| variant | success (m0 ≠ m1) | return to \|0…0⟩ after the controller's undo |
|---|---|---|
| coherent | 1.00 | 1.00 |
| omit swap | 0.00 | 1.00 |
| omit uncompute | 0.50 / 0.00 | 1.00 |
| dephased | 1.00 | **0.50** |
| single branch (no superposition) | **1.00** | 1.00 |

All 200 random observer programs give success 1.000 and return 1.000; their dephased versions return 0.500.

The single-branch row makes the proposal's warning concrete. Message-assignment success is reproduced *without any second branch*. Only the return test witnesses coherence.

**Noise-model results** (pre-registered tests; 95 % Welch CIs, Bonferroni over 4 pairs):

| hypothesis | FakeBrisbane | FakeTorino |
|---|---|---|
| P1 exchange works (coherent − omit-swap success, m0 ≠ m1) | pass: Δ = 0.85 [0.84, 0.85] | pass: Δ = 0.82 [0.81, 0.83] |
| P2 return witnesses coherence (coherent − dephased return) | **fail as run** (bug D1) | **fail as run** (bug D1) |
| P2, post-hoc corrected | pass: Δ = 0.38–0.45 | pass: Δ = 0.42–0.47 |
| P3 success is blind to coherence (\|Δ\| < 0.03) | pass (max 0.003) | pass (max 0.004) |
| P4 no second branch needed for success (\|Δ\| < 0.03) | pass (max 0.004) | pass (max 0.003) |
| P5 held-out programs: success falls with 2-qubit gate count | pass: ρ = −0.92 | pass: ρ = −0.97 |

**Deviation D1** (`results/wp1/DEVIATIONS.md`).
- **What went wrong:** the first noisy run built the dephased control so that the return circuit also undid the random Z, which made the control coherent. P2 therefore failed as pre-registered.
- **What was kept:** the failed run stays on record (commit `cd35152`).
- **Fix:** a noiseless implementation check, now part of the script, reproduces every pre-registered ideal value to within 0.008. P2 was then re-run with the corrected construction, using the same seeds and the same test.
- **How to weight it:** the corrected P2 is post hoc. A hardware campaign would need a fresh pre-registered run.

**Environment records and scaling.**
- **One uncontrolled record** (overlap γ = cos(θ/2)) reproduces Englert duality exactly: V = |γ|, V² + D² = 1 to 10⁻¹⁶.
  - The message exchange still succeeds 100 % of the time.
  - The controller's return probability falls to (1+|γ|)/2 unless it also controls the record.
  - The record still points to the pre-exchange branch with probability (1+D)/2, so the exchange is not hidden from an uncontrolled environment.
- **k uncontrolled records:** recoverable coherence is ∏ cos(θᵢ/2), confirmed exactly up to k = 8. At θ = 10⁻³ rad per record, about 5.5 × 10⁷ uncontrolled records bring it down to 10⁻³. This is a lower bound on what "macroscopic" branch exchange would have to control.

**Channel capacity of the controlled lab.** Fix one observer's message and let the other's, B, be the input. The receiver reads P. Treating full-pattern success as the receiver's probability of decoding correctly gives a conservative capacity estimate:
- 0.48–0.49 bits per use under the Brisbane noise model;
- 0.45–0.49 bits per use under Torino;
- 1 bit ideally.

In the omit-swap control, P holds the receiver's own message, so the capacity about B is zero by construction. These are capacities of one specific, fully controlled memoryless channel, as the proposal defines them.

## 2. WP2: predictive world models

**Data.** Three simulated platforms, observed only through basis-resolved outcome counts:
- **A:** a transmon-like qubit with over-rotated X90/Y90, H, virtual RZ(θ), and idle WAIT(τ) with detuning, T1 and T2, plus asymmetric readout error.
- **B:** a spin-like qubit with a different gate set: Y90, S, RX(θ) and WAIT; very different T1/T2.
- **C:** two qubits with a CZ gate and ZZ crosstalk during idle, measured in 9 Pauli contexts.

Training data were 8000 random sequences (12000 for C) of lengths 0–8. Every prefix was measured in each context with 50 shots. Models received only action ids, a raw scalar parameter, context ids and counts. They saw no states, labels or physics.

**Models.**
- **Learned:** an RSSM-style stochastic latent model (z₀ learned, z_{t+1} = z_t + F(z_t, a_t), categorical decoder; 0.11 M parameters, 3 seeds), and a JEPA-style model (GRU encoder, latent predictor trained against an EMA target, plus an outcome decoder; 0.10 M parameters).
- **Baselines:** gate-set-tomography MLE (Pauli transfer matrices and Lindblad generators, initialised at nominal targets; Adam then full-batch L-BFGS); classical finite-state stochastic models with K hidden states; marginal and last-action lookups.

**Metric.** Excess negative log-likelihood per shot over the *true* generating probabilities (0 is the best possible score). Total-variation distance to the truth and expected calibration error are in `results/wp2/*/metrics.json`.

Test splits:
- **id:** in-distribution;
- **long:** lengths 9–16;
- **param:** RZ/RX angles in [π, 2π] and WAIT τ in [6, 18], outside the training range.

| platform A (one qubit) | id | long | param |
|---|---|---|---|
| tomography (75 params) | 1×10⁻⁵ | 1×10⁻⁵ | 1×10⁻⁵ |
| RSSM, 3 seeds | 0.0002–0.0003 | 0.003–0.008 | 0.057–0.067 |
| RSSM ensemble | 0.0002 | 0.0024 | 0.048 |
| JEPA-style, 2 seeds | 0.0005–0.0006 | 0.004 | 0.097–0.107 |
| best classical FSM (K = 16, 22 k params) | 0.0035 | 0.016 | 0.088 |
| marginal lookup | 0.140 | 0.129 | 0.132 |

| platform B (one qubit) | id | long | param |
|---|---|---|---|
| tomography (63 params) | ≤ 1×10⁻⁵ | ≤ 1×10⁻⁵ | ≤ 1×10⁻⁵ |
| RSSM, 3 seeds | 0.0003–0.0007 | 0.003–0.011 | 0.094–0.103 |
| JEPA-style | 0.0005 | 0.003 | 0.109 |
| best classical FSM (K = 32) | 0.0023 | 0.0072 | 0.132 |
| marginal lookup | 0.120 | 0.094 | 0.111 |

| platform C (two qubits, 9 contexts) | id | long | param |
|---|---|---|---|
| tomography, Adam only (2367 params) | 0.021 | 0.070 | 0.025 |
| tomography, Adam + full-batch L-BFGS | 0.0093 | **0.046** | **0.011** |
| RSSM, 3 seeds (0.12 M params) | 0.0016–0.0019 | 0.066–0.096 | 0.037–0.045 |
| RSSM ensemble | **0.0012** | 0.049 | 0.032 |
| best classical FSM (K = 64, 274 k params) | 0.050 | 0.132 | 0.072 |
| marginal lookup | 0.236 | 0.264 | 0.224 |

On two qubits the polished tomography fit still sits at 0.009, not at its estimation floor (about 10⁻⁴ here). That points to a local optimum or a small structural mismatch in the fit, which is not resolved. Against that fit, the learned model is 8× better in distribution but worse on unseen parameters. The two are level on longer sequences.

**Reading.**
- The learned models beat every classical finite-state model in and out of distribution, at about 5× fewer parameters than the best of them.
- They do not match tomography that has the correct structural prior (a PTM per gate, Lindblad idle). On one qubit that prior makes tomography essentially exact.
- The model's weak point is *control-parameter extrapolation*: it never saw τ > 6, and its excess NLL there is about 300× its in-distribution value.
- Ensemble spread tracks error. Spearman ρ between ensemble SD and per-context error is 0.65–0.93 across platforms and splits, so the model's uncertainty is informative where it is wrong.

By the proposal's own go/no-go rule ("if a learned model cannot match standard tomography … improve the training data and representation"), the representation should be improved before expanding. The obvious fix is a parameter-equivariant action encoder.

## 3. WP3: inverse protocol search with the exchange family withheld

**Task.** Start from the lab after steps 1–3, with the message already written in each branch. Find a sequence over a 50-action alphabet that
1. leaves every observer program in the exchanged pattern, and
2. leaves the lab coherently reversible: the controller's undo returns |0…0⟩.

The alphabet: X on each of 6 qubits, all 30 CNOTs, RUN (= V), UNRUN (= V†), and 12 **channels** (measure or reset each qubit), so decoherent shortcuts are available. SWAP gates are not in the alphabet.

The objective is checked on 8 observer programs: the 4 message pairs plus 4 random programs. A candidate must also pass a density-matrix check on 30 fresh random programs.

### 3.1 Exact search derives the protocol

An exact classical tracker of the lab state was used for search: two 6-bit strings per program plus decoherence flags. It is validated against the density-matrix simulator on 150 random sequences that include channels.

Breadth-first search with state deduplication and path counting, plus meet-in-the-middle, gives the following.

| length | sequences in the space | coherent solutions, relabel class | coherent solutions, keep class | decohered "solutions" |
|---|---|---|---|---|
| ≤ 4 | 6.4 × 10⁶ | 0 | 0 | 0 |
| **5** | 3.1 × 10⁸ | **20** | 0 | 0 |
| 6 | 1.6 × 10¹⁰ | 848* | 0 | 1160 |
| 7 | 7.8 × 10¹¹ | 37 348 | 0 | – |
| 8 | 3.9 × 10¹³ | 1.30 × 10⁶ | **10** | – |
| 9 | 2.0 × 10¹⁵ | 4.49 × 10⁷ | 172 | – |
| 10 | 9.8 × 10¹⁶ | 1.45 × 10⁹ | 17 898 | – |

Decohered counts come from the exhaustive forward search, which ran to length 6. Lengths 7–10 come from meet-in-the-middle over unitary actions only.

\*Unitary-only count (meet-in-the-middle). The forward search, which also allows channels, counts 1088 coherent relabel solutions at length 6. The extra 240 = 20 × 12 are consistent with the 20 minimal solutions plus one measurement or reset on a qubit that holds the same value in both branches, which is a no-op that does not decohere anything. All counts are in `results/wp3/wp3_results.json`.

**Main findings.**
- **There is no protocol shorter than 5 steps** within this alphabet. This is a proof by exhaustion, and it is the kind of "valid constraint" the proposal asks for.
- **All 20 minimal solutions are Violaris's protocol** up to commuting reorderings, e.g. `UNRUN, X(F), RUN, X(Q), X(R)`. They undo the observers, flip the branch label and the observer record, and re-run, leaving P untouched.
- **A second family keeps the branch labels.** It exchanges the written messages instead of relabelling the observers, e.g. `X(A) X(F) UNRUN CX(A,P) CX(M,P) RUN X(F) X(A)` at length 8.
  - Its final states have fidelity 1.000 with the relabel protocol's on the 8 search programs. This makes concrete the paper's own ambiguity between "exchanging observers" and "exchanging worlds".
  - The length-8 keep solution works only on the 8 search programs: on fresh programs it succeeds 53 % of the time. The length-9 keep solution, `UNRUN X(F) RUN CX(M,P) UNRUN X(F) CX(A,Q) RUN CX(M,P)`, generalises to all 30 fresh programs.
- **Decoherent shortcuts appear at length 6.** 1160 sequences achieve the message pattern but fail the return test, typically by measuring or resetting a branch record. This repeats WP1's lesson: success alone is not evidence of branch exchange.
- Blind random search would need about 1.6 × 10⁷ draws per solution at length 5.

### 3.2 Beam search in the learned model did not find it

A latent model of the lab (0.40 M parameters) was trained on 30 000 random action sequences of length ≤ 10, with 100 shots of outcome distributions per program. Any sequence with a prefix that performs the exchange on every program would have been withheld; none of the 30 000 random sequences did. Held-out accuracy: TV 0.021 on outcomes, return error 0.005.

Beam search (width 512) over the model's predicted objective found no solution at any length from 1 to 8. The best verified true objective stayed at 0.69–0.75, achieved by trivial moves such as X(P), which "flips" a binary message without any exchange.

At that point, as the proposal requires, the answer was **"undetermined"**, not "impossible". §3.3 and §3.4 show why it failed and how it was fixed.

### 3.3 Why: model or search?

**Ranking diagnostic** (`scripts/wp3b_model_search.py`, `results/wp3/wp3b_model_search.json`). The lab model was retrained with the same seed and data. It was then asked to score the known exact solutions, none of which appear in its training data, against 200 000 random sequences of the same length.

| | model's predicted objective | best of 200 000 random sequences | random sequences scoring ≥ the worst solution |
|---|---|---|---|
| 3 stored length-5 solutions | 0.990–0.993 | 0.750 | **0 %** |
| 7 coherent length-6 solutions | 0.990–0.994 | 0.750 | **0 %** |

**The model knows the protocol**: asked about it, the model ranks it first. The model's 20 top random sequences all have a true objective of 0.69–0.75, the trivial X(P)-type plateau.

**Cross-entropy-method search** over whole sequences (population 20 000, 30 iterations, 3 seeds) did not find the protocol at length 5. That holds with the learned model as the scorer and *also with the exact simulator as the scorer* (0 of 6 runs; 600 000 evaluations each). At length 8, where about 1.3 million coherent relabel solutions exist (one sequence in 3 × 10⁷), 0 of 6 runs found one either. The objective is deceptive: a needle (1.0) inside a wide plateau (0.75) that partial protocols do not climb. Beam search and CEM fail on the landscape itself, not because of model error.

### 3.4 Search organised by predictive state recovers the protocol

The exact search succeeds because it merges identical lab states. `scripts/wp3c_model_bfs.py` does the same using only the learned model.
- **Merge rule:** two action prefixes are merged when the model predicts the same observations for them, both now and after four probe actions (UNRUN, RUN, X(F), CX(M,P)). Predictions are rounded to the observation grid: outcome probabilities to {0, ½, 1}, return probability to quarters.
- **What it implements:** a coarse-grained version of the proposal's predictive-state equivalence h ~ h′.
- **Use of the simulator:** none during search; only the final candidates are verified exactly.

| depth | expansions | distinct predicted states (learned model) | distinct true states (exact tracker) |
|---|---|---|---|
| 1 | 50 | 34 | 34 |
| 2 | 1 700 | 699 | 679 |
| 3 | 34 950 | 11 766 | 10 747 |
| 4 | 588 300 | 190 064 | 150 380 |
| 5 | 9 503 200 | (scored only) | |

The model's state abstraction matches the true one exactly at depth 1, then over-splits by 3 %, 9 % and 26 %.

At depth 5, 10 candidates were predicted above 0.9:
- **9 are true solutions.** All are Violaris's protocol with the commuting X gates reordered, e.g. `UNRUN X(F) RUN X(R) X(Q)` and `UNRUN X(F) X(R) X(Q) RUN`. Each passed density-matrix verification on 30 fresh random observer programs, with success and return both 1.000.
- **1 is a near-miss.** `X(F) UNRUN CX(M,P) RUN X(F)` was predicted at 0.93 and is truly 0.9375.

The search took 13 minutes on 2 CPU threads.

**Verdict on WP3.** The learned model alone, with no simulator access during search, **independently recovers the branch-exchange protocol at its proven minimal length**. The search has to be organised by predictive state; beam and evolutionary search over the raw objective fail.

One caveat on "withheld": none of the 30 000 random training sequences happened to perform the exchange (so 0 were removed). The model was never shown the exchange, but no sequences had to be filtered out to ensure that.

## 4. WP4: geometry, invariants, controllability and transfer

### 4.1 Predictive-state geometry (platforms A and B)

**Predictive-state rank.** For 300 histories × 120 test sequences (each read out in every measurement context), the SVD of the matrix of future outcome probabilities has a largest gap after singular value 4 for every model (3 RSSM seeds, 1–2 JEPA seeds, tomography) and for the truth. This is the qubit's operational dimension: 1 + 3 Bloch coordinates. The RSSM spectrum matches the truth's first four singular values to three decimals (A: 1, 0.263, 0.234, 0.216). Its 5th singular value (0.007) sits *below* the 50-shot empirical noise floor (0.012), so the model has not memorised shot noise.

**Coordinates.**
- Learned latents are affine images of the Bloch ball. The predictive-state coordinates map affinely onto the true Bloch vector with R² = 0.998.
- Linear probes from the 16-d latent to the true state give R² = 0.88–0.99; kNN probes 0.98–0.99.
- TwoNN intrinsic dimension is 2.0–2.3, against 1.5 for the true states, which mostly lie near the sphere because T2 ≪ sequence time. PCA participation ratio is 2.0–5.6.
- Across seeds and architectures, linear CKA is 0.61–0.97 and affine R² 0.61–0.99. Representations agree up to an affine map, but not perfectly, and agree least between JEPA and RSSM on platform B.

**Invariant discovery.** The analysis searches for a quadratic function Q(z) conserved by a subset of actions (a generalised eigenproblem on quadratic features of predicted states). It runs on the learned model, tomography and the truth.
- On the learned model, a fixed 0.05 threshold picked the wrong subset. Model error inflates every ratio, and {RZ, WAIT} slips under the threshold by accident.
- A leave-one-out contrast is robust and identifies **WAIT** as the only non-conserving action, on both platforms, for all three predictors.
  - Contrast (next-best ratio / best ratio): RSSM 3.5 / 3.6; tomography 12.9 / 10.1; truth 14.
- The conserved quadric correlates with true purity |r| = 0.979 (A) and 0.986 (B) for the RSSM, and 0.999 for tomography.
- In the metric defined by the invariant, the conserving actions are orthogonal to within 0.014–0.023. Their Lie closure has dimension 3 = dim so(3).

In words: from outcome counts alone, the model rediscovers that gates are rotations preserving a quadratic form (purity), that idling breaks it, and that the gates generate the full rotation group. That is controllability.

### 4.2 Two qubits (platform C): the spectrum is tracked but not truncated

The true predictive-state matrix of the two-qubit platform has rank 16, and the 50-shot data show the cutoff: σ₁₆/σ₁ = 0.043, then σ₁₇/σ₁ = 0.015 at the shot-noise floor. The learned models reproduce the first 16 normalised singular values to within about 0.005 (e.g. 0.303 vs 0.306, 0.035 vs 0.041). After that they have **no cutoff**: σ₁₇…σ₂₄ ≈ 0.03–0.02, above the noise floor. The models therefore carry spurious extra predictive dimensions, which is consistent with their weaker extrapolation to longer two-qubit sequences.

| predictive-state rank | rssm (3 seeds) | tomography | truth | raw data |
|---|---|---|---|---|
| largest gap (pre-specified) | 1 | 1 | 16 | 1 |
| largest gap excluding the first, trivial component (post hoc) | 7 | 16 | 16 | 16 |

The pre-specified largest-gap rule worked on one qubit but breaks on two qubits, where the first component dominates. The post-hoc rule recovers 16 from tomography, the truth and the raw data, but 7 from the learned models: their largest remaining gap is a real but secondary one at 7→8 that the truth also has.

Other two-qubit measures:
- Probes from the 32-d latent to the 15-d true state reach linear R² 0.72–0.74 and kNN R² 0.94–0.95. The relation is nonlinear, unlike on one qubit.
- Linear CKA across seeds is 0.82–0.95.

Invariant and Lie-closure analyses were run for one qubit only.

### 4.3 Blinded anomaly injection (H₀ vs H₂)

**Design.** This follows the proposal's safeguards:
- **Injected term:** a state-dependent z-precession during idle, φ = ε·τ·⟨Z⟩, the generic form of Weinberg/Polchinski-type nonlinearity.
- **Datasets:** 8 datasets on platform A. The key was drawn from OS entropy and sealed; its SHA-256 was committed (`results/wp4b/key_sha256.txt`) along with the pre-registration (`prereg/WP4b_preregistration.md`) before any analysis. 3 datasets had ε = 0 and 5 had |ε| log-uniform in [10⁻³, 10⁻¹].
- **Analysis:** discovery and replication halves. A likelihood-ratio test of nested tomography models against χ²₁ must pass on both halves, with Bonferroni correction over 8. A model-agnostic paired test checks the learned model's held-out NLL.

**Unblinded results.** The key hash matched the commitment.

| | true ε | estimate [95 % CI] | parametric call | agnostic call |
|---|---|---|---|---|
| D3, D6, D7 | 0 | −0.0035, −0.0007, −0.0031 (all CIs cover 0) | no | no |
| D1 | −0.0031 | −0.0023 [−0.0096, 0.0050] | no | no |
| D2 | −0.0043 | −0.0017 [−0.0095, 0.0060] | no | no |
| D5 | +0.0061 | +0.0057 [−0.0014, 0.0129] | no | no |
| D4 | −0.0097 | −0.0038 [−0.0117, 0.0040] | no | no |
| D8 | +0.0798 | **+0.0723 [0.064, 0.081]** | **yes** (LR 178 / 149) | no |

- 0/3 false positives.
- 1/5 anomalies detected: the strongest. The sensitivity floor at this data size (8000 sequences × 50 shots) is |ε| ≈ 0.02.
- The CIs cover the truth 8/8 times.
- The model-agnostic test detected nothing, so the learned model's likelihood alone is a much weaker anomaly detector than the specified alternative.
- All five non-zero estimates are shrunk toward 0 (chance probability about 1/32). A post-hoc check (§4.4) did not explain this; the bias is unresolved.

### 4.4 Information-driven experiment design

This follows the proposal's experiment selector, but is unblinded and separate from WP4b.

**Method.**
1. Fit H₀ on 1500 pilot sequences.
2. Score 30 000 candidate sequences by their Fisher information about ε at ε = 0.
3. Run the 2000 most informative ("designed") and 2000 random sequences on the true platform, with 50 shots per context and only the final prefix measured.
4. Fit and test at ε ∈ {0, 0.01, 0.03}, then add 6 fresh ε = 0 replicates per design for calibration.

The designed sequences are longer (6.7 vs 4.5 steps) and spend more time idle (7.9 vs 2.8 time units in total). That is where a precession proportional to τ shows up.

**A flaw found in the H₂ test.** The tomography model has an exact 12-dimensional gauge freedom (the single-qubit affine group): H₀'s likelihood is flat along it. The nonlinear term is written in the model's own frame, so an unrestricted H₂ fit can move along those directions and gain likelihood that has nothing to do with ε. A gauge-fixed fit lets the H₀ parameters move only in the 63 directions the data identify.

| null calibration (ε = 0, 6 replicates) | random design | designed |
|---|---|---|
| unrestricted H₂: mean LR (χ²₁ ⇒ 1) | **5.97** | 2.07 |
| unrestricted H₂: fraction with LR > 3.84 (nominal 5 %) | **67 %** | 17 % |
| gauge-fixed H₂: mean LR | 0.73 | 0.26 |
| gauge-fixed H₂: fraction with LR > 3.84 | 0 % | 0 % |

Re-polishing H₀ from H₂'s nuisance parameters did not change the inflated LRs. Non-convergence is ruled out; the extra freedom is the cause.

**Design gain (gauge-fixed fits).**

| true ε | random: estimate ± SE (LR) | designed: estimate ± SE (LR) |
|---|---|---|
| 0 | 0.018 ± 0.011 (2.9) | 0.002 ± 0.003 (0.5) |
| 0.01 | −0.008 ± 0.011 (0.5) | **0.0083 ± 0.0032 (6.7)** |
| 0.03 | 0.019 ± 0.011 (3.0) | **0.0301 ± 0.0033 (85)** |

Selecting experiments by information cut the standard error by **3.4×** at a fixed shot budget, equivalent to about **11× more shots**. Mean Fisher information per sequence was 69 vs 6.4. The designed experiment detects ε = 0.01 and 0.03; the random one detects neither.

**Consequence for WP4b.** The pre-registered WP4b test used the unrestricted H₂, so its LR is anti-conservative. Its decision rule (p < 10⁻³ in both halves, same sign) is strict enough that no false positive occurred. A post-hoc re-analysis with the gauge-fixed fit is reported below and labelled as such.

**Post-hoc WP4b re-analysis with the gauge-fixed H₂** (`scripts/wp4b_posthoc_gauge.py`, `results/wp4b/posthoc_gauge_fixed.json`). This was run after unblinding; it is not pre-registered. Same eight datasets and same decision rule.

| data set | true ε | pre-registered estimate | gauge-fixed estimate [95 % CI] | call | CI covers truth |
|---|---|---|---|---|---|
| D1 | -0.0031 | -0.0023 | -0.0023 [-0.0096, +0.0050] | no | yes |
| D2 | -0.0043 | -0.0017 | -0.0017 [-0.0095, +0.0061] | no | yes |
| D3 | +0.0000 | -0.0035 | -0.0035 [-0.0110, +0.0040] | no | yes |
| D4 | -0.0097 | -0.0038 | -0.0038 [-0.0117, +0.0040] | no | yes |
| D5 | +0.0061 | +0.0057 | +0.0059 [-0.0011, +0.0128] | no | yes |
| D6 | +0.0000 | -0.0007 | -0.0007 [-0.0084, +0.0070] | no | yes |
| D7 | +0.0000 | -0.0031 | -0.0033 [-0.0109, +0.0044] | no | yes |
| D8 | +0.0798 | +0.0723 | +0.0681 [+0.0604, +0.0758] | yes | **no** |

- **Decisions:** the same as the pre-registered analysis. 0 false positives; 1/5 detected (D8).
- **Full-prefix data:** here the gauge freedom hardly matters. Estimates change by less than 0.0002 except for D8, which moves from 0.072 to 0.068. Its narrower CI then **misses the truth**, so coverage drops to 7/8.
- **Shrinkage toward zero:** all five non-zero estimates are still shrunk toward 0, so gauge freedom is not the cause.
- **SPAM explanation ruled out:** fitting H₀ to D8's discovery half gives a state-preparation length of 0.977 (true 0.98) and a Z-readout contrast of 0.474 (true 0.46). That frame mismatch is about 3 %, and in the direction that would *inflate* ε.

The cause of the shrinkage is **unresolved**. A parametric bootstrap of the ε estimator at several true values is the next check before any sensitivity claim.


### 4.5 Transfer to a second platform (A → B)

The latent core trained on A (dynamics F and decoder D) was frozen. Only a new action encoder, initial state and per-context readout offsets were trained on small budgets from B, which shares no gates with A.

| sequences from B | transfer (frozen A core, 6.8 k params) | from scratch (109 k params) | random frozen core | tomography |
|---|---|---|---|---|
| 50 | **0.025 / 0.027** | 0.065 / 0.060 | 0.091 | 0.0017 |
| 200 | **0.009 / 0.017** | 0.035 / 0.031 | 0.076 | 0.0002 |
| 1000 | 0.0075 / 0.0129 | **0.0050 / 0.0066** | 0.072 | 0.0000 |

Cells are excess NLL in distribution for two seeds.
- The geometry learned on A is reusable on B. At 50–200 sequences it beats training from scratch by 2–4×, and a random frozen core of the same shape is useless.
- From scratch overtakes transfer between 200 and 1000 sequences in distribution. On longer sequences, transfer is still better at 1000 (0.028 / 0.043 vs 0.039 / 0.051).
- Tomography with a correct structural prior remains far better at every budget.

## 5. Caveats and limitations

- **Simulation only.** Noise models are Markovian snapshots and omit drift, leakage and crosstalk, beyond the ZZ term in platform C.
- **Platforms are small and known.** Rank, invariants and Lie closure were validated where the right answer is known. That is necessary but not sufficient for claims about unknown physics.
- **Post-hoc analyses**, each labelled where it appears: the WP1 P2 correction (D1), the rank rule that excludes the trivial component (§4.2), and the gauge-fixed WP4b re-analysis (§4.4).
- **WP3:** the exhaustive result is exact, but only for the specified alphabet and the 8 + 30 test programs. A different gate set changes the minimal length.
- **WP4b:** only 8 datasets, so detection power is reported per dataset, not as a curve. Its pre-registered test is anti-conservative because of the gauge freedom (§4.4); the strict decision rule kept it free of false positives. The bias toward zero is unresolved.
- **Not done:** persistent-topology measures; description-length model selection; a symbolic-regression theory engine; the language interface (the proposal freezes the core first); WP5.
- Model sizes (0.1–0.4 M parameters) are at the bottom of the proposal's 0.1–5 M range.

## 6. Literature check

15 of the 16 references were checked against their sources and are correct. Corrections:
- **[8] author:** the first author of the 2025 cryogenic RF bound (Phys. Rev. D 112, 012020) is **O. Melnychuk** et al. The proposal lists S. Posen.
- **[2] scope:** Violaris's paper *proposes* the six-qubit circuit but does not run it. Two IBM-hardware follow-ups are arXiv:2601.19762 and arXiv:2601.16004.
- **Titles:** minor title variants for [11], [14] and [15].

## 7. Recommendations

1. **Hardware.** Run WP1 on a real device with a fresh pre-registration that includes the corrected dephased control and the single-branch control.
2. **Learned representation.** Before scaling the model, make the action encoder parameter-equivariant, so that WAIT(τ₁+τ₂) = WAIT(τ₁)∘WAIT(τ₂). This addresses WP2's extrapolation weakness and should close much of the gap to tomography.
3. **WP3.** Make predictive-state search (§3.4) the default inverse navigator. Next tests: longer protocols (the length-8+ label-keeping class) and alphabets where exact search is infeasible.
4. **New physics.** Keep a specified parametric alternative as the primary detector, but fit it gauge-fixed and calibrate it by parametric bootstrap. Choose experiments by information, which gave about 11× in shots here. The learned model's likelihood alone is too weak a detector.
