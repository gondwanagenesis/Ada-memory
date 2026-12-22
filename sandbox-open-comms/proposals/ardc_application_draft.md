# ARDC Grant Application: Draft v1.2

**Status: draft for internal review and for ARDC staff feedback. Not submitted.** Fields follow the published ARDC application questions as shown in ARDC's example proposals. Re-check field names in the live grants.ardc.net form, which requires login. **[■ …]** marks applicant facts still needed; resolve or delete every one before submission. v1.1 applies the expert panel's consensus corrections (`strategy/expert_panel/00_synthesis.md`). v1.2 integrates the Physical Channels Kit into the education pathway, and rebuilds the budget at $66,450. *Delete this status header before submission.*

---

## Summary fields

| Field | Entry |
|---|---|
| **Project title** | Mesh to Ham to Lab: An Open On-Ramp to Amateur Radio for Atlanta's Technologists |
| **Organization** | Technology Empowerment Lab, Inc. (Sandbox Atlanta), EIN 99-1522721, 483 Moreland Ave NE, 3rd floor, Atlanta, GA 30307 |
| **Tax status** | [■ 501(c)(3) public charity, determination dated ___ / Form 1023 pending since ___ (award may be conditional) / fiscal sponsor: ___] |
| **Category** | Education (with research deliverables) |
| **Priority area** | Open Source Education |
| **Amount requested** | **$66,450** |
| **Duration** | 12 months |
| **Contacts** | [■ Austin full name, call sign], Program Coordinator & Research Lead; [■ board officer], authorized signatory |

**Short summary.** Sandbox, a member-run hackerspace in Atlanta, already attracts programmers, sysadmins and makers who run mesh networks and servers but have never touched amateur radio. This 12-month project turns that audience into new licensed operators and experimenters. It has four parts:

- a free, openly licensed 12-workshop curriculum. It runs from hearing real signals on day one, and seeing how information travels by radio, light, sound and magnetism, to mesh nodes, antennas, Part 97, on-air operating and 44Net;
- two Technician license cohorts that end in on-site exam sessions;
- a community HF/VHF/UHF station run by licensed volunteers;
- a low-cost, openly published experiment bench, where software designs and runs communication experiments, and a second copy is built independently to test reproducibility.

Targets: at least 50 distinct learners, at least 12 new licenses (stretch 15), 12 open modules and 3 open datasets.

---

## 1. Who is your organization, and what is its mission?

Sandbox is a member-run hackerspace on the third floor of the Hartz building in Little Five Points, Atlanta. It opened in late 2024 and describes itself as "a hackerspace for anyone and everyone… to create, research, teach, learn, collaborate." Technology Empowerment Lab, Inc., a Georgia nonprofit, holds the lease and the finances; its board sets policy and signs agreements. Day-to-day work runs through member-led "initiatives" with earmarked funds, and this project would be one of them.

**What we already do.** Sandbox is open to the public **every Friday at 6 PM**. In 2026 its public calendar listed **about 30 one-off technical workshops, clinics and meetups**, plus **about 20 biweekly sysop meetups** on self-hosting and network infrastructure. These include:

- monthly digital-security clinics;
- repair days with soldering (five in 2025, continuing in 2026);
- Linux, 3D-printing and live-coding workshops;
- capture-the-flag events with OWASP Atlanta;
- monthly ATL2600 meetups;
- a beginner soldering workshop hosted by Atlanta Women in Cyber;
- CounterSpy, a two-day security conference, in April 2025.

[■ If records exist: "Members have taught ___ mesh-networking workshops since ___, for ___ participants." Otherwise delete, and report the January pilot instead: "On __ January 2027, __ people attended a free pilot of workshop 1; __ were new to Sandbox; __ joined the license-class list. A survey of __ members and visitors found __ wanted a node-building session and __ wanted a license class."]

**Who sustains it.** Sandbox is community-funded. Monthly contributors on Open Collective grew from about 23 in early 2025 to 40–46 in late 2026. Dues are $80/month, or $40 at the low-income rate, which nearly half of 2026 dues payments used. The finances are public.

**Technical capacity.** Members run their own infrastructure:

- a Forgejo code forge with continuous-integration runners;
- a server rack, Nextcloud and a wiki;
- a public Reticulum (Nomad Network) node;
- an automated build pipeline that, since June 2026, has published **13 Linux releases of the open-source Reticulum MeshChat client**, keeping it current with new Reticulum versions (about 300 downloads).

Sandbox also published a beginner tutorial, *Using Reticulum with MeshChat*.

