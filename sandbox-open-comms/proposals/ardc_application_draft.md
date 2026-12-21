# ARDC Grant Application: Draft v0.9

**Status: draft for internal review. Not submitted.** Fields follow the published ARDC application questions as they appear in ARDC's example proposals and instructions. The live form at grants.ardc.net requires login, so field names and order must be re-checked there before pasting.

Bracketed **[■ …]** items need applicant facts (see `administration/missing_information_and_decision_log.md`). Do not submit until every [■] is resolved or removed.

---

## Summary fields

| Field | Entry |
|---|---|
| **Project title** | Sandbox Open Communications Lab: From Mesh Networks to Amateur Radio to Open Experimentation |
| **Organization** | Technology Empowerment Lab, Inc. (d/b/a Sandbox Atlanta), EIN 99-1522721, 483 Moreland Ave NE, 3rd floor, Atlanta, GA 30307 |
| **Tax status** | [■ 501(c)(3) public charity, determination dated ___ / or fiscal sponsor: ___] |
| **Category** | Education, with research and development deliverables |
| **ARDC priority area** | Open Source Education (amateur radio within computer networking and programming curriculum; hands-on projects for maker organizations) |
| **Amount requested** | **$67,750** |
| **Duration** | 12 months from award |
| **Project lead** | [■ Austin full name, call sign once issued], Program Coordinator & Research Lead |
| **Authorized signatory** | [■ Board officer name, title] |
| **Short summary (≈ 100 words)** | Sandbox, a member-run hackerspace in Atlanta, will turn its existing decentralized-networking activity into a permanent, openly documented pathway into amateur radio for programmers, sysadmins and makers. The program has three linked parts. A free 12-session open curriculum moves from building Reticulum and LoRa mesh nodes to antennas, Linux gateways and licensing. A community HF/VHF/UHF station is run by licensed volunteers. A low-cost "self-driving" experimental bench lets software design, run and measure communication experiments across radio, magnetic, optical and acoustic channels; it is published openly and rebuilt independently at a second site. |

---

## 1. Who is your organization, and what is its mission?

Sandbox is a member-run hackerspace on the third floor of the Hartz building in Atlanta's Little Five Points. Its stated mission is to be "a hackerspace for anyone and everyone… to create, research, teach, learn, collaborate." It opened at its current location in late 2024. Technology Empowerment Lab, Inc., a Georgia nonprofit corporation, is the legal entity that holds Sandbox's lease, finances and contracts. Its board sets policy and appoints the officers who sign agreements. Day-to-day activity runs through member-led "initiatives" that report to the membership and may hold earmarked funds. This program would be one such initiative.

**Sandbox is open to the public every Friday at 6 PM** and hosts a dense calendar of free technical programming. Its public calendar lists 130 events from December 2024 to March 2027, including:

- biweekly **sysop meetups** on self-hosting and network infrastructure (since February 2025);
- monthly **digital security clinics** (since July 2025);
- **repair days** that include soldering;
- **capture-the-flag events** with OWASP Atlanta;
- monthly **ATL2600** meetups;
- a beginner **soldering workshop** hosted by Atlanta Women in Cyber (November 2026);
- **Linux, 3D-printing and live-coding workshops**;
- **CounterSpy**, a two-day digital-security conference with talks and workshops (April 2025).

Sandbox is funded almost entirely by its community. In late 2026, 40–46 people contributed monthly through Open Collective, up from about 23 in early 2025. Dues are $80/month, or $40/month for low-income members; nearly half of 2026 dues payments used the low-income rate. Finances are publicly visible on Open Collective.

**Technical capacity.** Sandbox members run their own infrastructure:

- a Forgejo code forge with continuous-integration runners (git.sandboxatl.org);
- a server rack with virtualized lab environments;
- Nextcloud and wiki services;
- a public Reticulum (Nomad Network) presence.

Since June 2026 a member-maintained build pipeline has published **13 automated Linux releases of the open-source Reticulum MeshChat client**. These keep the client current with upstream Reticulum releases after upstream releases slowed, and have been downloaded about 300 times. Sandbox also published an introductory tutorial, *Using Reticulum with MeshChat* (2025, updated 2026). [■ If documented: "Sandbox members have taught ___ decentralized-networking workshops since ___, reaching ___ participants."] [■ If held: "In mid-2026 Sandbox ran a two-day circuit-board design workshop for ___ participants, with reduced-price places for low-income attendees."]

