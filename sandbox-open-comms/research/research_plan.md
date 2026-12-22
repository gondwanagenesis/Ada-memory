# Research Plan: Open Experimental Communications Bench

> **v1.2 changes (after the expert panel, 2026-12-22).** These supersede conflicting text below.
>
> - **Phase A RF design.** Hold the signal near −60 dBm and set C/N0 with calibrated analog noise injection, with the step attenuator on the noise path. Remove TX gain from the search space. Give each radio its own shielded enclosure. Measure the full configuration table once per condition and compare search strategies by replay, then confirm with a few live runs. Reuse an existing modem (liquid-dsp flexframe or GNU Radio packet blocks).
> - **Baselines.** Random search; a theory model with one-point calibration; a fixed table with outer-loop link adaptation; Thompson sampling; Bayesian optimization with and without a theory prior. Cost is counted in airtime, not trials.
> - **RQ2.** Uses an equivalence margin from a measured uncertainty budget, plus a 2×2 radio swap and a test–retest run.
> - **Physical Channels Kit.** Replaces "Phase B". It is two nodes plus a non-metallic motorized stage, and is used for teaching (workshop 2, advanced lab 12, demonstrations) and for automated experiments. RQ3 (formerly RQ4) covers scaling-law estimation and blinded planted-artifact detection, with a pre-registered artifact library (including one held-out type), at least 30 planted and 30 clean trials, and receiver decisions hashed before the truth is revealed. Open-ended exploration of channel combinations continues as exploratory work; the LLM arm is optional and internal.
> - **Framing.** The bench is a shielded, non-radiating fixture with leakage verified below §15.209 limits, not a control-operated amateur station.
> - **Corrections.** r⁻⁶ magnetic coupling holds only well beyond the coil radius. Collimated light does not fall as r⁻². Copper mesh does not block kHz magnetic fields. GNSS PPS aligns events; it does not resolve nanosecond latency. The NanoVNA cannot span 60–91 dB, so each element is measured separately.


*Component C of the Sandbox Open Communications Lab. Draft v0.2, 2026-12-20. Bracketed numbers such as [2.13] refer to entries in `research/literature_and_tooling_review.md`, where every citation was checked against its DOI, arXiv page or official source.*

## 1. Summary

We will build and openly publish a **sub-$1,000, two-node, fully cabled software-defined-radio bench**. On it, a computer program designs, runs, measures and records controlled communications experiments in a closed loop. The loop is the same design-execute-measure-learn cycle used in "self-driving laboratories" in chemistry and materials science [1.1, 1.3, 1.8].

In Year 1 the scientific questions are deliberately modest and testable:

- whether closed-loop search finds good link configurations with fewer measurements than conventional approaches;
- whether results reproduce on a second, independently built bench.

The contribution is **affordable, reproducible, educational experimental infrastructure with open hardware-captured datasets**. We do not claim to discover new modulation theory or to compete with industrial AI-RAN laboratories.

## 2. Background and gap

- **Self-driving labs.** Self-driving laboratories pair an optimizer with instruments and a results database [1.1–1.7]. Low-cost teaching versions now exist outside radio, such as Baird and Sparks's <$100–300 light-mixing demo [1.8–1.10]. LLM "AI scientist" systems have been demonstrated [1.11–1.13], but independent evaluations report frequent failed experiments and overstated results [1.14, 1.15]. That is why our design puts a conventional optimizer first and treats any LLM layer as an optional, audited experiment.
- **Learned and adaptive communications.** This field has a deep literature:
  - end-to-end learned physical layers, including over SDR hardware [2.1–2.4];
  - adaptive coding and modulation theory [2.16];
  - bandit and Bayesian approaches to link adaptation [2.12–2.15];
  - cognitive radio, which we acknowledge as prior art [2.17].

  ARDC has already funded a learned physical layer in production amateur use: FreeDV's RADE neural codec. Our bench is complementary measurement infrastructure, not a competing waveform.
- **Agentic RF labs.** NVIDIA's *Agentic RF Lab* shows an agent driving a live 5G testbed through tool interfaces [2.6–2.7]. Its hardware class (GPU computer plus USRP plus OpenAirInterface) costs roughly $8–10k or more and is 5G-specific.
- **Datasets.** Public RF datasets used for teaching ML, such as RadioML, carry known errata and a non-commercial licence [2.11].

