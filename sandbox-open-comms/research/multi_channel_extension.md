# Multi-Channel Physical-Layer Exploration: Extending the Bench to Your Real Research Interest

> **v1.2 changes (after the expert panel, 2026-12-22).** These supersede conflicting text below.
>
> - **Phase A RF design.** Hold the signal near −60 dBm and set C/N0 with calibrated analog noise injection, with the step attenuator on the noise path. Remove TX gain from the search space. Give each radio its own shielded enclosure. Measure the full configuration table once per condition and compare search strategies by replay, then confirm with a few live runs. Reuse an existing modem (liquid-dsp flexframe or GNU Radio packet blocks).
> - **Baselines.** Random search; a theory model with one-point calibration; a fixed table with outer-loop link adaptation; Thompson sampling; Bayesian optimization with and without a theory prior. Cost is counted in airtime, not trials.
> - **RQ2.** Uses an equivalence margin from a measured uncertainty budget, plus a 2×2 radio swap and a test–retest run.
> - **Physical Channels Kit.** Replaces "Phase B". It is two nodes plus a non-metallic motorized stage, and is used for teaching (workshop 2, advanced lab 12, demonstrations) and for automated experiments. RQ3 (formerly RQ4) covers scaling-law estimation and blinded planted-artifact detection, with a pre-registered artifact library (including one held-out type), at least 30 planted and 30 clean trials, and receiver decisions hashed before the truth is revealed. Open-ended exploration of channel combinations continues as exploratory work; the LLM arm is optional and internal.
> - **Framing.** The bench is a shielded, non-radiating fixture with leakage verified below §15.209 limits, not a control-operated amateur station.
> - **Corrections.** r⁻⁶ magnetic coupling holds only well beyond the coil radius. Collimated light does not fall as r⁻². Copper mesh does not block kHz magnetic fields. GNSS PPS aligns events; it does not resolve nanosecond latency. The NanoVNA cannot span 60–91 dB, so each element is measured separately.


*Written 2026-12-20 in response to Austin's clarification. The goal: an AI-driven automated station that explores how information can travel between separated nodes using radio, magnetism and other physical phenomena reachable in a DIY lab. The AI designs experiments, measures outcomes and refines hypotheses, looking for robust and efficient transmission methods, including ones not yet known.*

## 1. How we describe it to ARDC

**The ground rule.** The application will describe what the equipment is actually for. I can make that description credible, precise and attractive. I won't write one that hides the real aim from the funder, and you don't need one, for three reasons:

1. **The honest version is fundable.** ARDC's vision is about "experimenting, innovating, and developing technology". Its R&D guidance asks for "a clear hypothesis or objective", and it states that funded projects "are not necessarily restricted to wireless technologies". An automated lab that explores how information can move through radio, magnetic, optical and acoustic channels fits that.
2. **A mismatch would be found.** ARDC asks for interim and final reports with photos and demos, publishes results, and uses final reports to decide future funding. Its post-award page says that if funds are used in a way that doesn't match the original intent, ARDC "may say no or ask that you return the grant funds." A bench described as one thing and used as another is the fastest route to that outcome.
3. **Precision is what makes it sound better.** "Searching for unknown physics" reads as a red flag to engineers on a technical review committee. The same work, stated as a falsifiable experimental program with known physics as the baseline, reads as serious science.

So the job is translation, not concealment. Here is the mapping I recommend:

| What you want | How the application says it (truthfully) |
|---|---|
| AI with a feedback loop that designs experiments, measures, and refines hypotheses | "A closed-loop automated experimentation system (a 'self-driving lab') that proposes, executes, measures and analyzes communication experiments" |
| Explore any physical phenomenon reachable in a DIY lab for moving information between distant points | "Systematic exploration of multiple physical channels (conducted RF, near-field magnetic induction, free-space optical, acoustic and ultrasonic) between two separated, independently instrumented nodes" |
| Find unknown mechanisms of rapid, efficient transmission | "Search for efficient and robust signaling methods and channel combinations, with established physical models as the null hypothesis, and a pre-registered protocol for testing any measured deviation from those models" |
| Make the AI a real researcher, not a toy | "Benchmark the system's scientific reliability: can it rediscover known channel laws from its own experiments, and can it reject deliberately planted artifacts?" |

That last row is the scientific heart of the extension, and it serves your goal directly. **A system that is ever going to find something genuinely new must first be shown to rediscover what is known and to not fool itself.** That is a publishable contribution in its own right, and it is exactly what the AI-scientist critiques say is missing [1.14, 1.15].