## 2. Why do you want to do this project?

**The problem.** Many of the people best equipped to advance digital amateur radio never encounter it. They are programmers, network engineers, sysadmins, security researchers and makers. Many come to Sandbox already running mesh networks, Linux servers and LoRa devices, but see amateur radio as unrelated to their interests. Meanwhile, the open-source mesh software they use, including Reticulum, is encrypted by design. That is legal on unlicensed links but not on amateur frequencies. Nobody shows these newcomers where the boundary is, or what they could do on the other side of it.

There is also a gap for people who want to experiment, not only operate. Affordable closed-loop experimentation, where software proposes an experiment, runs it and learns from the result, has transformed chemistry and materials science. It remains largely inaccessible for communications outside well-funded laboratories. The best-known agentic radio testbed requires roughly $8,000–10,000 or more of 5G hardware.

**What the grant changes.** Sandbox already has the audience, the infrastructure skills and the beginnings of a curriculum. It lacks:

- a station where newcomers can get on the air legally under supervision;
- structured, recurring instruction that does not depend on one volunteer's spare evenings;
- equipment and dedicated time to build an open experimental platform that others can reproduce.

ARDC funds would provide exactly those. They would not pay Sandbox's general operating costs, which members' dues and a sublease cover. The budget's indirect rate (10%) includes only a proportional share of the space the program uses; members bear the rest.

**Who benefits.**

- An estimated 55–70 distinct learners attending about 85 workshop places.
- At least 25 people taking part in supervised operating sessions.
- Volunteers who become instructors and control operators.
- Through open publication, any makerspace, club or classroom that wants to reuse the curriculum or rebuild the bench.

Recruitment focuses on younger adults, students and technology workers without access to radio equipment or institutional laboratories. All workshops are free, and three are held at an accessible venue.

## 3. What is your project plan?

### 3.1 Design: one pathway, three components

| Stage | Component | What participants do |
|---|---|---|
| **Discover** | **A. Open networking curriculum** (12 workshops) | Build a Reticulum/LoRa node; learn antennas, Linux gateways and measurement; contribute to open source |
| **Operate** | **B. Community amateur radio station** | Supervised HF, VHF/UHF and digital-mode operating; licensing pathway |
| **Investigate** | **C. Open Experimental Communications Bench** | Reproduce and extend controlled communication experiments; contribute data and code |

Participants can enter at any stage, but the design deliberately moves people from the first to the third. The two advanced workshops are open to anyone who completed the earlier sessions.

### 3.2 Component A: open curriculum (12 workshops)

Each workshop runs three hours, takes 10 seats (8 in lab sessions), has two instructors and is free. First-time builders receive a take-home LoRa node kit. Sessions:

1. Networks without the Internet: Reticulum fundamentals
2. Build a LoRa node
3. Electronics and soldering
4. Antennas and RF measurement (NanoVNA)
5. Linux gateways and troubleshooting
6. A community mesh, measured
7. From mesh to ham radio: Part 97 essentials
8. Digital modes on the air (supervised)
9. Contributing to open source
10. License study jam and exam referral
11. Advanced lab I: SDR fundamentals on the bench
12. Advanced lab II: automated experimentation and reproducibility

**Regulatory boundary built into the syllabus.** Encrypted Reticulum traffic runs only on wired, Wi-Fi and Part 15 LoRa links, never on amateur frequencies. Amateur sessions use open, documented modes (FT8, APRS, AX.25 packet, voice) with station identification and a licensed control operator. Session 7 teaches *why*: 47 CFR 97.113(a)(4).

Materials build on Sandbox's existing Reticulum tutorial and are published as 12 modules under CC BY-SA 4.0. Each module includes instructor notes, a bill of materials and a practical skills check.

### 3.3 Component B: community station

**Equipment.**

- An HF/6 m 100 W transceiver (Icom IC-7300MK2 class).
- A VHF/UHF mobile with APRS (Yaesu FTM-200DR class).
- Separate 30 A supplies.
- A dual-band base antenna.
- A multiband HF wire or vertical antenna, or a portable HF kit.
- LMR-400 feed lines with surge protection.
- A sound-card interface for packet and Winlink.
- A small server for remote access using the open-source wfview and Hamlib.