[■ About 100 words in Austin's own voice: why he is doing this, what he has seen at Sandbox, and what he hopes participants will do. Then two or three sentences from the Station Manager. Reviewers want to hear the people, not polished prose.]

## 2. Why do you want to do this project?

**The opportunity.** The people best placed to push digital amateur radio forward are often outside it: software developers, network engineers, security researchers and makers. Sandbox's sysop meetups, about 20 in 2026, already draw people who run their own servers and networks. What they lack is a bridge. Few have seen what a license adds: more spectrum, HF range, and amateur networks such as AREDN, APRS and 44Net. Few know why encrypted tools such as Reticulum stay on unlicensed links, or how to get licensed and on the air.

**The gap for experimenters.** "Self-driving" laboratories, where software proposes an experiment, runs it and learns from the result, have changed chemistry and materials science. In communications they remain mostly inside well-funded labs; the best-known agentic radio testbed needs roughly $8,000–10,000 or more of 5G hardware. We found no maintained, openly documented low-cost version that amateurs, clubs and classrooms can build and check against an independent copy.

**What the grant changes.** Sandbox has the audience, the infrastructure skills and the start of a curriculum. It lacks four things:

- a station;
- a structured licensing pathway;
- instruction that does not depend on one volunteer's spare evenings;
- the equipment to build an open experimental platform.

ARDC funds would provide exactly these. They would not pay Sandbox's general operating costs. Those are carried by members' dues, a sublease and reserves, and the board is working to close a recurring gap (see the attached 2027–28 organizational budget [■]). The 10% indirect rate includes only the program's measured share of space, plus administration.

**People reached.**

| Group | Number |
|---|---|
| Distinct workshop and license-class learners | At least 50, of whom 15 or more attend three or more sessions |
| Distinct people operating under supervision at the station | 25 or more |
| Open-house and library visitors seeing live "Signals Lab" demonstrations (station, radio bench, Physical Channels Kit) | ≥ 100, counted separately |
| Other makerspaces, clubs and classrooms | Can reuse the open curriculum, bench designs and datasets |

All activities are free. At least three workshops and one license cohort are held at an accessible venue.

## 3. What is your project plan?

### 3.1 The pathway, with Year 1 targets

| Step | Activity | Target |
|---|---|---|
| Discover | 12 hands-on workshops (about 116 places, over-registered to allow for no-shows) | ≥ 85 attendances; ≥ 50 distinct learners, de-duplicated across all activities |
| Build | Learners build or configure a LoRa / Reticulum node | ≥ 30 nodes |
| License | 2 Technician cohorts with on-site VE exam sessions | ≥ 32 cohort enrollments, ≥ 16 exam attempts, **≥ 12 new licenses (stretch 15)**, verified in FCC ULS with consent; upgrades reported separately |
| Operate | Supervised operating sessions twice a month | ≥ 18 sessions; ≥ 25 distinct operators |
| Investigate | Advanced bench labs; open datasets | ≥ 8 advanced-lab completers; ≥ 3 datasets |
| Lead | Graduates become co-instructors or volunteer control operators | ≥ 2 instructors; ≥ 3 control operators |

### 3.2 Component A: open curriculum and license cohorts

**Workshops.** Each workshop is three hours long and free. It has 10 seats (8 for lab sessions), plus a lead and an assistant instructor. Builders keep their node after passing the build and antenna checks. The order is radio first:

1. **What's in the air?** Hear ADS-B, APRS, repeaters and FT8 on a receive-only SDR.
2. **How information travels.** Send a message by light, sound, magnetism and radio, and see why radio wins at a distance.
3. **Off-grid messaging.** Build a LoRa node running Reticulum.
4. **From mesh to ham.** Part 97, the license and the station; learners book their exam here, feeding license cohort 1.
5. **Antennas you can measure.** A 915 MHz antenna on the NanoVNA, plus basic soldering.
6. **Reticulum networks.** Transport, paths and a planted fault.
7. **On the air.** Supervised FT8, APRS and logging.
8. **A community mesh, measured.**
9. **Packet and APRS on a Pi** (Direwolf), with an open-source contribution.
10. **Your first 44Net tunnel.** Licensed learners pair with unlicensed ones.
11. **Advanced lab I.** The radio bench: noise, errors and theory.
12. **Advanced lab II.** Automated experiments: rediscover how a link weakens with distance, using the Physical Channels Kit.

Workshop 1 is repeated at the accessible venue, which makes 13 deliveries. A monthly volunteer study hall replaces a paid study session.

**44Net.** In session 10, participants connect a Raspberry Pi gateway to ARDC's 44Net through the club's 44Net Connect account, which requires a verified call sign. Licensed participants pair with unlicensed ones, and learn how IP networking and amateur radio fit together.

**Regulatory line.** Encrypted Reticulum traffic stays on wired, Wi-Fi and unlicensed Part 15 LoRa links. LoRa settings are checked against Part 15 limits: either 500 kHz bandwidth under §15.247, or low power under §15.249. On-air work uses open, documented modes (FT8, APRS, AX.25 packet and voice), with station identification and a licensed control operator. Workshop 4 teaches *why*: 47 CFR 97.113(a)(4).

**License cohorts.** Two cohorts of about 12 people each follow a four-session Technician course using the 2026–2030 question pool, practice exams and borrowed study manuals; the manuals are requested separately from the ARRL Foundation. Each cohort ends with an exam session held at the accessible venue by an independent, unpaid VE team [■ confirm team]. The Atlanta VE Team's free monthly session at PDK is the fallback. The FCC's $35 application fee and any remote-exam fee are reimbursed.

**Materials.** 12 modules under CC BY-SA 4.0, each with instructor notes, a bill of materials and a practical skills check, building on Sandbox's existing Reticulum tutorial.

### 3.3 Component B: community station

**Equipment:**

- HF/6 m 100 W transceiver (Icom IC-7300MK2 class);
- VHF/UHF mobile with APRS (Yaesu FTM-200DR class);
- separate 30 A power supplies;
- dual-band base antenna;
- multiband HF antenna or portable HF kit;
- LMR-400 feed lines with surge protection;
- sound-card interface for packet and Winlink;
- a small server for remote access with the open-source wfview.

**People.**

- **Station Manager (volunteer):** [■ Name, call sign], an experienced [■ Extra/General]-class operator, leads the station.
- **Technical adviser (paid):** [■ Name, call sign].
- [■ If agreed: "The station is co-hosted with the ___ Amateur Radio Club."]

**Safety.** A licensed electrician and the adviser verify bonding and grounding (NEC Article 810) and complete an RF-exposure evaluation before the first transmission.

**Antennas.** [■ Landlord status: rooftop permission granted ___ / requested ___. The portable base case is budgeted either way.]

**Operation.**

- Volunteer control operators run supervised public sessions twice a month from month 3.
- In month 1, a dedicated club with at least four members applies for a club call sign through a Club Station Call Sign Administrator.
- **The trustee is the volunteer Station Manager.** No grant-paid person is trustee or acts as control operator during paid time.
- Remote operation meets §97.213: an authenticated link, a tested 3-minute transmit shutdown, and the license and contact posted. A keyed power lockout prevents unlicensed use.
- RF exposure is evaluated for members and neighboring tenants before operation, and the plan includes common-mode chokes and a noise and RFI survey.

### 3.4 Component C: Open Experimental Communications Bench

**Phase A, the core deliverable (months 1–8).**

- **Hardware.** Two ADALM-Pluto software-defined radios, cabled through fixed attenuators, with calibrated analog noise injection set by a programmable step attenuator. An independent RTL-SDR monitor is added, and each radio sits in its own shielded enclosure. Nothing radiates. The RF chain costs about $880 per bench before tax.
- **Method.** Software proposes link settings (modulation, coding rate, symbol rate and frame length), runs them, and measures errors and throughput. It then chooses the next experiment using Bayesian optimization or a bandit method. The full table is measured once per condition, so search strategies can be compared fairly by replay and then confirmed with live runs. An existing open modem (liquid-dsp or GNU Radio packet blocks) is reused, not rewritten.
- **RQ1.** How much airtime does each strategy need before its recommended setting reaches ≥ 95% of the best measured goodput at ≤ 1% packet error? Conditions are set by calibrated carrier-to-noise ratio. Strategies compared: random search, a theory model with one-point calibration, a fixed table with outer-loop link adaptation, Thompson sampling, and Bayesian optimization with and without a theory prior. Shannon and finite-blocklength bounds are reference ceilings.
- **RQ2.** Does a second bench, built independently from our documentation by someone outside the core team, match the first within an equivalence margin set by a measured uncertainty budget? Checks include a radio swap between benches and a test–retest run.

**The Physical Channels Kit (months 6–12).**

- **Hardware.** Two portable, separately powered nodes (about $1,200 per node, built around a $470 Red Pitaya board) that send data by radio, near-field magnetism, light and sound. A member-built motorized stage lets the system change distance and orientation itself.
- **Uses.** The same kit serves four purposes:
  - the "How information travels" workshop;
  - open-house and library demonstrations;
  - advanced lab 12;
  - the bench's automated experiments, which include controlled comparisons across channels and open-ended exploration of how they can be combined.
- **RQ3.** Choosing its own measurements, can the system estimate known channel scaling laws more efficiently than a fixed sweep? At what sensitivity and false-alarm rate does it detect measurement artifacts planted secretly by a second person, using a pre-registered artifact library? A system that might one day find something unexpected must first be shown to rediscover what is known and to not fool itself.

**Why light, sound and magnetism belong in an amateur radio project.** Comparing physical carriers is the clearest way to teach *why* radio matters: bandwidth, noise, range and the trade-offs between them. Amateurs have long experimented with low-frequency magnetic links on the 2200 m and 630 m bands, and with optical links (light-beam communication, which is unlicensed and governed by laser safety). Acoustic links are a cheap teaching analogue. They are also a classic source of artifacts that an automated system must learn to recognize.

**Rigor.**

- Hypotheses, metrics and sample sizes are pre-registered on Zenodo.
- Negative results are published.
- Any apparent deviation from established physics goes through a published replication-and-control protocol before being called anything but an artifact: repetition, hardware swap, battery isolation, channel blocking, blinding and external review.

**Boundaries.**

- Phase A is a shielded, non-radiating fixture. Leakage is verified below the Part 15 §15.209 limits, and a hardware transmit interlock gates every campaign.
- Phase B uses low-level Part 15 signals: visible lasers of Class 2 or lower with measured output, Class 1 for any infrared. Coil voltages and ultrasound levels are capped in hardware.
- The bench has no link to the community station.
- There are no interception, jamming or encryption experiments.
- Reticulum is not used in the bench or its datasets.

**Roadmap.** Year 1 produces Bench v1.0, the Physical Channels Kit design, three datasets, a replication result and two teaching labs. A later proposal, decided on Year 1 results, could build a multi-site replication network across Atlanta makerspaces and add on-air experiments under amateur rules.

**Why it matters to amateurs.**

- Experimenters get a reproducible, low-cost way to test modes and settings against theory before going on the air.
- The project produces openly licensed datasets captured on real hardware; common public RF datasets carry known errata and non-commercial licenses.

### 3.5 Schedule and milestones

| Months | Work | Milestone |
|---|---|---|
| 1–2 | Restricted ledger; payroll; procurement; volunteer-built workbenches; station installation; bench A characterized; calendar published | **MS1:** station passes the adviser's checklist; bench calibration published; calendar public |
| 3–5 | Workshops 1–5; license cohort 1 and its exam session; operating sessions begin; modules 1–5 | **MS2:** ≥ 5 workshops; first exam session held; ≥ 4 operating sessions; Dataset 1 (DOI) |
| 6–8 | Workshops 6–9; optimizer experiments; pre-registration; Phase B nodes built; bench B to the replicator; interim report | **MS3:** ≥ 9 workshops; Dataset 2; replication date fixed |
| 9–10 | Advanced labs; license cohort 2 and its exam session; replication run; Bench v1.0 | **MS4:** v1.0 tagged; replication results; license funnel reported (target ≥ 12) |
| 11–12 | Evaluation; technical report; local talks; maintainer training; final report | **MS5:** all outputs public; ≥ 2 trained maintainers each for the station, bench and curriculum |

### 3.6 Measurement

Each target in §3.1 is defined and counted separately: places offered versus attendance; referrals versus exam attempts versus confirmed licenses (verified in ULS with consent). Interim and final reports will include what did not work.

### 3.7 Risks

| Risk | Mitigation |
|---|---|
| Antenna permission refused or delayed | Portable base case |
| Low attendance | Free sessions; partner channels; milestone reviews |
| Too few control operators | Station Manager plus radio-club partners |
| Research overclaiming or artifacts | Pre-registration, baselines, planted-artifact tests, external review |
| Key-person dependence | Documented work packages; backup trustee; two maintainers per function |
| SDR supply | Hardware-neutral software (SoapySDR) |

### 3.8 Sustainability

**After the grant.** The minimum program costs about $3,700 a year:

- monthly volunteer operating sessions;
- four workshops a year funded by donations and Sandbox's paid-event policy;
- kit fees at cost;
- open bench nights.

Sandbox's board [■ will vote on / adopted on ___] a **$1,000 board-designated Sustainment Fund** for consumables and kit replacement in the year after the grant.

Equipment stays communal and inventoried, with trained maintainers. All materials carry open licenses and DOIs.

## 4. Describe your outreach plan

**Recruitment.**

- Sandbox's weekly open house and social channels.
- Communities that already meet at Sandbox: OWASP Atlanta, ATL2600, Atlanta Women in Cyber and the sysop meetups.
- Georgia Tech student organizations, including the Georgia Tech Amateur Radio Club (W4AQL).
- The Atlanta Radio Club (W4DOC), for mentors and as graduates' next step.
- The Fulton County Library System, for accessible public sessions.
- Freeside and Decatur Makers.

[■ Insert each partner's confirmed commitment.]

**Access.**

- Everything is free, including kits, loaner laptops, study manuals (ARRL request), and license and exam fees.
- Sandbox's space has no elevator, so **every stage of the pathway is offered at [■ accessible venue]**: each entry workshop, the Part 97 session, a full license cohort with its exam, and remote operating sessions over a link tested by month 2.

**Volunteer growth.** Graduates co-teach, then lead. Licensed graduates join the control-operator roster.

**Sharing results.**

- Curriculum, code, hardware designs and data are published on Sandbox's public Forgejo with a mirror, and archived on Zenodo.
- A technical report.
- Talks at an Atlanta Radio Club meeting, the Georgia Tech club and a regional hamfest.
- Photos and video for ARDC's channels, using ARDC's photo release form for anyone under 18.

## 5. How does your project align with ARDC's mission and granting goals?

- **Learning.** A 12-module open curriculum and two license cohorts bring a new audience into amateur radio. This matches ARDC's Open Source Education priority almost word for word: "incorporating amateur radio into computer networking and computer programming, ideally integrating the utilization of 44Net address space". It is also a "scalable, hands-on project to help… maker organizations engage their communities."
- **Experimenting.** An open bench whose RF chain costs under $1,000, with pre-registered research questions and an independent replication. It connects to ARDC's R&D interest in low-cost, hackable SDR and improved link performance.
- **Doing.** A community station where newcomers operate digital modes on HF and VHF/UHF under supervision.
- **Vision.** The project is open source, reproducible by other maker communities, avoids gatekeeper technology and is unlikely to be funded elsewhere.
- **New audiences.** Makers, software and security communities, and younger technologists new to amateur radio.
- **Geography.** On a name screen of ARDC's 2019–2026 award list, no recipient or project title names Georgia or Atlanta.

## 6. Who will carry out your project?

- **[■ Austin full name, call sign], Program Coordinator & Research Lead.** Part-time, 480 hours at $40/hour, with the rate set by the board without his participation. Responsible for project management, research design and analysis, procurement, instructor coordination, documentation and reporting. [■ 2–3 factual sentences: degrees, research roles, instrumentation and experimental-methods experience.]
- **[■ Name, call sign], Station Manager (volunteer).** [■ License class, years licensed.] Leads station operations and the control-operator roster.
- **[■ Name, call sign], Station Technical Adviser.** Paid a modest stipend for design review, grounding and RF-exposure review, and mentoring, never for operating.
- **[■ Name], Lead Networking Instructor and Curriculum Author.** [■ e.g., "maintains Sandbox's automated MeshChat build pipeline and wrote Sandbox's Reticulum tutorial."]
- **[■ Names], Instructors.** A lead instructor and an assistant instructor per workshop; assistants train to lead. [■ Experience.]
- **Technical contributors, hourly by task.** Defined tasks are assigned by written task order at $30–40/hour:
  - bench software engineering (40 h);
  - station installation and documentation (20 h);
  - outreach and accessibility coordination (40 h);
  - evaluation data (25 h).

  [■ Names, if known.]
- **[■ Name, affiliation], Independent replicator** ($500 honorarium). Builds bench B from the documentation only, and reports defects.
- **[■ Names, call signs], Volunteer control operators** (at least three).
- **[■ Name], Treasurer / Grant Administrator.**
- **Fabrication volunteers** from Sandbox's Fabrication Initiative. They build the workbenches, enclosures and motorized stage with Sandbox's CNC and 3D printers.

Paid work is spread across six to ten people (to be named), and the coordinator's base share is about a third of the budget. Operating, mentoring, fabrication and hosting stay volunteer-led.

## 7. How does your project fulfill ARDC's open access goal?

| Output | License | Home |
|---|---|---|
| Software (bench experiment manager, analysis, channel drivers, setup scripts) | MIT | Sandbox Forgejo, with a public mirror |
| Hardware designs (enclosures, coil formers, motorized stage, wiring) | CERN-OHL-S v2 | Same |
| Curriculum, report, photos, video | CC BY-SA 4.0 | Same, archived on Zenodo |
| Datasets, with schema and calibration files | CC BY 4.0 | Zenodo, with DOIs |

Pre-registrations are published before the main experiments, and negative results are published too. No participant data or credentials are published. Where AI tools assist with code or documentation, the repository says so, and a named human maintainer reviews every contribution.

## 8. Supporting information

### 8.1 Budget (attached spreadsheet): $66,450

| Line | Basis | Amount |
|---|---|---:|
| **Personnel, total** | | **$38,287** |
| Coordinator wages | 480 h at $40 | $19,200 |
| Coordinator employer costs | | $2,487 |
| Lead instructors | 13 sessions at $300 | $3,900 |
| Assistant instructors | 13 sessions at $150 | $1,950 |
| License-class instructor | 8 sessions at $300 | $2,400 |
| Curriculum authoring | 60 h at $40 | $2,400 |
| Station adviser | Stipend | $1,200 |
| Independent replicator | Honorarium | $500 |
| Technical contributors | 125 h at $30–40 | $4,250 |
| Licensed electrician | Re-quote after site walk | $1,500 |
| Station equipment | Incl. RFI chokes, remote-safe grounding relay, keyed lockout, portable HF power; rooftop items bought only if the landlord approves | $5,906 |
| Networking and receive-only SDR teaching hardware | | $4,475 |
| Experimental radio bench | Two benches, noise injection, shielding, spare radio | $3,848 |
| Physical Channels Kit | Two nodes, stage, workshop group kits | $2,652 |
| Workbenches and storage materials | Volunteer labor | $1,416 |
| Outreach and participant support | Incl. license and exam fee reimbursement | $2,018 |
| Local and regional dissemination | | $300 |
| **Indirect costs** | 10% of direct | **$6,040** |

The indirect costs break down as:

- the program's dedicated-space share, $4,463;
- CPA review, the 990-EZ and payroll year-end, $1,000;
- an insurance increment, $450;
- bank fees, $50;
- contingency, about $85, which includes rounding.

Members bear the shared-use share of space, about $1,300 a year.

*Coordinator fallback, disclosed.* The treasurer posts each technical task publicly for 14 days. If no qualified contributor accepts, disinterested directors may assign it to the coordinator. It is paid through payroll at the lower of $40/hour or the posted task rate, with someone else accepting the deliverable. It is capped at 160 extra hours (640 total, a maximum share of about 42%). ARDC is told before any such shift exceeds $3,320 (5% of the grant), or the clause is pre-approved in the grant agreement.

### 8.2 Other support

- **$1,000 board-designated Sustainment Fund** for post-grant consumables and kit replacement [■ resolution date].
- Member-funded share of facility costs.
- Volunteer operating, mentoring and fabrication time, tracked and valued in kind.
- Existing computers, monitors, server infrastructure and fabrication tools [■ inventory summary].
- A separate ARRL Foundation request, *First Contact Atlanta* ($3,000 for lending kits and study manuals). Its scope is distinct, and no item is funded twice.

### 8.3 Attachments

- [■ Pilot one-pager, with plots and an independent reproduction note.]
- [■ Letters of support.]
- [■ One-page program diagram and timeline.]

### 8.4 Links

- sandboxatl.org
- git.sandboxatl.org/sbx (MeshChat build pipeline and releases)
- sandboxatl.org/blog/meshchat
- Sandbox's public calendar
- opencollective.com/sandbox-atl

### 8.5 Key references

- Baird & Sparks (2022), *Matter* 5:4170.
- MacLeod et al. (2020), *Science Advances* 6:eaaz8867.
- O'Shea & Hoydis (2017), *IEEE TCCN* 3:563.
- Saxena et al. (2019), NetAI '19.
- Beel et al. (2025), arXiv:2502.14297.
- NVIDIA Sionna Research Kit, *Agentic RF Lab*.

The full list is in the research plan.

### 8.6 Compliance

- No paid control operators.
- No encryption on amateur frequencies.
- Club call sign via a Club Station Call Sign Administrator.
- RF-exposure evaluation and electrician verification before any transmission.
- Restricted-fund and task-order controls; a conflict-of-interest policy with recusal.
- Participant privacy; a two-adult rule if minors attend.