**The gap.** We found no maintained, openly documented, amateur-accessible bench that combines all of these:

- (a) closed-loop experimentation;
- (b) pre-registered conventional baselines;
- (c) an openly licensed (CC BY 4.0) hardware-captured dataset;
- (d) a protocol for testing reproducibility across independently built benches;
- (e) teaching materials.

That combination is what we will build.

**Phase B (months 6–12): multi-channel extension.** The same orchestration software gains "channel drivers" for near-field magnetic induction, free-space optical and acoustic/ultrasonic carriers. Two separately powered, GNSS-time-stamped nodes are used, and a motorized stage lets the system control distance and orientation. Phase B adds RQ4 (rediscovery of known channel scaling laws, and blinded detection of planted artifacts) and RQ5 (exploratory cross-channel efficiency search), with a pre-registered anomaly protocol. Full design, equipment and the candid physics boundaries (no faster-than-light or entanglement-based signaling claims) are in `research/multi_channel_extension.md`.

## 3. Objectives and research questions

**O1 (Platform).** Release Bench v1.0: bill of materials, assembly guide, calibration procedure, experiment-manager software (MIT), test suite.

**RQ1 (Sample efficiency of closed-loop search).**

- *Setup.* Fix a conducted channel at controlled signal-to-noise ratios (set by a programmable step attenuator, with digital noise added). The search space is a discrete configuration space: modulation × forward-error-correction rate × symbol rate × frame length × transmit gain.
- *Question.* How many measured trials does each strategy need to reach ≥ 95% of the best achievable goodput, subject to packet-error rate ≤ 1%? The best achievable value (the "oracle") comes from an exhaustive grid sweep.
- *Strategies compared.* Bayesian optimization; a structured or contextual bandit (Thompson sampling) [2.13, 2.14]; random search; a fixed SNR-threshold adaptive-modulation table [2.16].
- *Hypothesis H1.* Bayesian optimization and the bandit reach the 95%-of-oracle criterion in ≤ 25% of the trials needed by random search, at every tested SNR level. The fixed table attains < 95% of oracle goodput in at least some conditions. That is plausible because a table cannot account for frame-length and hardware non-idealities.
- *Null result handling.* If H1 fails, we publish that result with full data.

**RQ2 (Reproducibility across independently built benches).** A second bench is built from our documentation by someone outside the core team. After the published calibration step, do the two benches agree?

- *Hypothesis H2.* Packet-error-rate-versus-SNR curves agree within ≤ 1 dB SNR offset, and configuration rankings agree with Kendall τ ≥ 0.8.
- Disagreement is a finding about documentation and hardware variance, and it will be reported as such.

**RQ3 (Exploratory, optional, only if time permits).** At an equal trial budget, does an LLM-based proposer that writes configurations, under the same constraints and with every proposal checked by software and logged, reduce regret relative to Bayesian optimization? How often does it propose invalid or out-of-bounds configurations? Results will be reported whether positive or negative. No funds are reserved for proprietary model access.

## 4. Experimental design

### 4.1 Signal chain (per bench)

```
[Host PC: experiment manager, GNU Radio 3.10 / pyadi-iio, logging]
     │ USB                                              │ USB
[SDR node A, TX] → [30 dB fixed] → [0–31.5 dB step attenuator] → [30 dB fixed] → [SDR node B, RX]
                                          │ control (Raspberry Pi Pico)
                         (optional coupler or splitter → RTL-SDR independent monitor)
```