**Installation.** A licensed electrician and our station adviser verify bonding and grounding (NEC Article 810) and complete an RF-exposure evaluation before first transmission. [■ Landlord status: "Written permission for rooftop antennas was granted on ___" / or: "Our base case is a portable and indoor configuration. If the landlord approves rooftop antennas, permanent HF and VHF/UHF antennas will be installed; the budget shows both."]

**Operation.**

- Supervised public sessions twice a month from month 3, run by volunteer licensed control operators.
- Guest operation under direct supervision.
- Monthly participation in local nets and activities.
- Logs kept for evaluation.

A distinct club ("Sandbox Open Communications Lab Amateur Radio Club", at least four members) will apply for a club call sign through a Club Station Call Sign Administrator. [■ Trustee: Austin, once licensed, or the station adviser.] **No grant-paid person acts as control operator during paid time.**

### 3.4 Component C: Open Experimental Communications Bench

We will build an affordable, openly documented "self-driving" laboratory. Software proposes, runs, measures and analyzes communication experiments in a closed loop, the same design-execute-measure-learn cycle used by self-driving laboratories in materials science.

**Phase A (months 1–8): cabled radio bench.** Two ADALM-Pluto software-defined radios are linked through at least 60 dB of fixed attenuation and a programmable step attenuator, with an independent RTL-SDR monitor. Nothing is radiated. Parts cost about $880 per bench, excluding the host computer.

- **RQ1.** In a space of about 960 link configurations (modulation, coding rate, symbol rate, frame length, transmit gain) and at controlled signal-to-noise ratios, how many measured trials do Bayesian optimization and bandit search need to reach 95% of the best achievable goodput? We compare them with random search, a conventional fixed adaptive-modulation table, and an exhaustive sweep, with Shannon and finite-blocklength bounds as reference ceilings.
- **RQ2.** Does a second bench, built independently from our documentation by someone outside the core team, reproduce the curves and configuration rankings within pre-stated tolerances?

**Phase B (months 6–12): multi-channel extension.**

- **Setup.** Two separately powered, GNSS-time-stamped nodes, each built around a Red Pitaya measurement board, add near-field magnetic-induction, free-space optical and acoustic/ultrasonic channels. A motorized stage built in-house lets the system control distance and orientation. Each node costs about $1,200.
- **RQ4.** Can the system rediscover known physical channel laws from its own experiments, for example how received power falls with distance for magnetic induction versus light? Can it detect measurement artifacts deliberately planted by a second person, such as ground-loop coupling or acoustic leakage, without raising false alarms on clean runs? A system that might one day find something unexpected must first be shown to rediscover what is known and not fool itself.
- **RQ5 (exploratory).** Does closed-loop search across single and combined channels find signaling methods that are more efficient (bits per joule) or more robust than the best single channel chosen by an experienced person?

**Scope control.** Phase B is a software extension of the Phase A orchestration code. If Phase A slips, Phase B is reduced to the magnetic and optical channels only, and this will be reported.

**Why several physical channels belong in an amateur radio project.** Amateur allocations include low frequencies (2200 m and 630 m), where magnetic-induction effects dominate at short range. They also include frequencies above 275 GHz, where amateurs experiment with optical light-beam links [■ verify 47 CFR 97.301 wording before submission]. Acoustic links are a cheap, safe teaching analogue, and a classic source of measurement artifacts that any automated system must learn to recognize.

**Rigor.**

- Hypotheses, metrics and sample sizes are pre-registered on Zenodo before the main experiments.
- Results are reported whether positive or negative.
- Any result that deviates from established models goes through a published replication-and-control protocol before being reported as anything other than an artifact. The protocol covers repetition, hardware swap, battery isolation, channel-blocking controls, blinding and external review.
- An optional exploratory arm (RQ3) compares a language-model-based experiment proposer against Bayesian optimization at an equal trial budget, with every proposal validated and logged.

**Operating boundaries.**