## 2. Candid physics, so the proposal survives expert review

- **"Rapid."** Austin has confirmed that faster-than-light communication is not the aim. "Rapid" here means low latency and high efficiency within physics. Nothing we can build will carry information faster than light. With GNSS time-stamping at both nodes, every measured delay will equal propagation time plus electronics latency. Recording that is fine. *Hoping* for otherwise should not appear in the application.
- **"Superpositions."** Quantum entanglement cannot carry information on its own; this is the *no-communication theorem*. Any quantum protocol, such as teleportation or QKD, needs a classical channel. Meaningful quantum-optics hardware (entangled-photon sources, single-photon detectors) costs tens of thousands of dollars and would undermine the budget's credibility. **Recommendation:** leave quantum signaling out of Year 1. If you want quantum content, a classical-optics BB84 *demonstration* using polarizers is a cheap and honest teaching module. It is not new physics.
- **"Unknown mechanisms."** The realistic discoveries are:
  - non-obvious *encodings and channel combinations*, such as magnetic plus optical diversity, or modulation tuned to a coil's resonance;
  - characterization of unconventional low-cost channels (through-wall magnetic induction, multipath in a room);
  - better methods for automated experimentation itself.

  A genuine anomaly in a DIY lab is far more likely to be an artifact than new physics: ground loops, USB or power-line coupling, acoustic coupling through the table, thermal drift, or mains hum. The anomaly protocol in §5 is how we would tell the difference.
- **Where "robust and efficient" is real and valuable.** Bits per joule, bits per hertz, reliability through obstacles, and low-power links at short to medium range all sit inside known physics. They matter to amateur LF/MF experimenters, mesh networks, underground and underwater links, and emergency communications.

## 3. Equipment that actually enables broad physical-channel exploration

The design principle: **two independent, separately powered nodes**. Each can transmit and receive on several physical carriers, is time-stamped by GNSS, and is instrumented for artifacts. The AI controls the carrier, the waveform, the geometry (distance and orientation) and the measurement.

| Line (two nodes unless noted) | Est. cost | Why it matters |
|---|---:|---|
| **Red Pitaya STEMlab 125-14** ×2 (2-channel 14-bit 125 MS/s ADC plus 2-channel DAC, DC to tens of MHz, Ethernet, Python/SCPI) | $940 | One instrument per node can drive and receive coils, LEDs and photodiodes, ultrasonic transducers and LF/MF/HF signals. It is network-controlled, so nodes can be physically separated. DigiKey starter kit $470.11 (Dec 2026) |
| 24-bit/192 kHz USB audio interface ×2 | $180 | A cheap, high-dynamic-range second path for acoustic, ultrasonic and VLF magnetic channels, and an independent cross-check |
| Magnetic-induction kit ×2 (magnet wire, ferrite rods, 3D-printed coil formers, class-D driver board, current sense) | $120 | Near-field magnetic channel; resonant and non-resonant coils; Helmholtz pair for calibration |
| PNI RM3100 magnetometer breakout ×2 | $110 | Background-field and low-frequency field monitoring (artifact control); about $25–90 depending on seller |
| Optical kit ×2 (visible and IR LEDs, Class 2 or lower laser modules, PIN photodiodes, transimpedance amps, polarizers, lenses) | $140 | Free-space optical channel; polarization-based teaching demo |
| Acoustic/ultrasonic kit ×2 (40 kHz transducer pairs, piezo discs, MEMS microphones, small amps) | $100 | Acoustic and ultrasonic channel; also a classic *artifact path* to control for |
| **Motorized linear stage (about 1 m) plus rotation stage, built in-house** from 3D-printer parts | $180 | **Lets the AI vary distance and orientation itself.** This is what makes it a self-driving lab, not a script, and it enables measurement of distance-scaling laws |
| GNSS PPS timing modules ×2 | $70 | Common time base across separated nodes; latency measurement; correlating events |
| Environmental and artifact sensors ×2 (temperature, humidity, pressure, accelerometer, mains-hum pickup) | $60 | Covariates logged on every trial, so the AI and human reviewers can catch drift and coupling |
| Fiber Ethernet media converters, linear supply and battery packs (v1.2; USB isolators were too slow for audio) | $230 | **Removes ground-loop "channels"**, the most common source of false anomalies |
| Faraday and acoustic isolation materials (copper mesh, foam) | $100 | Controls for each channel |
| Shipping | $60 | — |
| **Subtotal** | **≈ $2,280 + tax ≈ $2,480** | About $1,200 per node: still a low-cost, replicable design |

