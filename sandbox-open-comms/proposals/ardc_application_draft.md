# ARDC Grant Application: Draft v1.0

**Status: draft for internal review and for ARDC staff feedback. Not submitted.** Fields follow the published ARDC application questions as shown in ARDC's example proposals. Re-check field names in the live grants.ardc.net form, which requires login. **[■ …]** marks applicant facts still needed; resolve or delete every one before submission. Changes since v0.9 are explained in `strategy/expert_revision_memo.md`.

---

## Summary fields

| Field | Entry |
|---|---|
| **Project title** | Mesh to Ham to Lab: An Open On-Ramp to Amateur Radio for Atlanta's Technologists |
| **Organization** | Technology Empowerment Lab, Inc. (Sandbox Atlanta), EIN 99-1522721, 483 Moreland Ave NE, 3rd floor, Atlanta, GA 30307 |
| **Tax status** | [■ 501(c)(3) public charity, determination dated ___ / Form 1023 pending since ___ (award may be conditional) / fiscal sponsor: ___] |
| **Category** | Education (with research deliverables) |
| **Priority area** | Open Source Education |
| **Amount requested** | **$68,800** |
| **Duration** | 12 months |
| **Contacts** | [■ Austin full name, call sign], Program Coordinator & Research Lead; [■ board officer], authorized signatory |

**Short summary.** Sandbox, a member-run hackerspace in Atlanta, already attracts programmers, sysadmins and makers who run mesh networks and servers but have never touched amateur radio. This 12-month project turns that audience into new licensed operators and experimenters. It has four parts:

- a free, openly licensed 12-workshop curriculum, running from Reticulum and LoRa mesh nodes to antennas, IP networking with 44Net, and Part 97;
- two Technician license cohorts that end in on-site exam sessions;
- a community HF/VHF/UHF station run by licensed volunteers;
- a low-cost, openly published "self-driving" experiment bench, where software designs and runs communication experiments and a second copy is built independently to test reproducibility.

Targets: about 60 distinct learners, at least 15 new licenses, 12 open modules and 3 open datasets.

---

## 1. Who is your organization, and what is its mission?

Sandbox is a member-run hackerspace on the third floor of the Hartz building in Little Five Points, Atlanta. It opened in late 2024 and describes itself as "a hackerspace for anyone and everyone… to create, research, teach, learn, collaborate." Technology Empowerment Lab, Inc., a Georgia nonprofit, holds the lease and the finances; its board sets policy and signs agreements. Day-to-day work runs through member-led "initiatives" with earmarked funds, and this project would be one of them.

**What we already do.** Sandbox is open to the public **every Friday at 6 PM**. In 2026 its public calendar listed **about 30 one-off technical workshops, clinics and meetups**, plus **about 20 biweekly sysop meetups** on self-hosting and network infrastructure. These include:

- monthly digital-security clinics;
- repair days with soldering;
- Linux, 3D-printing and live-coding workshops;
- capture-the-flag events with OWASP Atlanta;
- monthly ATL2600 meetups;
- a beginner soldering workshop hosted by Atlanta Women in Cyber;
- CounterSpy, a two-day security conference, in April 2025.

[■ If documented: "Members have taught ___ Reticulum / mesh-networking workshops since ___, for ___ participants." / circuit-board workshop attendance.]

**Who sustains it.** Sandbox is community-funded. Monthly contributors on Open Collective grew from about 23 in early 2025 to 40–46 in late 2026. Dues are $80/month, or $40 at the low-income rate, which nearly half of 2026 dues payments used. The finances are public.

**Technical capacity.** Members run their own infrastructure:

- a Forgejo code forge with continuous-integration runners;
- a server rack, Nextcloud and a wiki;
- a public Reticulum (Nomad Network) node;
- an automated build pipeline that, since June 2026, has published **13 Linux releases of the open-source Reticulum MeshChat client**, keeping it current with new Reticulum versions (about 300 downloads).

Sandbox also published a beginner tutorial, *Using Reticulum with MeshChat*.

## 2. Why do you want to do this project?

**The opportunity.** The people best placed to push digital amateur radio forward are often outside it: software developers, network engineers, security researchers and makers. Many already come to Sandbox, and many already run mesh networks, LoRa devices and Linux servers. What they lack is a bridge. Nobody shows them that amateur radio offers far more spectrum, range and room for experiment than unlicensed bands. Nobody explains why the encrypted mesh tools they use, such as Reticulum, belong on unlicensed links and not ham bands, or how to get licensed and on the air.