- **Total path loss:** 60–91.5 dB. Unused ports are terminated in 50 Ω. Feedback (acknowledgements and statistics) returns out of band via the host, so there is no second RF path in Year 1.
- **Frequencies:** conducted operation at an amateur-band centre frequency (e.g., 432 MHz or 1.27 GHz) within the SDR's specified range. Nothing is radiated; see §7.
- **Logged per trial:** full configuration, attenuator state, SDR firmware and driver versions, gain settings, temperature (from the SDR's sensor where available), timestamp, random seeds, raw counts, packets sent, received and in error, and measured signal-to-noise or error-vector magnitude.

### 4.2 Experiments

| ID | Purpose | Design | Output |
|---|---|---|---|
| **E0 Characterization** | Establish trustworthy measurement limits | Calibrate path loss with a VNA; measure the leakage floor (terminate the chain and read RX power); check RX linearity and compression; measure carrier-frequency offset between the two independent SDR oscillators; measure radiated leakage at 1 m with a spectrum analyzer or RTL-SDR | Calibration file; bench limits, stated in the dataset |
| **E1 Validation curves** | Show the bench reproduces textbook behaviour; used as a teaching lab | BER and PER versus Eb/N0 for BPSK, QPSK, 8PSK and 16QAM, with and without FEC; 10⁵–10⁶ bits per point; compare with theoretical curves | Dataset 1; workshop 11 lab |
| **E2 Closed-loop search (RQ1)** | Test H1 | About 960 discrete configurations (4 modulations × 4 FEC options × 4 symbol rates × 3 frame lengths × 5 TX-gain steps). 6–8 SNR conditions plus a carrier-offset condition. Oracle = full grid at each condition. Each optimizer arm is run with ≥ 20 random seeds per condition; ≥ 1,000 packets per trial evaluation | Dataset 2; regret and trials-to-criterion curves with bootstrap 95% CIs |
| **E3 Replication (RQ2)** | Test H2 | Bench B built by the replicator from the published guide only (questions logged). The replicator runs E0, E1 and a reduced E2 | Dataset 3; replication report including documentation defects |
| **E4 LLM proposer (RQ3, optional)** | Exploratory | Same trial budget and constraint checker as E2; all prompts and outputs logged | Short negative-or-positive results note |

### 4.3 Analysis and pre-registration

Before E2 begins, a pre-registration file (hypotheses, metrics, sample sizes, stopping rules, exclusions) will be committed to the repository and timestamped by a Zenodo deposit.

| Element | Plan |
|---|---|
| Primary metrics | Trials to reach the 95%-of-oracle goodput criterion; simple regret at fixed budgets (25, 50, 100 trials) |
| Secondary metrics | Cumulative regret; constraint violations |
| Confidence intervals | Bootstrap over seeds and conditions |
| Reproducibility tests | SNR offset estimated by least-squares alignment of the PER curves; Kendall τ on configuration rankings |
| Minimum detectable difference | Computed from E0 and E1 repeatability. NVIDIA's tutorial warns that evaluation noise can swamp small effects |

### 4.4 Educational integration

E1 and a reduced E2 become workshops 11 and 12. Learners reproduce a published curve, then run the optimizer against the table baseline and add their runs to the shared dataset with metadata. This makes the bench both research and education infrastructure, which ARDC weighs under "reach and impact" and "creates a model that can be replicated".

## 5. Bill of materials

Prices were checked on 2026-12-20 unless marked; re-quote before purchase.

| Line (per bench) | Qty | Unit | Total | Source |
|---|---:|---:|---:|---|
| ADALM-PLUTO SDR (full duplex, 325 MHz–3.8 GHz) | 2 | $253.32 | $506.64 | Digi-Key |
| Mini-Circuits BW-S30W2+ 30 dB SMA attenuator | 2 | $45.88 | $91.76 | Mini-Circuits (BW-S20W2+ or S40 substitute if out of stock) |
| Mini-Circuits ZX76-31R5A-PPS+ 0–31.5 dB step attenuator | 1 | $142.06 | $142.06 | Mini-Circuits |
| RTL-SDR Blog V4L (independent monitor, receive only) | 1 | $37.95 | $37.95 | rtl-sdr.com |
| SMA cables, adapters, 50 Ω terminations, Raspberry Pi Pico, powered USB hub | — | — | ≈ $100 | Estimate |
| **Per-bench core** | | | **≈ $878** | **Under $1,000, excluding host computer: target met on paper; to be validated by E3** |

**Shared or Sandbox-side items:**

| Item | Est. cost | Note |
|---|---:|---|
| tinySA Ultra spectrum analyzer | ≈ $200 | Leakage checks (re-quote) |
| NanoVNA-H4 ×2 | ≈ $160 | Path-loss calibration, plus workshop 4 antennas |
| DIY shielded enclosures ×2 (aluminium box, SMA bulkheads, gasket) | ≈ $240 | Commercial boxes are $1,400 or more |
| Spare pads and adapters | ≈ $100 | — |
| Dedicated bench host (mini-PC) | ≈ $450 | **Delete if inventory supplies a suitable machine** |

**Alternatives and portability.** SoapySDR lets the experiment manager also run on HackRF (half-duplex, −5 dBm maximum input), bladeRF or USRP. LimeSDR Mini 2.0 is technically suitable but was sold out when checked, so it is not a dependency.

## 6. Reproducibility and open publication

| Output | Licence | Home |
|---|---|---|
| Experiment-manager code, analysis notebooks, CI tests | MIT | Sandbox Forgejo (`sbx/open-comms-bench`, proposed), mirrored to a public mirror for discoverability |
| Bench hardware documentation (enclosure drawings, wiring) | CERN-OHL-S v2 | Same repository |
| Datasets 1–3 (raw counts, calibration, metadata, schema) | CC BY 4.0 | Zenodo (DOI per release) |
| Technical report, curriculum labs | CC BY-SA 4.0 | Repository plus Zenodo |

Each release pins software versions and ships a scripted setup. A one-command "self-test" runs E1 at three SNR points and compares the results with reference curves.

**AI disclosure.** The repository will state which code, if any, was produced with AI assistance, and that all such code was reviewed by a named human maintainer. This responds to norms in the GNU Radio and amateur open-source community (for example gr-satellites' LLM policy) and to the Reticulum author's stated position.

**Reticulum separation.** The Reticulum License's added terms forbid use "in the creation of an artificial intelligence, machine learning or language model training dataset". **Reticulum and MeshChat are therefore never used anywhere in the bench, its datasets or its optimizer.** They remain solely in the networking-education track (Component B).

## 7. Operating boundaries and safety

1. **Conducted only in Year 1.** No antennas are attached to bench SDRs. SDR antenna ports are capped, and SMA antennas are not stored with the bench.
2. **Permanent minimum attenuation.** ≥ 60 dB of fixed attenuation is permanently fitted on each transmit path before any variable element. The software caps transmit gain (configurable ceiling, default −10 dB).
3. **Leakage verification.** E0 measures radiated leakage at 1 m before any campaign. If any signal is detectable above the analyzer's noise floor, the campaign stops until the enclosure is fixed.
4. **Human supervision.** A named, licensed supervisor starts and stops every transmit campaign with a physical switch that powers the TX node's USB hub off and on. Because experiments run on amateur frequencies, the supervisor acts as a volunteer control operator. That is the conservative interpretation, pending advice on Part 15 and conducted operation.
5. **Separation from the station.** The bench host has no credentials, network route or software path to the community station's radios or its remote-control server.
6. **Software constraints.** The optimizer and any LLM layer can only select from a whitelisted configuration space. Code execution happens in a sandbox; every proposal is validated and logged before execution.
7. **Excluded.** Over-the-air transmission; interception of third-party communications; jamming or interference studies; evasion or obscuring techniques; and encryption on amateur frequencies.

Any future over-the-air work would be a separate, reviewed protocol under the club station licence: publicly documented emissions per §97.309, station identification per §97.119, and a human control operator.

## 8. Limitations (stated in the proposal)

- A conducted channel with additive noise is not real propagation. Results say nothing directly about HF skywave or multipath.
- Pluto non-idealities (USB throughput of about 5 MS/s, oscillator drift) bound the configurations and symbol rates that can be tested. We restrict ourselves to narrowband configurations relevant to amateur emission limits.
- Closed-loop search optimizes **within a human-defined configuration space**. It does not invent modulation schemes.
- Two benches are a small replication sample. RQ2 is a feasibility test of reproducibility, not a population estimate.

## 9. Year 1 milestones (research track)

| Month | Milestone |
|---|---|
| M2 | Bench A assembled; E0 complete; calibration published |
| M4 | E1 dataset published (DOI); workshop 11 materials drafted |
| M6 | Optimizer arms implemented; pre-registration deposited |
| M7–M8 | E2 complete; Dataset 2 published; interim results note |
| M8 | Bench B kit handed to replicator |
| M9–M10 | E3 replication; Bench v1.0 release |
| M10 | Advanced workshops 11–12 |
| M11–M12 | Technical report; talk at a regional amateur radio or open-source event |

## 10. Future directions (not funded by this request)

- Over-the-air experiments on 33 cm and 23 cm under amateur rules, as a separate reviewed protocol.
- Learned physical-layer experiments on the bench, evaluated as measurement studies.
- Collaboration with HamSCI-style citizen science.
- Optical and acoustic channels as low-cost teaching analogues.
- A multi-site replication network across Atlanta makerspaces (a natural Year 2 proposal).
