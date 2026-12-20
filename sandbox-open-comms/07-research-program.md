# Component 3: Open Experimental Communications Laboratory

**Status:** Proposed design (author: grant team). Nothing in this document describes completed research. The original brief for this component was lost when the master prompt was truncated at 20,000 characters. This design keeps the stated ambition (an autonomous experimental laboratory that uses automation and AI) and grounds it in methods that reviewers can check and that comply with FCC rules.

---

## 1. Why this component exists

Most amateur and community networking knowledge is anecdotal. People say "LoRa gets 5 km" or "Reticulum handles this topology" without published, reproducible measurements behind it. The Reticulum ecosystem in particular has strong protocol documentation but very little open, systematic performance data from real urban deployments.

A hackerspace is unusually well placed to close that gap. It has:

- a permanent site where instruments can run continuously;
- members with professional software, networking and electronics skills;
- fabrication tools for enclosures, mounts and test fixtures;
- a stream of new learners who can be trained to collect data carefully.

The laboratory turns the education program's hands-on activity into **reproducible, openly published measurements**. That gives learners a real research pathway.

## 2. Naming and framing guidance

The working description "autonomous experimental communications research laboratory" should appear in the application as **"automated, reproducible experimentation with AI-assisted analysis."** The reasons:

1. **Regulatory precision.** Under Part 97, a licensed control operator is responsible for every amateur transmission. Only certain stations and band segments may operate under automatic control (47 CFR 97.109, 97.221). "Autonomous" invites the question "who is the control operator?" The design answers it, and the wording should signal that the answer exists.
2. **Reviewer credibility.** ARDC reviewers are engineers. "Autonomous AI lab" reads as hype. "Closed-loop automated testbed with documented guardrails" reads as competent.
3. **Truthfulness.** The autonomy is real but bounded. Receive-only observation runs unattended 24/7. Conducted (cabled) transmit experiments are scheduled and analyzed by software without a human present, because nothing radiates. Over-the-air amateur transmissions happen only under rules that allow them.

## 3. Research threads

### Thread A: Reticulum and LoRa performance in a dense urban environment

**Research questions**

- A1. How do RNode radio parameters (spreading factor, bandwidth, coding rate, transmit power) affect packet delivery ratio, goodput, latency and airtime under controlled path loss? How do they affect Reticulum path-establishment and link-setup time?
- A2. How does Reticulum transport behave as topology changes (node count, hop count, interface mix of LoRa, IP and serial)? Measure announce propagation, path-request success, convergence time and overhead.
- A3. What is the real-world link performance between fixed and portable nodes across Little Five Points and nearby neighborhoods? Consider terrain, buildings and foliage, by season.
- A4. What is the energy cost per delivered message for battery-powered nodes? This informs off-grid and emergency deployments.

**Methods**

1. **Conducted testbed (core instrument).** RNodes connect through coaxial cable, fixed and programmable step attenuators, and power splitters/combiners inside shielded enclosures. This creates repeatable, adjustable path loss between up to 6–8 nodes and lets the lab emulate line, star, mesh and partitioned topologies. Because the signal path is cabled and shielded, these experiments are designed not to radiate meaningfully. They can run unattended, day and night, without licensing questions. The lab still verifies leakage with a spectrum analyzer or SDR before relying on that assumption.
2. **Fixed outdoor/indoor nodes.** These are a small number of permanent nodes at Sandbox and at volunteer member sites, with permission. Each logs per-packet RSSI, SNR, timestamps and Reticulum transport events.
3. **Field campaigns.** GPS-tagged walk and drive tests use portable measurement kits. Participants follow the published measurement protocol (see §6), which also makes this a training activity.
4. **Analysis.** Results are compared with link-budget and propagation models. Reproducibility is reported explicitly through repeated runs, confidence intervals, and firmware and software versions.

**Outputs**

- An open dataset with a published schema.
- Parameter guidance for community deployments ("recommended RNode settings for urban links of X km").
- An open-source test harness.
- A technical report.
- Bug reports and, where accepted, contributions upstream to Reticulum, RNode firmware or MeshChat.

### Thread B: Urban radio noise and propagation observatory (receive-only)