**The gap for experimenters.** "Self-driving" laboratories, where software proposes an experiment, runs it and learns from the result, have changed chemistry and materials science. In communications they remain mostly inside well-funded labs; the best-known agentic radio testbed needs roughly $8,000–10,000 or more of 5G hardware. There is no low-cost, openly documented version that amateurs, clubs and classrooms can build.

**What the grant changes.** Sandbox has the audience, the infrastructure skills and the start of a curriculum. It lacks four things:

- a station;
- a structured licensing pathway;
- instruction that does not depend on one volunteer's spare evenings;
- the equipment to build an open experimental platform.

ARDC funds would provide exactly these. They would not pay Sandbox's general operating costs, which members' dues and a sublease cover. The 10% indirect rate includes only a proportional share of the space the program uses.

**People reached.**

| Group | Number |
|---|---|
| Distinct workshop and license-class learners | About 60, of whom 20 or more attend three or more sessions |
| Distinct people operating under supervision at the station | 25 or more |
| Open-house visitors seeing live station and bench demonstrations | Weekly |
| Other makerspaces, clubs and classrooms | Can reuse the open curriculum, bench designs and datasets |

All activities are free. At least three workshops and one license cohort are held at an accessible venue.

## 3. What is your project plan?

### 3.1 The pathway, with Year 1 targets

| Step | Activity | Target |
|---|---|---|
| Discover | 12 hands-on workshops (116 places) | ≥ 85 attendances; 55–70 distinct learners |
| Build | Learners build or configure a LoRa / Reticulum node | ≥ 40 nodes |
| License | 2 Technician cohorts with on-site VE exam sessions | ≥ 30 referrals, ≥ 22 exam attempts, **≥ 15 new licenses** (verified in FCC ULS with consent) |
| Operate | Supervised operating sessions twice a month | ≥ 18 sessions; ≥ 25 distinct operators |
| Investigate | Advanced bench labs; open datasets | ≥ 8 advanced-lab completers; ≥ 3 datasets |
| Lead | Graduates become co-instructors or volunteer control operators | ≥ 2 instructors; ≥ 3 control operators |

### 3.2 Component A: open curriculum and license cohorts

**Workshops.** Each workshop is three hours long, with 10 seats (8 for lab sessions) and two instructors, and is free. First-time builders keep their node. The sessions are:

1. Networks without the Internet: Reticulum fundamentals
2. Build a LoRa node
3. Electronics and soldering
4. Antennas and RF measurement
5. Linux gateways, IP networking and **44Net**
6. A community mesh, measured
7. From mesh to ham: Part 97 essentials
8. Digital modes on the air (supervised)
9. Contributing to open source
10. License study jam
11. Advanced lab I: SDR fundamentals on the bench
12. Advanced lab II: automated experimentation

**44Net.** In session 5, participants connect a Raspberry Pi gateway to ARDC's 44Net through 44Net Connect and learn how IP networking and amateur radio fit together.

**Regulatory line.** Encrypted Reticulum traffic stays on wired, Wi-Fi and unlicensed (Part 15) LoRa links. On-air work uses open, documented modes (FT8, APRS, AX.25 packet and voice), with station identification and a licensed control operator. Session 7 teaches *why*: 47 CFR 97.113(a)(4).

**License cohorts.** Two cohorts of about 12 people each follow a four-session Technician course using the 2026–2030 question pool, practice exams and borrowed study manuals; the manuals are requested separately from the ARRL Foundation. Each cohort ends with an exam session held at the venue by an accredited VE team [■ confirm team]. The FCC's $35 application fee and any remote-exam fee are reimbursed.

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

**Operation.** Volunteer control operators run supervised public sessions twice a month from month 3. In month 1, a dedicated club with at least four members applies for a club call sign through a Club Station Call Sign Administrator. **No grant-paid person acts as control operator during paid time.**

### 3.4 Component C: Open Experimental Communications Bench

**Phase A, the core deliverable (months 1–8).**

- **Hardware.** Two ADALM-Pluto software-defined radios, linked through at least 60 dB of fixed attenuation and a programmable step attenuator, with an independent RTL-SDR monitor. Nothing radiates. Parts cost about $880 per bench.
- **Method.** Software proposes link settings (modulation, coding rate, symbol rate, frame length and transmit power), runs them, and measures errors and throughput. It then chooses the next experiment using Bayesian optimization or a bandit method.
- **RQ1.** How many measured trials does closed-loop search need to reach 95% of the best achievable throughput? It is compared with random search, a conventional fixed adaptive-modulation table and an exhaustive sweep, with Shannon and finite-blocklength bounds as reference ceilings.
- **RQ2.** Does a second bench, built independently from our documentation by someone outside the core team, reproduce the curves and rankings within pre-stated tolerances?

