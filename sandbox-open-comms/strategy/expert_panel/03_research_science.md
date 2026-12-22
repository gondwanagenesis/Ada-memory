# Expert panel 03: Research-science review of Component C

*Reviewer role: SDR/communications and self-driving-lab scientist, with an experimental physicist's eye for artifacts. Independent review; no strategy files read. "Verify" marks figures from memory.*

## 1. Verdict and scores

**Verdict:** fundable as education with research deliverables, provided Phase A's RF design is fixed and Phase B is cut to a one-channel pilot. As written, a technical reviewer will find three problems: the SNR/leakage design misses the region that matters, RQ1's answer is predictable, and the scope is about twice the 240 paid hours.

| Criterion | Score (1–5) |
|---|---|
| Significance | 3 |
| Feasibility in 12 months | 2 |
| Rigor | 3 (framework 4, specifics 2) |
| Novelty | 2 |
| Clarity | 3 |
| Overclaiming risk (5 = low) | 3 |

## 2. Top 5 strengths

1. Known physics is the null hypothesis, with a pre-registered anomaly protocol and blinded planted artifacts.
2. The optimizer comes first, the LLM is optional and null results are published.
3. The second bench is built from the documentation alone, and documentation defects count as an outcome.
4. The Phase A core is sound: independent oscillators, a programmable attenuator, an independent receiver, conducted-only operation and verified prices.
5. Research feeds teaching.

## 3. Top 8 weaknesses, ranked

1. **Blocker (cheap to fix): SNR range and leakage floor.**
   - *The received signal is too strong.* Pluto output is about +5 to +7 dBm (verify), so the −10 dB ceiling gives about −4 dBm. After 60–91.5 dB of loss, the receiver sees −64 to −96 dBm. The noise floor is about −125 dBm in 25 kHz, or −119 dBm in 100 kHz (noise figure about 5 dB). In-band SNR is therefore about 20–60 dB, above the 0–25 dB region where configurations differ.
   - *The workarounds fail.* Using TX gain to close the gap confounds SNR with a search variable. Digital noise in a cyclic TX buffer repeats, so 1,000 packets give only a few independent trials.
   - *Leakage.* Unshielded Plutos may couple at only 70–100 dB (measure this), which rivals the cabled path. One enclosure per bench cannot isolate two nodes.
2. **Major: RQ1 is nearly predetermined.**
   - On a static AWGN channel, goodput ≈ Rs·log₂M·r·(1−PER)·η, so a textbook model plus one calibration point should find the optimum in fewer than 10 trials.
   - TX gain is trivially best at maximum.
   - In-band SNR shifts 9 dB across the symbol-rate span, so conditions must be stated in C/N0.
   - A table with no outer loop is a straw man. The standard baselines are outer-loop link adaptation (OLLA) and SampleRate/Minstrel.
3. **Major: hours.** Phase A realistically needs 220–300 h (the synchronizing modem is the long pole) and Phase B another 200–300 h, against 240 budgeted.
4. **Major: hardware time.**
   - The slowest configuration takes about 22 minutes per 1,000 packets; the oracle (960 configurations × 8 conditions) takes more than 100 h.
   - Live arms at 20 seeds take more than 500 h, with drift confounding run order, and trial counts ignore a roughly 200× airtime spread.
5. **Major: RQ2's tolerances are ungrounded.**
   - Measured against set attenuation, a 1 dB tolerance is below the calibration uncertainty: unit spread, pad tolerance, tinySA accuracy, and a NanoVNA that cannot span 60–91 dB.
   - Measured against receiver-estimated SNR, agreement is nearly automatic.
   - Kendall τ over 960 configurations reflects design structure, so it will very likely exceed 0.8 anyway.
   - With n = 2, the unit, the builder and the documentation are confounded.
6. **Major: Phase B's rediscovery criteria.**
   - "The CI includes the textbook value" rewards imprecision.
   - Distance is confounded with stage artifacts: stepper PWM at 20–40 kHz, metal rails, and changing cable loops.
   - Several of the stated laws fail at bench geometry (§6).
