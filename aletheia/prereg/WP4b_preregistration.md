# WP4b pre-registration: blinded injection of a state-dependent term

Committed together with the SHA-256 of the sealed key (`results/wp4b/key_sha256.txt`),
**before** any blinded dataset is analysed. The analysis code (`--analyse`)
never opens `results/wp4b/sealed/key.json`.

## Purpose

To measure whether the analysis chain can find a small deviation from linear
quantum dynamics of the kind hypothesis H₂ refers to, without producing false
discoveries, and to turn null results into bounds. This is an end-to-end test
of the method on simulated data. It is not a search for new physics.

## Injected mechanism (the specified alternative theory)

Platform A, single qubit. During every `WAIT(τ)` the Bloch vector undergoes an
extra precession about z by φ = ε · τ · ⟨Z⟩. This is state-dependent and
therefore not representable by any linear (CPTP or Pauli-transfer) map.

## Datasets

8 datasets D1–D8. Each has two independent halves (discovery, replication) of
4000 random sequences (lengths 0–8, random actions and parameters in the
training ranges), every prefix measured in X, Y and Z with 50 shots. The ε
values were drawn from OS entropy: 3 exactly zero, 5 log-uniform in |ε| ∈
[10⁻³, 10⁻¹] with random sign, then shuffled. Nobody, including the analyst,
knows the assignment before unblinding.

## Tests (applied identically to every dataset)

1. **Parametric (H₀ vs H₂):** exact maximum-likelihood fits (Adam warm start,
   then full-batch L-BFGS) of H₀ (gate-set tomography model, linear) and H₂
   (H₀ plus the ε term) on each half. Likelihood-ratio statistic, χ²₁ reference.
   **Call "anomaly"** only if p < 10⁻³ in *both* halves with the same sign of ε̂.
2. **Model-agnostic:** a latent world model (no knowledge of the form of the
   anomaly) and H₀ are both trained on the discovery half. Compute per-sequence
   NLL differences on the replication half and run a one-sided t-test that the
   generic model is better. **Call "anomaly"** if p < 10⁻³.
3. **Estimation:** ε̂ and Wald standard error (gauge-aware pseudo-inverse of the
   observed information) per half. Inverse-variance combination, 95 % interval,
   and upper bound |ε| < |ε̂| + 1.96·SE.

## Scored after unblinding

False positives among the 3 nulls (expected 0 at this α). Number of true
anomalies detected by each test, and the smallest detected |ε|. Coverage of the
95 % intervals. Any miscoverage or false positive is reported as found.