- Phase A is conducted only, with permanent fixed attenuation and a physical transmit-enable switch controlled by a licensed supervisor.
- Phase B uses Part 15–compliant low-level magnetic and acoustic signals and Class 2 or lower lasers.
- The bench has no network or software path to the community station.
- No interception, jamming or encryption experiments.
- Reticulum is not used anywhere in the bench or its datasets.

**Why this matters to amateur radio.**

- It gives experimenters a reproducible, low-cost way to test modes and link settings against theory before going on the air.
- It produces openly licensed, hardware-captured datasets. Widely used public RF datasets carry known errata and non-commercial licenses.
- It complements ARDC-funded learned-waveform work, such as FreeDV's RADE, with measurement infrastructure.
- The advanced workshops turn the research into hands-on education.

### 3.5 Schedule and milestones

| Months | Work | Milestone and acceptance criterion |
|---|---|---|
| 1–2 | Restricted ledger and payroll; procurement; members build workbenches; station installation; bench A assembled and characterized; workshop calendar published | **MS1:** station passes adviser checklist (bonding, surge protection, RF-exposure evaluation, station manual); bench calibration published; 12-session calendar public |
| 3–5 | Workshops 1–5; operating sessions begin; modules 1–5 published; validation dataset | **MS2:** ≥ 5 workshops and ≥ 40 attendances; ≥ 4 operating sessions; Dataset 1 with DOI |
| 6–8 | Workshops 6–9 (incl. first at accessible venue); optimizer experiments; pre-registration; Phase B nodes built; bench B kit to replicator; interim report | **MS3:** ≥ 9 workshops; Dataset 2; replicator's build date fixed |
| 9–10 | Advanced labs 11–12; replication run; bench v1.0; rediscovery and artifact trials; licensing study jam | **MS4:** v1.0 tagged; replication results in; ≥ 8 advanced-lab completers |
| 11–12 | Evaluation; technical report; public talk; maintainer training; final report | **MS5:** all outputs public; ≥ 2 trained maintainers each for station, bench and curriculum |

### 3.6 How we will know we succeeded

| Measure | Target |
|---|---|
| Workshops delivered (≥ 3 at accessible venue) | 12 |
| Places offered / attendances | 116 / ≥ 85 |
| Distinct learners (repeat learners) | 55–70 (≥ 20) |
| Nodes built or configured | ≥ 40 |
| Supervised operating sessions | ≥ 18 |
| Distinct station participants | ≥ 25 |
| Licensing referrals / exam attempts / confirmed licenses (verified in ULS with consent) | ≥ 25 / ≥ 15 / ≥ 10 |
| New instructors | ≥ 2 |
| New volunteer control operators | ≥ 3 |
| Open curriculum modules | 12 |
| Independent reuse of the curriculum by another makerspace | ≥ 1 |
| Bench v1.0 release | 1 |
| Published datasets with DOIs | ≥ 3 |
| Independent replication with a quantitative agreement report | 1 |
| Technical report plus public talk | 1 + 1 |

We distinguish places offered from attendance, and referrals from confirmed licenses. The interim and final reports will state what did not work.

### 3.7 Risks and mitigation (summary)

| Risk | Mitigation |
|---|---|
| Antenna permission | A portable base case keeps the station sessions on schedule |
| Low attendance | Free sessions; recruitment through existing partner channels; milestone reviews |
| Too few control operators | Partnerships with Atlanta Radio Club and Georgia Tech ARC |
| Research overclaiming or measurement artifacts | Pre-registration; conventional baselines; planted-artifact tests; external review |
| Key-person dependence | Documented work packages; backup trustee; two maintainers per function |
| SDR supply | Portable software via SoapySDR |

The full register is in the supporting information.

### 3.8 Sustainability

**After the grant, without a paid coordinator,** the minimum program costs about $3,700/year:

- monthly volunteer-run operating sessions;
- four workshops per year paid from donations and Sandbox's paid-event policy, which returns at least 50% of net income to Sandbox;
- kit fees at cost;
- open bench nights.

**What lasts regardless.** All equipment remains communal property, inventoried and maintained by trained volunteers. All materials carry open licenses and DOIs. Our goal for a later, separate proposal is a multi-site replication network across Atlanta makerspaces. That would build on Year 1 results; it is not assumed here.

## 4. Describe your outreach plan

**Recruitment.**