7. **Major: the planted-artifact benchmark.**
   - The detector, base rate and sample size are all undefined; with 20+20 runs, sensitivity is ±0.18.
   - The detector's designer knows the artifact library, which makes the test circular.
   - The likeliest false "channel" is ignored: software leakage of the transmitted truth through the shared host.
8. **Minor to major: equipment mismatches** (§6).

## 4. Specific changes

**Rewritten research questions**

- **RQ1:** "With C/N0 set by calibrated analog noise injection, plus one trace-driven time-varying condition, how much *airtime* does each strategy need before its *recommended* configuration, scored on the measured table, reaches ≥95% of the best goodput with PER ≤1% (one-sided 95% bound)?" Arms: random; theory model with one-point calibration; table plus OLLA; Thompson sampling; Bayesian optimization (BO); BO with a theory prior.
- **RQ1b:** "Does warm-starting bench B with bench A's data cut airtime to criterion?"
- **RQ2:** "Is the between-bench difference in the C/N0 needed for PER = 1% (8 reference configurations) within an equivalence margin derived from the uncertainty budget and test–retest variation? Does bench A's optimum reach ≥95% of bench B's?"
- **RQ4a:** "Does closed-loop choice of distance and orientation estimate the coupling exponent (with a fitted r₀) to a pre-set precision in fewer measurements than a uniform sweep, within ±0.3 of the dipole value by TOST?"
- **RQ4b:** Pre-register the artifact library with effect sizes, including one held-out type. Commit the schedule by hash. Run at least 30 planted and 30 clean trials, and report sensitivity against effect size and the false-discovery rate.

**Design changes**

- **SNR.** Hold the signal at about −60 dBm and inject analog noise (a noise diode, gain block and combiner, with the step attenuator on the noise path). A ratio-based SNR cancels differences between units.
- **TX gain.** Drop it from the search, or optimize goodput per joule.
- **Replay design.**
  - Measure the full grid once per condition, keeping per-packet outcomes.
  - Freeze hyperparameters on dev conditions.
  - Run at least 200 replay seeds.
  - Validate live with 5 seeds × 3 arms × 2 conditions.
  - Interleave arms, track drift with an hourly sentinel, analyze censored trials with survival analysis, and apply Holm correction.
- **Pluto setup.** Manual RX gain, low IF, 30-minute warm-up, no AD9364 unlock.
- **Modem.** Reuse liquid-dsp's flexframe (MIT licence; it parameterizes modulation, FEC, CRC and length) or GNU Radio's packet_tx/packet_rx. This saves 50–80 h.
- **RQ2 checks.** Add a 2×2 TX/RX unit swap and a test–retest run.
- **Phase B controls.**
  - Keep steppers de-energized during measurement.
  - Use a non-metallic stage.
  - Randomize distance order.
  - Use identical-drive dummies: a bifilar coil, a capped LED, a resistor.
  - Use acoustic time of flight.
  - Hash the receiver's decisions before the truth is revealed.
- **Regulatory.** Confirm Part 15 status early; unattended runs depend on it.

**Equipment (before tax)**

| Change | Cost |
|---|---:|
| Noise-injection kits ×2 | +$340 |
| Second enclosure per bench | +$240 |
| Coupler or splitter for the RTL-SDR monitor | +$170 |
| Spare Pluto | +$253 |
| Remove: second Red Pitaya, GNSS, USB isolators, ultrasonic kit, lasers, one RM3100, one audio interface, power banks | −$1,075 |
| Fiber media converters, linear supply, ND filters | +$150 |
| Replicator honorarium | +$500 |

The net change is about +$580, mostly offset by the $450 mini-PC line.

**Safety**

- **Lasers.** Defer them, or use Class 2 modules with measured output; cheap ones exceed their labels. IR sources must be Class 1. Cap drive current in hardware and enclose the beam.
- **Ultrasound.** Expect about 120 dB SPL at 30 cm (verify). Cap the drive and enclose the transducers.
- **Other.** Resonant coils can reach hundreds of volts. Use UL-listed batteries under 100 Wh. Fit the stage with limit switches and an emergency stop.

**Text replacements**

