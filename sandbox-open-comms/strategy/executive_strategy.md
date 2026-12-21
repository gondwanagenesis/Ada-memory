# Executive Strategy: Sandbox Open Communications Lab

*Prepared 2026-12-20. Status: working recommendation pending the applicant inputs listed in `administration/missing_information_and_decision_log.md`.*

## 1. Bottom line

| Decision | Recommendation | Confidence |
|---|---|---|
| **Submission cycle** | **15 January 2027** (submit on the 14th). Austin decided this on 20 Dec, replacing my earlier April recommendation. Run it as a sprint (`administration/january_15_sprint_plan.md`) and state any item not ready as pending. | Decided |
| **ARDC request** | **$67,750 for 12 months**, the bottom-up "Recommended" scope, including the multi-channel research extension (see `budgets/ardc_budget.xlsx`). The $75,000 scope is held in reserve and should be used only if the "stretch conditions" in §4 are met before submission. | Medium–high |
| **Personnel structure** | Austin as part-time **Program Coordinator & Research Lead at $40/hr for 480 hours** ($19,200; ≈32% of the request with employer costs). Paid work is spread across instructors, a curriculum author, a station adviser and an **$8,550 delegated task-order pool**. The coordinator can draw on it only through a disclosed fallback rule: open call first, board approval, same rate, cap of 640 total hours (decisions D19, D20). | Decided |
| **Name** | **Sandbox Open Communications Lab** ("the Lab"). Avoid "Radio" in the name because Sandbox Radio, an internet music stream, already exists. | High |
| **ARDC category** | **Education**, explicitly mapped to ARDC's *Open Source Education* priority, with a bounded research component reported as R&D deliverables. | High |
| **ARRL Foundation** | **"First Contact Atlanta"**: $3,000 for beginner lending kits and study materials. Target the **June 1–30, 2027** cycle, or February if local fundraising and club support are documented by mid-February. | Medium |
| **Combined target** | ≈ **$70,750** in Year 1 grants, with a credible path to a Year 2 ARDC scale-up and replication proposal | — |
| **Single biggest blocker** | Proof of 501(c)(3) status for Technology Empowerment Lab, Inc., or a fiscal sponsor | — |

## 2. Why not $75,000 now?

The $75k preference was a sensible starting point, but the evidence gathered this week argues for a tighter first request.

1. **Precedent.** ARDC's ten makerspace or makerspace-based awards range from $10.9k to $88.7k, with a median of about $28k. Only two reached $50k or more:
   - Computer Deconstruction Laboratory ($88,678), which was mostly physical infrastructure;
   - Bellingham Makerspace ($62,785), which returned $45,378.

   Across all 2025–26 awards, only 13% were $75k or more, mostly universities and R&D projects (`research/ardc_grants_analysis.md`).