**Phase B, a contained extension (months 6–12).**

- **Hardware.** Two separately powered, GPS-time-stamped nodes, built around Red Pitaya measurement boards at about $1,200 each, add near-field magnetic, optical and acoustic channels. A motorized stage built in-house lets the system change distance and orientation itself.
- **RQ4.** Can the system rediscover known physical channel laws from its own experiments? Can it also catch measurement artifacts planted secretly by a second person, without raising false alarms on clean runs? A system that might one day find something unexpected must first be shown to rediscover what is known and to not fool itself.
- **Exploratory.** Do combined channels outperform the best single channel chosen by an expert? An optional arm compares a language-model experiment proposer with Bayesian optimization at an equal trial budget.

**Why several physical channels belong in an amateur radio project.** Amateur allocations include:

- low frequencies (2200 m and 630 m), where magnetic induction dominates at short range;
- frequencies above 275 GHz, where amateurs experiment with optical links [■ verify 47 CFR 97.301 wording].

Acoustic links are a cheap teaching analogue. They are also a classic source of artifacts that an automated system must learn to recognize.

**Rigor.**

- Hypotheses, metrics and sample sizes are pre-registered on Zenodo.
- Negative results are published.
- Any apparent deviation from established physics goes through a published replication-and-control protocol before being called anything but an artifact: repetition, hardware swap, battery isolation, channel blocking, blinding and external review.

**Boundaries.**

- Phase A is conducted only, behind a physical transmit-enable switch held by a licensed supervisor.
- Phase B uses low-level Part 15 signals and lasers of Class 2 or lower.
- The bench has no link to the community station.
- There are no interception, jamming or encryption experiments.
- Reticulum is not used in the bench or its datasets.

**Roadmap.** Year 1 produces Bench v1.0, three datasets, a replication result and two teaching labs. A later proposal, decided on Year 1 results, could build a multi-site replication network across Atlanta makerspaces and add on-air experiments under amateur rules.

**Why it matters to amateurs.**

- Experimenters get a reproducible, low-cost way to test modes and settings against theory before going on the air.
- The project produces openly licensed datasets captured on real hardware; common public RF datasets carry known errata and non-commercial licenses.
- It provides measurement infrastructure that complements ARDC-funded learned-waveform work such as FreeDV's RADE.

### 3.5 Schedule and milestones

| Months | Work | Milestone |
|---|---|---|
| 1–2 | Restricted ledger; payroll; procurement; volunteer-built workbenches; station installation; bench A characterized; calendar published | **MS1:** station passes the adviser's checklist; bench calibration published; calendar public |
| 3–5 | Workshops 1–5; license cohort 1 and its exam session; operating sessions begin; modules 1–5 | **MS2:** ≥ 5 workshops; first exam session held; ≥ 4 operating sessions; Dataset 1 (DOI) |
| 6–8 | Workshops 6–9; optimizer experiments; pre-registration; Phase B nodes built; bench B to the replicator; interim report | **MS3:** ≥ 9 workshops; Dataset 2; replication date fixed |
| 9–10 | Advanced labs; license cohort 2 and its exam session; replication run; Bench v1.0 | **MS4:** v1.0 tagged; replication results; progress toward ≥ 15 licenses reported |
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

Sandbox's board has committed **$1,000 of member funds** to consumables and kit replacement in the year after the grant [■ insert resolution date once adopted].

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
- Sandbox's space has no elevator. Three workshops and one license cohort meet at an accessible venue, with a mobile kit cart and supervised remote access to the station.

**Volunteer growth.** Graduates co-teach, then lead. Licensed graduates join the control-operator roster.

**Sharing results.**

- Curriculum, code, hardware designs and data are published on Sandbox's public Forgejo with a mirror, and archived on Zenodo.
- A technical report.
- Talks at an Atlanta Radio Club meeting, the Georgia Tech club and a regional hamfest.
- Photos and video for ARDC's channels, using ARDC's photo release form for anyone under 18.

## 5. How does your project align with ARDC's mission and granting goals?

- **Learning.** A 12-module open curriculum and two license cohorts bring a new audience into amateur radio. This matches ARDC's Open Source Education priority almost word for word: "incorporating amateur radio into computer networking and computer programming, ideally integrating the utilization of 44Net address space". It is also a "scalable, hands-on project to help… maker organizations engage their communities."
- **Experimenting.** An open bench costing under $1,000 per copy, with pre-registered research questions and an independent replication. It connects to ARDC's R&D interest in low-cost, hackable SDR and improved link performance.
- **Doing.** A community station where newcomers operate digital modes on HF and VHF/UHF under supervision.
- **Vision.** The project is open source, reproducible by other maker communities, avoids gatekeeper technology and is unlikely to be funded elsewhere.
- **New audiences.** Makers, software and security communities, and younger technologists new to amateur radio.
- **Geography.** On a name screen of ARDC's 2019–2026 award list, no recipient or project title names Georgia or Atlanta.