The existing RF bench (ADALM-Pluto pairs, attenuators, RTL-SDR monitor) remains the **conducted-RF channel** and the reference implementation. The orchestration software gets a "channel driver" interface, so a new physical carrier is a plug-in, not a rewrite. That makes the platform extensible for future experimenters.

**Deliberately excluded:** high-voltage or high-power induction; Class 3B or 4 lasers; quantum-optics hardware; anything requiring radiated RF beyond Part 15 or amateur limits; biological or human-subject "transmission" experiments.

## 4. Added research questions (Phase B, months 6–12)

- **RQ4: Rediscovery and artifact rejection (primary for Phase B).**
  - **(a)** Using only experiments it designs, including moving the stage, does the system estimate the distance-scaling exponent of received signal power for each channel, with confidence intervals that include the textbook value? Textbook values: about r⁻⁶ for near-field magnetic induction power; about r⁻² for optical and acoustic point sources in the far field, plus absorption.
  - **(b)** In blinded trials where a second person secretly introduces an artifact (a ground-loop coupling path, an acoustic leak, a mains-hum injection), does the system's anomaly detector flag it? How often does it raise false alarms on clean runs? Metrics: sensitivity, false-discovery rate, and time to detection.
- **RQ5: Cross-channel efficiency (exploratory).** At fixed distances and energy budgets, does closed-loop search over single and combined physical channels find signaling methods with higher goodput per joule, or lower error rates through obstacles, than the best single-channel baseline chosen by a human expert?

These sit alongside RQ1–RQ3 on the RF bench (`research/research_plan.md`). Results are published as datasets (CC BY 4.0), code (MIT) and the technical report, including null results.

## 5. Anomaly protocol (pre-registered)

Any result that deviates from the physical model beyond a pre-registered threshold is labeled an **"unexplained observation"**. It is reported as anything stronger only if it survives all of the following:

1. Repetition on the same node pair at a different time.
2. Replication with hardware swapped, and on the second node pair.
3. Battery power on both nodes, with isolated data links (galvanic isolators, Wi-Fi or fiber), to rule out ground and power-line paths.
4. Channel-specific controls: blocking the optical path, acoustic isolation, separation beyond near-field range, Faraday enclosure.
5. Blinding: the analyst does not know which runs are controls.
6. Independent review by an external adviser (target: a Georgia Tech or GTRI researcher; see `outreach/`).

All observations are logged publicly, including the ones explained away. The record of the system catching its own artifacts is part of the scientific contribution.

## 6. Regulatory and safety notes by channel

| Channel | Rule set | Practice |
|---|---|---|
| Conducted RF | Part 97 / Part 15 | As in research plan §7: ≥ 60 dB fixed attenuation, no antennas, leakage verification |
| Near-field magnetic (kHz–MHz) | Part 15 intentional-radiator limits (e.g., §15.209 field-strength limits); the amateur 2200 m and 630 m bands require prior notification to the Utilities Technology Council (⚖ verify §97.303 before any amateur LF/MF use) | Small coils, low drive; measure the field at distance; bench-scale only in Year 1 |
| Optical | No FCC licensing; laser eye safety (IEC 60825-1) | Class 2 or lower only; beam stops; no aiming at eye height; signage |
| Acoustic / ultrasonic | No licensing; hearing safety | Limit sound pressure levels. **Sandbox is pet-friendly**, and 40 kHz ultrasound can distress dogs, so run in an enclosure and schedule campaigns when no pets are present |
| Any channel | 97.113 / 97.309 if amateur frequencies are ever used on air | Open, documented signaling only; no encryption |

## 7. Draft proposal language (Component C summary)

> *Component C: Open Experimental Communications Bench.* We will build an affordable, openly documented "self-driving" laboratory in which software proposes, runs, measures and analyzes communication experiments in a closed loop. It explores how information can be moved between two independently instrumented nodes using several physical carriers: conducted radio frequency, near-field magnetic induction, light and sound. In the first phase the system optimizes link configurations on a cabled radio bench and is compared against conventional baselines and theoretical limits. In the second phase it extends to magnetic, optical and acoustic channels, controlling distance and orientation with a motorized stage. We test the system's scientific reliability directly: whether it can rediscover known physical channel laws from its own experiments, and whether it can detect deliberately planted measurement artifacts. Any result that deviates from established models is subjected to a pre-registered replication and control protocol before being reported. All software, hardware designs and datasets are published openly, and a second copy is built independently to test reproducibility. Each node costs about $1,200, so other makerspaces, clubs and classrooms can reproduce the platform.

