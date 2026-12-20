# Pre-Application Pilot Demonstration Protocol

**Purpose.** Show ARDC reviewers four things with a small, honest demonstration:

- experimental competence
- documentation quality
- reproducibility
- that the closed-loop idea works on real hardware

**Target.** Complete by **2 January 2027**, with a second member's reproduction by 5 January, for the 14 January submission. Option B hardware is the fallback if Plutos cannot be borrowed in time. A modest working demonstration beats an ambitious, unreliable one.

> **Rule:** never present simulated results as physical measurements. Any plot generated from simulation must be labeled "simulation" in its title and caption.

## 1. Research question

On a cabled, attenuated radio link built from borrowed or low-cost hardware, do measured bit-error-rate (BER) and packet-error-rate (PER) curves for BPSK and QPSK follow theory as the signal-to-noise ratio (SNR) is varied? Second, can a simple automated script find the highest-throughput configuration among a small set faster than trying them all?

## 2. Equipment (borrow first)

| Option | Hardware | Notes |
|---|---|---|
| **A (preferred)** | 2 × ADALM-Pluto (about $253 each) or one borrowed pair; 2 × 30 dB SMA attenuators; SMA cables; existing laptop | Full-duplex, two independent oscillators; identical to the proposed bench |
| **B (cheapest)** | Borrowed HackRF One (TX only) → ≥ 60 dB attenuation → RTL-SDR V4 (RX); existing laptop | One-way link only. HackRF maximum input is −5 dBm, so never connect TX directly to an RX port. Use carrier-offset estimation in software |

No antennas are attached at any time. All ports carry cables or 50 Ω terminations. Run on an amateur-band center frequency (e.g., 432 MHz) at minimum TX gain, with a licensed person present. Measure leakage at 1 m with the RTL-SDR (receiver dongle) before starting.

## 3. Procedure

1. **Characterize the link.** Record the path loss for each attenuator combination, using a NanoVNA if available, or nominal values flagged as such. With the TX disabled, record the received noise floor.
2. **Validation sweep.**
   - Transmit 10⁵ random bits per point, in framed packets, for BPSK and QPSK.
   - Sweep SNR across 6–8 points by changing TX gain (option A) or attenuators (option B).
   - Log raw counts, gains, timestamps and software versions to CSV.
3. **Compare with theory.** Overlay theoretical BER versus Eb/N0, with the measured Eb/N0 calibrated from the estimated SNR. Report the offset in dB and discuss the reasons (implementation loss, synchronization).
4. **Mini closed loop.**
   - Define 12 configurations: 2 modulations × 3 symbol rates × 2 frame lengths.
   - At one fixed SNR, run an exhaustive sweep (the oracle) and a simple adaptive search: successive halving or a Thompson-sampling bandit.
   - Report how many trials the search needed to find a configuration within 95% of the best goodput, averaged over 10 random seeds.
5. **Independent reproduction.** A second member, not involved in steps 1–4, follows the written instructions only. They repeat steps 2–3 and log every unclear instruction as a documentation defect.

## 4. Deliverables (for the application's "supporting information")

- [ ] One-page write-up: question, setup photo, equipment list with costs, the two plots (measured versus theory; search versus exhaustive), the measured offset, limitations.
- [ ] Repository (private until approved, then public under MIT license) with scripts, raw CSVs and README.
- [ ] Reproduction note: the second person's results overlaid on the first, plus the list of documentation defects and fixes.
- [ ] Photos: no faces without consent; no participant data.

## 5. Limitations to state plainly

- A conducted additive-white-Gaussian-noise channel only.
- Small sample sizes.
- Option B is one-way.
- Calibration rests on nominal attenuator values if no VNA is available.
- The pilot validates the measurement chain and the loop, **not** any claim about novel methods.

## 6. Time budget

About 20–30 volunteer hours. The pilot is unpaid pre-award work and is not charged to the grant.