## 6. Who will carry out your project?

- **[■ Austin full name, call sign], Program Coordinator & Research Lead.** Part-time, 480 hours at $40/hour, with the rate set by the board without his participation. Responsible for project management, research design and analysis, procurement, instructor coordination, documentation and reporting. [■ 2–3 factual sentences: degrees, research roles, instrumentation and experimental-methods experience.]
- **[■ Name, call sign], Station Manager (volunteer).** [■ License class, years licensed.] Leads station operations and the control-operator roster.
- **[■ Name, call sign], Station Technical Adviser.** Paid a modest stipend for design review, grounding and RF-exposure review, and mentoring, never for operating.
- **[■ Name], Lead Networking Instructor and Curriculum Author.** [■ e.g., "maintains Sandbox's automated MeshChat build pipeline and wrote Sandbox's Reticulum tutorial."]
- **[■ Names], Instructors.** Paid per workshop or class session, two per workshop. [■ Experience.]
- **Technical contributors, hourly by task.** Defined tasks are assigned by written task order at $30–40/hour:
  - bench software engineering (100 h);
  - station installation and documentation (40 h);
  - outreach and accessibility coordination (50 h);
  - evaluation data (25 h).

  [■ Names, if known.]
- **[■ Name, affiliation], Independent replicator** (volunteer). Builds bench B from the documentation.
- **[■ Names, call signs], Volunteer control operators** (at least three).
- **[■ Name], Treasurer / Grant Administrator.**
- **Fabrication volunteers** from Sandbox's Fabrication Initiative. They build the workbenches, enclosures and motorized stage with Sandbox's CNC and 3D printers.

Paid work is spread across at least eight people, and the coordinator's base share is about a third of the budget. Operating, mentoring, fabrication and hosting stay volunteer-led.

## 7. How does your project fulfill ARDC's open access goal?

| Output | License | Home |
|---|---|---|
| Software (bench experiment manager, analysis, channel drivers, setup scripts) | MIT | Sandbox Forgejo, with a public mirror |
| Hardware designs (enclosures, coil formers, motorized stage, wiring) | CERN-OHL-S v2 | Same |
| Curriculum, report, photos, video | CC BY-SA 4.0 | Same, archived on Zenodo |
| Datasets, with schema and calibration files | CC BY 4.0 | Zenodo, with DOIs |

Pre-registrations are published before the main experiments, and negative results are published too. No participant data or credentials are published. Where AI tools assist with code or documentation, the repository says so, and a named human maintainer reviews every contribution.

## 8. Supporting information

### 8.1 Budget (attached spreadsheet): $68,800

| Line | Basis | Amount |
|---|---|---:|
| **Personnel, total** | | **$42,537** |
| Coordinator wages | 480 h at $40 | $19,200 |
| Coordinator employer costs | | $2,487 |
| Workshop instructors | 24 slots at $300 | $7,200 |
| License-class instructor | 8 sessions at $300 | $2,400 |
| Curriculum authoring | 60 h at $40 | $2,400 |
| Station adviser | Stipend | $1,200 |
| Technical contributors | 215 h at $30–40 | $7,650 |
| Licensed electrician | | $800 |
| Station equipment | | $5,416 |
| Networking teaching hardware | | $4,314 |
| Experimental bench (Phases A and B) | | $5,723 |
| Workbenches and storage materials | | $1,416 |
| Outreach and participant support | Incl. license and exam fee reimbursement | $2,018 |
| Local and regional dissemination | | $300 |
| Indirect costs | 10% of direct costs | $6,252 |

The indirect line includes about $4,500 toward the program's share of space; members bear the remainder, roughly $4,000 a year.

*Coordinator fallback, disclosed.* If a technical task finds no qualified contributor after a 14-day open call, the board, with the coordinator recused, may assign it to the coordinator. The work is paid at the same $40/hour as payroll hours and capped at 160 extra hours (640 total, a maximum share of about 42%). ARDC is told in advance of any such shift above 5% of the grant.

### 8.2 Other support

- **$1,000 cash commitment from Sandbox member funds** for post-grant consumables and kit replacement [■ resolution date].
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