- "Parts cost about $880 per bench." → "RF parts cost about $880 per bench before tax; a complete kit with shielding, noise injection and tax is about $1,400, excluding the computer."
- "An open bench costing under $1,000 per copy" → "An open bench whose RF chain costs under $1,000".
- "Can the system rediscover known physical channel laws from its own experiments?" → "Can the system, choosing its own measurements, estimate known channel scaling laws more efficiently than a fixed sweep?"
- "without raising false alarms on clean runs?" → "and at what false-alarm rate on clean runs?"
- "There is no low-cost, openly documented version" → "We found no maintained, openly documented low-cost version".
- "…complements … FreeDV's RADE." → delete it. A UHF AWGN bench does not exercise an HF neural modem.
- "Phase A is conducted only, behind a physical transmit-enable switch held by a licensed supervisor." → "Phase A is cabled only; a hardware transmit interlock controlled by a licensed supervisor gates every campaign."

## 5. Minimal 12-month scope

| Months | Work |
|---|---|
| 1–3 | Bench A; E0 (leakage, carrier offset, linearity, noise calibration, uncertainty budget); E1 produces Dataset 1 |
| 4–5 | Pre-registration; arms frozen |
| 5–7 | Measured grid at 6 C/N0 conditions plus 1 time-varying condition (Dataset 2); replay and live validation |
| 7–10 | Bench B; unit swap; test–retest; transfer (Dataset 3) |
| 9–12 | Phase B pilot: one magnetic-induction channel (air-core coils, bifilar dummy, one Red Pitaya) for RQ4a plus an RQ4b pilot; LED demonstration for workshop 12 |

Deferred: the second node, GNSS, optical and acoustic science, RQ5 and the LLM arm. The plan uses about 170 h for Phase A and 70 h for Phase B, which is feasible only with the reused modem and a volunteer-built stage.

## 6. Technical errors

1. **"r⁻⁶ for near-field magnetic induction power".** This holds only for r much larger than the coil radius (on-axis B ∝ a²/(a²+r²)^{3/2}), with weak coupling and no nearby metal.
2. **"r⁻² for optical and acoustic point sources".**
   - A collimated laser gives roughly constant power (≈ r⁰) over 1 m.
   - Indoor sound flattens beyond the critical distance (0.5–1.5 m).
   - At 40 kHz, standing waves ripple every 4.3 mm and absorption is about 1 dB/m.
3. **"separation beyond near-field range".** λ/2π is about 350 m at 136 kHz.
4. **A "Faraday enclosure" as a magnetic control.** Copper mesh barely attenuates kHz magnetic fields.
5. **"USB galvanic isolators … $35".** These are Full-Speed (12 Mb/s) and cannot carry 192 kHz stereo audio (about 9.2 Mb/s isochronous).
6. **"GNSS PPS … latency measurement".** PPS jitter of tens of nanoseconds cannot resolve 3.3 ns/m.
7. **"Calibrate path loss with a VNA".** A NanoVNA cannot span 60–91 dB; measure each element separately.
8. **"Class 2 or lower laser modules" (optical kit, alongside IR sources).** Class 2 exists only for 400–700 nm. Any IR laser must be Class 1, and IR LEDs fall under IEC 62471.
9. **"Red Pitaya measurement boards at about $1,200 each" (§3.4).** A board is about $470; the whole node is about $1,200.

## 7. Venues and citations

**Venues:** GRCon proceedings, ARRL/TAPR DCC and QEX; ACM WiNTECH (RQ2), IEEE ICMLCN, RSC *Digital Discovery*; *HardwareX*, JOSS, *Data in Brief*; *American Journal of Physics*; HamSCI Workshop.

**Citations**

1. Sun & Akyildiz (2010), "Magnetic induction communications for wireless underground sensor networks," *IEEE Trans. Antennas Propag.* 58(7) (verify DOI).
2. Liang et al. (2021), "Benchmarking the performance of Bayesian optimization across multiple experimental materials science domains," *npj Comput. Mater.* 7:188 (verify).
3. Schmidt & Lipson (2009), *Science* 324:81–85, doi:10.1126/science.1165893, and Udrescu & Tegmark (2020), *Sci. Adv.* 6:eaay2631, doi:10.1126/sciadv.aay2631.
4. Balandat et al. (2020), "BoTorch," arXiv:1910.06403.
5. Bicket (2005), *Bit-rate Selection in Wireless Networks*, MIT MS thesis (verify).