- Sandbox's weekly open house; announcements on Sandbox's Mastodon and Instagram, and in its members' and announcements channels.
- Partner communities that already meet at Sandbox: OWASP Atlanta, ATL2600, Atlanta Women in Cyber, sysop meetups.
- Georgia Tech student organizations, including the Georgia Tech Amateur Radio Club (W4AQL).
- Atlanta Radio Club (W4DOC) for mentors and graduates' next steps.
- The Fulton County Library System for accessible public sessions; other makerspaces (Freeside, Decatur Makers).

[■ Insert each partner's confirmed commitment from its letter, e.g., "Atlanta Radio Club will provide two volunteer control operators for four sessions."]

**Access.**

- All workshops are free, with take-home kits for first-time builders.
- Sandbox's space is on a third floor without elevator access. Three workshops are therefore held at an accessible venue, using a mobile kit cart and remote station access supervised by a licensed operator on site.
- The FCC's $35 license application fee is reimbursed for participants who earn a license.

**Volunteers and collaborators.**

- Graduates are invited to co-teach and then lead sessions.
- Licensed graduates join the control-operator roster.
- Experimenters can contribute to the bench repository and datasets.

**Sharing results.**

- All curriculum, code, hardware designs and data are published on Sandbox's public Forgejo with a mirror for discoverability, and archived on Zenodo with DOIs.
- Results go into a written technical report and a talk at a regional amateur radio or open-source event.
- Photos and short videos are provided for ARDC's channels, with ARDC's photo release form for anyone under 18.

## 5. How does your project align with ARDC's mission and granting goals?

- **Learning.** It brings a new audience into amateur radio and digital communications through a 12-module open curriculum. It answers ARDC's Open Source Education priority example nearly word for word: "incorporating amateur radio into computer networking and computer programming," as a "scalable, hands-on project to help radio clubs and maker organizations engage their communities."
- **Experimenting.** It builds an open, under-$1,000-per-bench experimentation platform with pre-registered research questions on link adaptation and multi-channel signaling, plus a reproducibility test. This connects to ARDC's R&D interest in low-cost, hackable SDR technology and improved modulation and link performance.
- **Doing.** It creates a community station where newcomers operate digital modes on HF and VHF/UHF under supervision, and moves them toward licenses.
- **Vision.** It is open source, avoids gatekeeper technology, is reproducible by other maker communities, and is unlikely to be funded elsewhere.
- **Geography.** On a name screen of ARDC's 2019–2026 award list, no recipient or project title names Georgia or Atlanta. That is a screen, not proof, since locations are not listed.
- **Under-represented audiences.** It reaches makers, software and security communities, and younger technologists who are new to amateur radio. Programming is free and in-person, with accessible-venue sessions.

## 6. Who will carry out your project?

- **[■ Austin full name], Program Coordinator & Research Lead.** Paid part-time, 480 hours (about 9 hours/week) at $40/hour, with the rate set by the board without his participation.
  - Duties: project management, research design and analysis, procurement, instructor coordination, documentation and ARDC reporting.
  - [■ 2–3 factual sentences from his CV: degrees, research roles, instrumentation and experimental-methods experience, prior projects.]
  - [■ License: Technician/General earned ___, call sign ___.]
- **[■ Name], Lead Networking Instructor and Curriculum Author.** Paid per workshop plus 60 authoring hours.
  - [■ e.g., "maintains Sandbox's automated MeshChat build pipeline and wrote Sandbox's Reticulum tutorial."]
- **[■ Names], Instructor pool.** Paid per workshop, two per session. [■ experience]
- **[■ Name, call sign], Station Technical Adviser.** General or Extra class, [■ years] licensed.
  - Station design, grounding and RF-exposure review, mentoring, backup trustee.
  - Paid a modest stipend for advising, never for operating.
- **[■ Names, call signs], Volunteer control operators** (at least three).
- **[■ Name, affiliation], Independent replicator.** Builds bench B from the documentation.
- **Delegated technical contributors (task-order pool).** Defined tasks are assigned through written task orders, at $30–40/hour, to members and partner-community contributors with the right skills. The coordinator is paid from the pool only as a disclosed fallback: if a task finds no qualified contributor after a 14-day open call, the board may assign it to the coordinator (recused). Those hours are paid at the same $40/hour as payroll hours, capped at 160 extra hours, so the coordinator's maximum is 640 hours. Any such shift is reported to ARDC. Tasks: research software engineering for the bench, station installation and documentation, outreach and accessibility coordination, fabrication leadership, and evaluation data. [■ Name any already identified.]
- **[■ Name], Treasurer / Grant Administrator.** Restricted-fund accounting, payroll, budget-versus-actual.
- **Fabrication volunteers** from Sandbox's Fabrication Initiative. They build the workbenches and enclosures with Sandbox's CNC and 3D printers.

Paid roles cover work that volunteers cannot reliably sustain: program management, curriculum authoring, scheduled instruction, research analysis and software engineering. Paid work is spread across at least eight people. The coordinator's share is about a third of the budget. Operating, mentoring, fabrication and hosting remain volunteer-led, as they are today. Timesheets tie paid hours to deliverables and are reviewed quarterly by the board.

## 7. How does your project fulfill ARDC's open access goal?

| Output | License | Home |
|---|---|---|
| Software (bench experiment manager, analysis, channel drivers, setup scripts) | MIT | Sandbox Forgejo, public mirror |
| Hardware designs (enclosures, coil formers, motorized stage, wiring) | CERN-OHL-S v2 | Sandbox Forgejo, public mirror |
| Curriculum, technical report, photos, video | CC BY-SA 4.0 | Sandbox Forgejo; archived on Zenodo |
| Datasets | CC BY 4.0, with schema and calibration files | Zenodo, with DOIs |

Pre-registrations are public before the main experiments, and negative results are published. No participant data or credentials are ever published. Where AI tools assist with code or documentation, the repository says so and a named human maintainer reviews every contribution.

## 8. Supporting information

1. **Budget** (attached spreadsheet). $67,750 total:
   - Personnel $41,037: coordinator $19,200 wages (480 h at $40) plus $2,487 employer costs; instructors $7,200; curriculum authoring $2,400; adviser $1,200; delegated task-order pool $8,550 (245 hours at $30–40 for software engineering, station installation, outreach and accessibility, fabrication and evaluation).
   - Electrician $800.
   - Station $5,416.
   - Networking teaching hardware $4,543.
   - Experimental bench $5,723.
   - Workbenches and storage $1,416.
   - Outreach and participant support $1,718.
   - Dissemination travel $900.
   - Indirect costs at 10% ($6,155). These include about $4,500 toward the program's share of space costs. The remaining facility cost of the program's space, roughly $4,000/year, is borne by Sandbox members.
2. **Other funds and in-kind support.**
   - Member-funded facility share.
   - Volunteer operating, mentoring and fabrication time.
   - Existing computers, monitors, server infrastructure and fabrication tools [■ inventory summary].
   - A separate ARRL Foundation application, *First Contact Atlanta*, for $3,000 of beginner lending kits and study guides. It has a distinct scope, with no item funded twice.
3. **Pilot demonstration:** [■ one-page summary, plots and reproduction note from the pre-application pilot].
4. **Letters of support:** [■ list].
5. **Prior work links:** sandboxatl.org; git.sandboxatl.org/sbx (MeshChat build pipeline and releases); sandboxatl.org/blog/meshchat; public calendar; opencollective.com/sandbox-atl.
6. **Key references** (full list in the research plan):
   - Baird & Sparks (2022), *Matter* 5:4170, on minimal self-driving labs.
   - MacLeod et al. (2020), *Science Advances* 6:eaaz8867.
   - O'Shea & Hoydis (2017), *IEEE TCCN* 3:563.
   - Saxena et al. (2019), NetAI '19, on bandit link adaptation.
   - Beel et al. (2025), arXiv:2502.14297, the critique motivating our conservative design.
   - NVIDIA Sionna Research Kit, *Agentic RF Lab*.
7. **Compliance and safeguarding summary.**
   - No paid control operators.
   - No encryption on amateur frequencies.
   - Club station process via a Club Station Call Sign Administrator.
   - RF-exposure evaluation; electrician verification.
   - Restricted-fund controls; conflict-of-interest policy with recusal on compensation.
   - Participant privacy; two-adult rule if minors attend.