2. **Funding climate.** ARDC paid $8.0M in 2022 and $3.47M in 2025. Proposals reviewed rose from 198 (2024) to 268 (2025) to 346 (2026), and the 2025 median fell to $19,600.
3. **Paid program coordinator.** No community-education award page funds a program coordinator. The closest precedent is SCDC 2022, which paid a part-time instructor. A request in which half goes to one person, who is also the proposal's author and a newly licensed amateur, invites the hardest reviewer question. *Revised (D19):* the coordinator now takes about 32%, at $40/hr, with delegated work paid from a separate pool.
4. **Organizational scale.** Sandbox's recurring 2026 income was about $48.6k. A $75k grant would be 1.5× annual revenue for an organization about two years old with no grant history and unverified 501(c)(3) status. ARDC's design criterion asks whether the applicant has "the people, expertise, time, and organizational structure".
5. **Cost per participant.** ARDC reviewers scored "high cost per participant" lower (2026 GET report). At $75k for 60–80 learners the cost is about $1,000 per learner. The Recommended scope is still about $1,090 per distinct learner on a crude basis, so the application must count the station users, the open curriculum, the replicated bench and the datasets as outputs too (see the budget workbook's Summary sheet). Note that the $75,050 Full scope has *better* unit economics (≈ $940 per learner) because it adds workshops. It is held back for capacity and precedent reasons, not efficiency.
6. **ARDC's pilot-then-scale pattern.** Funding a pilot and then a larger follow-on is a recurring ARDC pattern (SETI $99k then $195k; JARL Kyoto $26.7k then $76.7k; NEST $29.9k, $39.9k, then $42.6k). A strong Year 1 with published results is the best route to a larger Year 2.

**When $75k becomes defensible ("stretch conditions").** All of the following must hold at submission:

- a 501(c)(3) determination letter;
- documented history of at least two prior Reticulum/networking workshops with attendance;
- signed commitments from at least two paid instructors and a licensed station adviser;
- at least one external replication or venue partner letter;
- landlord written permission for antennas;
- a completed pre-application pilot.

The extra $10k then buys distinct deliverables (second replication site, four more workshops, a 44Net networking module, 750 coordinator hours) rather than simply more salary.

## 3. Framing and narrative

**Core story (one sentence):** *Sandbox already has the community, the infrastructure skills and the first Reticulum materials; this grant turns those scattered pieces into a permanent, openly documented pathway from a first networking workshop to licensed amateur radio operation to original, reproducible communications experiments.*

The application rests on three pillars, presented as one progression rather than three projects:

| Stage | Component | What a participant does | ARDC goal |
|---|---|---|---|
| Discover | B. Decentralized networking workshops | Builds and configures a Reticulum node; learns networking, antennas and RF basics | Learning |
| Operate | A. Community amateur radio station | Supervised operating sessions, digital modes, licensing pathway | Doing |
| Investigate | C. Open Experimental Communications Bench | Runs, reproduces and extends controlled SDR experiments; contributes data and code | Experimenting |

**What makes this distinctive (the "something special" criterion):**

1. **A new on-ramp.** It reaches programmers, sysadmins and makers who come to radio through networking and software, which matches ARDC's priority example: "Open Source curriculum: incorporating amateur radio into computer networking and computer programming".
2. **Reticulum is unfunded territory at ARDC.** No ARDC award mentions it. Sandbox has a running Reticulum presence and a maintained MeshChat build pipeline.
3. **An affordable, reproducible "self-driving" communications lab.** It starts with a cabled SDR bench, then extends to near-field magnetic, optical and acoustic channels between two separately instrumented nodes. The AI controls distance and orientation itself, is tested on whether it can rediscover known channel laws and reject planted artifacts, and runs a pre-registered protocol for anything unexpected (`research/multi_channel_extension.md`). It is published with bill of materials, code and datasets, and independently rebuilt at a second site.
4. **Hacker-culture rigor.** Sandbox self-hosts its own forge, CI and servers, and pins CI actions to commit hashes. The open-publication habit already exists.

**What to avoid:**

- startup-pitch language and "revolutionary AI" claims;
- describing MeshChat packaging as development;
- presenting the research bench as autonomous discovery of new physics;
- any suggestion that encrypted Reticulum traffic will cross amateur frequencies;
- conflating Sandbox Radio (music stream) with amateur radio.

## 4. Competitive position

**Strengths**

- Real, verifiable infrastructure competence: Forgejo, CI runners, a server rack, 13 automated MeshChat releases.
- A growing paying membership: monthly online contributors rose from about 23 to 40–46 over 2025–26. That is community support in ARDC's terms.
- A weekly public open house and a dense, recurring technical calendar (sysop meetups, security clinics, repair days, OWASP and ATL2600 partnerships) to recruit from.
- Strong fit with two ARDC priority areas (Open Source Education; R&D on low-cost SDR and modulation) and the "makerspace new audiences" criterion.
- In-house fabrication (CNC, 3D printing) for furniture, enclosures and kits, which lowers cost.
- Atlanta has strong partners nearby: Georgia Tech ARC (W4AQL), Atlanta Radio Club (a 501(c)(3)), a free VE team, Freeside and Decatur Makers.

**Weaknesses (and the fix for each)**

| Weakness | Fix before submission |
|---|---|
| 501(c)(3) status unverified | Obtain the determination letter; otherwise ask ARDC about pending status, or secure a fiscal sponsor |
| No public record of the Reticulum or PCB workshops | Assemble the evidence pack: dates, attendance, sign-ins, photos, slides |
| Program lead will be newly licensed (Jan 2027) | Recruit a named experienced Extra/General-class adviser; describe Austin's role as program and research management, not operating expertise |
| Bus factor of one on the MeshChat pipeline | Add a second maintainer, a LICENSE file and corrected README before submission |
| Third floor, not wheelchair accessible | Run intro workshops at an accessible venue (library or partner); remote station access from that venue |
| Unknown antenna and rooftop rights | Written landlord permission or a documented portable/indoor alternative |
| Operating deficit and falling reserves | Keep the facility charge proportional (inside indirect costs); show the membership growth trend; make no claim that the grant cures operations |
| Personnel share | Tie hours to deliverables; independent board approval; recusal; timesheets |

## 5. Critical path (next 15 weeks)

| By | Action | Owner |
|---|---|---|
| 23 Dec | Treasurer/board confirm 501(c)(3) status (letter or Form 1023 receipt) | Board / treasurer |
| 23 Dec | Applicant authorizes sending the ARDC pre-application inquiry (draft in `outreach/`) | Austin, then board |
| 31 Dec | Evidence pack for past workshops; physical equipment inventory | Austin + members |
| 10 Jan | Austin sits Technician and General exams (Atlanta VE Team, PDK, 10 Jan 2027) | Austin |
| 8 Jan | **Go/no-go decision for 15 January** (§6) | Austin + board |
| 31 Jan | Membership rough consensus on the initiative and its permanent space designation; board resolution on the application and the independent compensation decision | Members / board |
| 15 Feb | Landlord letter; recruit adviser and instructors; outreach to GT ARC, ARC, library and makerspaces | Austin + outreach lead |
| 1 Mar | Pre-application pilot complete and independently reproduced | Austin + research collaborator |
| 15 Mar | Final budget quotes; letters of support collected; reviewer simulation rerun | Austin + treasurer |
| 14 Jan | **Submit to ARDC** (sprint plan supersedes the dates above) | Authorized officer |
| Feb or Jun | ARRL Foundation submission (First Contact Atlanta) | Outreach lead + treasurer |

## 6. Go/no-go criteria for 15 January 2027

Submit on 15 January only if **all** of the following are true on 8 January:

1. A 501(c)(3) determination letter is in hand, or ARDC has confirmed in writing that it will accept the application with recognition pending (or a fiscal-sponsor agreement is signed).
2. The board has authorized the application and approved the coordinator's compensation without Austin's participation.
3. Records exist for at least one prior networking workshop (date, attendance, materials).
4. A physical equipment inventory is complete.
5. A licensed station adviser has agreed in writing.
6. There is written landlord permission for antennas, or the portable/indoor station plan is adopted as the base case.

*Superseded on 20 Dec: Austin chose 15 January. These criteria become the "must have" list in the sprint plan; items that fail are disclosed as pending rather than delaying submission.* My original advice was that if any criterion failed, January–March should be used to close the gaps. **Do not sacrifice quality for the earlier date.** The cost of waiting is about two and a half months of start date, so a mid-August rather than early-June 2027 start.

## 7. What the money buys (Recommended, $67,750)

| Bucket | Amount | Share |
|---|---:|---:|
| Program Coordinator & Research Lead (480 h at $40 = $19,200) plus employer costs ($2,487) | $21,687 | 32.0% |
| Instructors (12 workshops × 2 at $300) and curriculum authoring (60 h at $40) | $9,600 | 14.2% |
| Delegated task-order pool: research software engineering, station technician, outreach/access coordination, fabrication lead, evaluation assistant (245 h at $30–40) | $8,550 | 12.6% |
| Station technical adviser stipend | $1,200 | 1.8% |
| Licensed electrician (station bonding and grounding) | $800 | 1.2% |
| Amateur radio station equipment and safety (incl. tax and shipping) | $5,416 | 8.0% |
| Networking education hardware and teaching tools | $4,543 | 6.7% |
| Experimental lab (2 replicable RF benches, shared instruments, 2-node multi-channel extension) | $5,723 | 8.4% |
| Workbenches, storage, cable management, ESD | $1,416 | 2.1% |
| Outreach, accessible venue, FCC license-fee reimbursement, media kit | $1,718 | 2.5% |
| Dissemination travel | $900 | 1.3% |
| Indirect costs at 10% of direct (≈ $4,500 facility share, bookkeeping/payroll, insurance increment, bank fees, contingency) | $6,155 | 9.1% |
| **Total (rounded up to the nearest $50)** | **$67,750** | |

**Alternative scopes in the same workbook:**

- **Foundation: $45,650.** 10 workshops; portable-first station; one RF bench; 360 coordinator hours; small pool.
- **Full: $75,050.** 16 workshops including a 44Net module; curriculum replication at a second site; 500 coordinator hours; larger pool.