**Research questions**

- B1. What is the HF and VHF radio-noise floor at an urban mixed-use site? How does it vary by hour, weekday and season?
- B2. Can recurring interference sources be characterized, for example by spectral signature or schedule, and documented in a way that helps other urban operators?
- B3. How do propagation observations from Atlanta (WSPR and FT8 reception reports) compare with propagation predictions over the project year?

**Methods**

- One or two receive-only SDR stations run continuously. Each has a calibrated noise-measurement procedure: a known reference, documented antenna and feed line, and repeatable settings.
- WSPR and FT8 decoders report to public networks (WSPRnet, PSKReporter). Both are receive-only and need no license.
- An optional public web SDR (for example a KiwiSDR) gives remote learners and the public live access to the spectrum. This supports outreach and accessibility.
- Noise measurements follow published methodology where possible, such as the noise-measurement work of the HamSCI community and ITU-R P.372 man-made noise categories. *Do not claim a partnership with HamSCI or any other group unless one is confirmed in writing.*

**Why it fits the lab:** Receive-only stations need no licensed control operator. This is the part of the lab that can be **fully autonomous** without qualification.

**Outputs:** continuous public data feeds (the KiwiSDR web interface and WSPRnet/PSKReporter maps from day one), an archived open dataset, a short annual report on the urban noise environment, and, as a stretch goal, a dedicated public dashboard.

### Thread C: Automated experiment orchestration with AI-assisted analysis (year one: foundation; Phase 2: scale)

This thread is the "autonomous laboratory" in the original ambition, built responsibly. In year one it delivers the orchestrator, provenance capture and classical sequential experiment design on the testbed. ML-assisted analysis of observatory data is a year-one stretch goal. Closed-loop experimentation at larger scale (an attenuator matrix, more nodes, conducted-transmit SDR) is Phase 2 (see `03-budget.md` §7). This matches ARDC's stated preference for R&D proposals with one to three well-defined features.

**What gets built: an open-source experiment orchestrator**

- **Experiments as code.** Each experiment is a version-controlled declarative file: parameters, topology, duration, instruments.
- **A scheduler** that queues and runs experiments on the conducted testbed and the receive-only stations.
- **Instrument drivers.** RNodes run through the Reticulum Python API and RNode tooling. SDRs run through a standard abstraction such as SoapySDR. Programmable attenuators and power meters each get a driver.
- **Provenance capture for every run:** software commit, firmware version, configuration, environment and timestamps. Any published result can be traced and re-run.
- **Automatic analysis and publication** of results to the lab's self-hosted Git and data repository.

**Where AI is used, and where it is not**

> **Upstream license constraint.** Reticulum is distributed under the *Reticulum License*, an MIT-style license with two added conditions. One condition says: "The Software shall not be used, directly or indirectly, in the creation of an artificial intelligence, machine learning or language model training dataset, including but not limited to any use that contributes to the training or development of such a model or algorithm." (Checked 2026-12-20 at github.com/markqvist/Reticulum/LICENSE.) The lab therefore keeps **machine learning away from any data generated with Reticulum** unless the Reticulum author confirms otherwise in writing. MeshChat itself is MIT-licensed, but it runs on Reticulum.

| Use | Data it touches | Description | Human role |
|---|---|---|---|
| **Spectrum classification and anomaly detection** (year-one stretch goal) | Observatory SDR captures (no Reticulum involvement) | Machine-learning models flag unusual signals or interference in spectrum captures and noise-floor series for human review. | Humans label training data, review flags and publish conclusions. |
| **Adaptive scheduling of observatory measurements** (Phase 2) | Observatory and propagation data (no Reticulum involvement) | Software adjusts when and where (band, bandwidth, dwell time) the receive-only observatory samples, concentrating effort on periods of change. | Researchers set objectives and limits. |
| **Sequential design of testbed experiments** | Reticulum testbed results | **Classical design-of-experiments**, not machine learning: factorial and Latin-hypercube designs with sequential refinement, which focus trials where measured variance is highest. ML-based (for example Bayesian) optimization on this data is used **only if** the Reticulum author confirms it is compatible with the license. | Researchers set the parameter space, safety limits and stopping criteria. |
| **AI coding assistants** | Lab-authored code | Optional help writing analysis scripts and documentation. Reticulum source code is **not** submitted to AI services that retain inputs for training. | All published analysis is human-reviewed and reproducible from code. No AI-generated claims are published unreviewed. |
| **Not used** | n/a | AI never decides to key an amateur transmitter, never selects frequencies for over-the-air amateur transmissions, and never acts as a "control operator." | A licensed control operator is responsible for every amateur transmission. |