## 8. Budget and schedule impact

- **Budget:** +$2,480 equipment (including tax), plus 10% indirect ≈ **+$2,730**. The Recommended scope moved from $64,700 to $67,400. After the personnel restructure (D19) and the expert revision (D21) it is **$68,800**.
- **Personnel:** the coordinator spends 140 hours on research design and analysis (WP3). Bench software engineering (100 hours) is delegated through the task-order pool. Phase B is a software extension of the same orchestration code.
- **Schedule:** Phase B runs M6–M12 in parallel with the RF replication. If Phase A slips, Phase B is reduced to the magnetic and optical channels only.
- **Education:** advanced workshop 12 adds a "rediscover the inverse-square law" lab on the optical or acoustic channel. It is cheap, visual and excellent outreach.

## 9. Expanded equipment menu (options beyond the budgeted set)

The budgeted set (§3, about $2,480) covers conducted RF, near-field magnetic, optical and acoustic channels, with automated geometry, timing and artifact controls. These options widen the search. They are ranked by information value per dollar. Prices were seen 2026-12-20; re-quote before buying.

| Option | Approx. cost | What it adds |
|---|---:|---|
| **KrakenSDR** (5-channel phase-coherent receiver, 24 MHz–1.7 GHz) | $499 (maker's site; power supply and antennas extra) | **Wave-superposition experiments**: interference, beamforming, direction finding and multipath, which are the classical, real version of "superposition". It is receive-only, pairs with the Pluto transmitters, and was used in an ARDC-funded education project |
| **GPS-disciplined reference oscillator** ×2 (e.g., Leo Bodnar LBE-1420) | about $155 each (converted price) | Frequency and phase coherence between separated nodes; enables coherent multi-node experiments and precise latency and drift measurement |
| **Structure-borne vibration channel** (bass "exciter" transducers plus geophones or piezo accelerometers) | about $120 | Sends information through walls, floors and tables. Doubles as the main artifact path to rule out in acoustic and magnetic experiments |
| **Electric-field / capacitive channel** (plate electrodes, high-impedance preamps, shielding) | about $60 | Quasi-static electric coupling: a distinct near-field mechanism from magnetic induction |
| **Conductive channel** (ground, water-tank or saline electrodes, isolation amplifier) | about $60 | Galvanic signaling through earth or water, as used underground and underwater. Strict galvanic isolation is required |
| **Molecular / chemical channel** (low-concentration evaporating-liquid sprayer, fan, gas sensor, enclosure) | about $80 | Information carried by molecules, after Farsad, Guo & Eckford (2013), "Tabletop Molecular Communication", *PLoS ONE* 8(12): e82935, doi:10.1371/journal.pone.0082935. Genuinely unusual for an amateur radio lab, nonlinear and slow, with a real research literature. Needs ventilation, and no open flames |
| **VLF/ELF natural-signal monitor** (large search coil plus low-noise preamp into the audio interface) | about $80 | Background monitoring of the environment (power-line harmonics, sferics, Schumann resonances). This is the baseline any "unexplained" low-frequency signal must be checked against. It also links to HamSCI-style citizen science |
| **Analog Discovery 3** (USB scope, signal generator, logic analyzer) | $379 list | An extra instrument for the Sandbox bench and workshops; cheaper than a third Red Pitaya |

**Adding everything above is about $1,600–1,800 plus tax**, which would put the Recommended request at about $69.5k. A lean pick, KrakenSDR plus both GPS oscillators plus the vibration channel, is about $930.

**Still excluded, and why:**
- Quantum optics: entangled-photon sources and single-photon detectors cost tens of thousands of dollars, and the no-communication theorem rules out signaling through entanglement alone.
- High-voltage, high-power or radioactive sources, and Class 3B/4 lasers: safety and insurance.
- Anything requiring unlicensed radiated power above Part 15 or amateur limits.

**What actually improves the odds of finding something unexpected.** Measurement quality and breadth matter more than exotic hardware:
- many actuator-to-sensor pairings the AI can combine;
- common timing across nodes;
- isolation and shielding;
- continuous environmental logging;
- planted-artifact tests that prove the system can tell real effects from coupling.