**Guardrails (to be written into the lab's operating policy)**

1. **Transmit interlock.** Orchestrator software has no path to an amateur-band transmitter except through an explicit, logged, human-enabled control session, or a configuration the Station Trustee has approved and that meets the rules for automatic control (see §5).
2. **Default to conducted.** Transmit experiments run in the cabled, shielded testbed unless an over-the-air test is specifically needed and approved.
3. **Part 15 configuration register.** Every over-the-air unlicensed configuration (frequency, bandwidth, power, antenna) is documented and checked against the applicable Part 15 limits before deployment. Configurations that cannot be shown compliant are not deployed over the air.
4. **Physical kill switch** and logging for every station.
5. **Data ethics.** The observatory records signals, not message content. Any decoded content from public amateur modes is limited to what those public networks already publish, such as call sign, grid and signal report.

### Thread D (stretch, months 7–12): a regulation-compliant Reticulum profile for amateur radio

Reticulum encrypts link traffic by default. Part 97 prohibits messages encoded to obscure their meaning (47 CFR 97.113(a)(4)). Thread D investigates and documents what a compliant amateur-radio use of Reticulum could look like:

- which Reticulum features remain usable unencrypted (for example, unencrypted "PLAIN" destinations and announces);
- whether authentication without confidentiality is feasible within the protocol;
- how station identification (97.119) would be satisfied;
- whether any of this can run on amateur VHF/UHF data segments under automatic control as allowed by 97.221.

The output is a **public technical note**, shared with the Reticulum developers and the amateur community. The lab does **not** transmit Reticulum traffic on amateur frequencies until this analysis is complete, reviewed by an experienced licensed adviser, and approved by the Station Trustee. Even then it does so only unencrypted and properly identified.

*Constraints confirmed from the Reticulum manual (v1.6.2) and source code:*

- PLAIN destinations are unencrypted but are never transported over multiple hops.
- Announces are signed and readable.
- Links, SINGLE and GROUP destinations and LXMF are always encrypted.
- Interface Access Codes (IFAC) mask packet contents and are therefore never used on amateur interfaces.
- RNode and KISS interfaces support automatic identification (`id_callsign`, `id_interval` ≤ 600 s). **[I]** This addresses the 10-minute interval in 97.119(a), but the rule also requires ID at the end of each communication. 97.119(b) lists CW, phone, RTTY/data in a specified code, or image as ID methods, so whether a LoRa ID packet qualifies (especially if LoRa is treated as spread spectrum) is an open question for the regulatory opinion. A CW or phone ID may be needed.

Whether LoRa counts as "data" or "spread spectrum" for automatic control under 97.221 is unsettled; the program will seek an opinion (see `08-regulatory-compliance.md` §§1–4).

## 4. How the research connects to education

| Pathway stage | Research participation |
|---|---|
| Explore (intro workshops) | Participants see live dashboards from the observatory and testbed. |
| Build (node and antenna workshops) | Participants build nodes that can join the fixed-node network and field campaigns. |
| License and operate | Licensed participants can serve as control operators for supervised over-the-air experiments. |
| Research apprentice | Participants run a field campaign with the published protocol, analyze one dataset, and write a short lab note. |
| Contributor or instructor | Participants maintain instruments or orchestrator code, mentor newcomers, or teach a workshop. |

The "Measuring Networks" workshop (W9 in the curriculum) is the formal entry point to the lab.

## 5. Compliance summary for the laboratory

*(Detailed in `08-regulatory-compliance.md`; to be finalized after regulatory verification.)*

| Activity | Regulatory basis | Can run unattended? |
|---|---|---|
| Receive-only SDR observatory, WSPR/FT8 reception, web SDR | Receiving needs no license. | Yes |
| Conducted (cabled, shielded) testbed | Designed not to radiate; leakage verified. | Yes |
| Over-the-air LoRa/Reticulum (encrypted) on 902–928 MHz | Part 15, unlicensed, within the documented compliant configuration. | Yes, if configuration is verified compliant |
| Amateur HF/VHF/UHF voice and digital operation | Part 97, licensed control operator. | No: local or remote control by a licensed operator |
| Automatically controlled amateur data stations | 97.221 band segments only; unencrypted; identified. | Only where 97.221 permits and the Trustee approves |
| Reticulum over amateur frequencies | Part 97: no obscured content; identification required. | Not until Thread D analysis is approved |

## 6. Data management and open science

- **Licenses.**
  - **Code:** MIT for code that imports or links Reticulum (permissive, ARDC-preferred, and free of the compatibility questions a copyleft license would raise against the Reticulum License's added conditions). AGPLv3 is possible for standalone tools with no Reticulum dependency.
  - **Documentation and curriculum:** CC BY-SA 4.0.
  - **Observatory data:** CC BY 4.0.
  - **Datasets generated with Reticulum:** CC BY 4.0, as ARDC's open-access terms require, with a notice of the Reticulum License conditions. We will brief the Reticulum author before publication. If the author objects to raw logs, we will publish aggregated results instead.
- **Hosting.** The primary copy is on Sandbox's self-hosted Forgejo instance (git.sandboxatl.org). Mirror code to a public mirror (for example GitHub or Codeberg) and deposit datasets with a DOI-issuing archive (for example Zenodo) at each milestone so the outputs survive any single site.
- **Measurement protocol.** A versioned, public protocol document specifying equipment, settings, calibration, logging format and metadata. Field data that does not follow the protocol is labeled as such.
- **Privacy.** Field campaign data records node locations only at sites where the owner consents. Personal locations are coarsened before publication. No message content is logged.
- **Reporting.** Quarterly public lab notes; an annual technical report; all datasets cited with DOIs.

## 7. Indicative research equipment

*(Costed in `03-budget.md` once pricing research is complete.)*

- **Conducted testbed:** 6–8 RNode-compatible boards dedicated to the testbed; fixed SMA attenuators; 2–4 programmable step attenuators; splitters/combiners; shielded RF enclosures; coaxial jumpers; a calibrated power meter or a spectrum analyzer such as a tinySA Ultra to verify levels.
- **Observatory:** a wideband HF SDR (for example an RX-888 MkII or an SDRplay RSPdx-R2) or a KiwiSDR; a host computer; an outdoor or window-mounted receive antenna; a bandpass filter or limiter for front-end protection.
- **Compute and storage:** a modest server or NAS for data storage and analysis, hosted in Sandbox's existing computing infrastructure if capacity allows (confirm with Ops).
- **Field kits:** 3–4 portable measurement kits (RNode, GPS, battery, logger).

## 8. Measurable research outcomes (12 months)

**Core deliverables** (funded time: the Program Director's 416 hours, which also cover management, the station and education coordination, plus volunteer lab engineers and apprentices):

| Outcome | Target |
|---|---|
| Measurement protocol v1.0 published | Month 3 |
| Conducted testbed operational with ≥6 nodes | Month 4 |
| Receive-only observatory and public web SDR online; WSPR/FT8 reporting | Month 4 |
| Testbed sweep runner with provenance capture (orchestrator v1.0, MIT) | Month 10 |
| Parameter-sweep dataset (Thread A1) published with DOI (CC BY 4.0) | Month 8 |
| One field campaign dataset (Thread A3) | Month 12 |
| Annual technical report | Month 12 |
| Research apprentices completing a lab note | ≥6 |

**Stretch goals** (only if volunteer capacity allows; otherwise Phase 2):

- machine-learning flagging of observatory data;
- a second field campaign (second season);
- a public dashboard beyond the KiwiSDR interface and the WSPRnet/PSKReporter maps;
- the Thread D technical note.

These targets are proposals. Adjust them once personnel time and equipment are confirmed.
