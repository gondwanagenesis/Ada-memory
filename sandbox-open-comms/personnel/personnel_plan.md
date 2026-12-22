# Personnel Plan

*Status: proposed structure, revised 2026-12-21 (decision D19). No person named here has committed to anything unless marked "confirmed". Paid positions depend on funding and board approval.*

## 1. Design principles

1. **The program must not depend on one person.** Every critical function has a primary and a backup holder (§5).
2. **Pay can be spread across the people doing the work.** The coordinator leads, and can hire additional coordinators and helpers, or take on more himself, within the flexible staffing line (§4).
3. **Pay for work volunteers cannot reliably sustain:** program management, curriculum authoring, scheduled instruction, research analysis and software engineering. Mentoring, open-house hosting and operating stay volunteer-led.
4. **Pay never buys amateur radio operation.** No paid person acts as control operator of an amateur station during paid time (47 CFR 97.113(a)(3); see `project/compliance_and_safeguarding.md`).
5. **Independent oversight, kept simple.** The board sets rates once, with the coordinator recused. The treasurer approves payments.

## 2. Who is paid, and how much (Recommended scope v1.2, $65,650)

| Role | Basis | Amount | Status |
|---|---|---:|---|
| **Program Coordinator & Research Lead** (Austin) | W-2, 480 h × $40 (≈ 9 h/week) | $19,200 wages + $2,487 employer costs | Proposed |
| **Lead workshop instructors** | 1099, 12 sessions × $300 | $3,600 | To recruit |
| **Assistant instructors** (train to lead) | 1099, 12 sessions × $150 | $1,800 | To recruit |
| **Independent replicator** | 1099 honorarium | $500 | To recruit |
| **License-class instructor** | 1099, 8 sessions × $300 (2 Technician cohorts × 4) | $2,400 | To recruit (ideally an experienced ham or VE) |
| **Curriculum author** (lead networking instructor) | 1099, 60 h × $40 | $2,400 | To recruit (natural candidate: the member who wrote the Reticulum tutorial and maintains the MeshChat pipeline) |
| **Station technical adviser** (General/Extra) | 1099 stipend; advising, **not** operating | $1,200 | To recruit (ARC or GT ARC) |
| **Technical contributors, hourly by task** (§4) | 1099 task orders at $30–40/h | $4,250 | Assigned during the grant |
| **Total personnel** | | **$37,837** | |

- **Austin's share:** about **33%** of the request including employer costs at base hours. The ceiling, with all flexible staffing hours, is about 40%.
- **Others' share:** about $16,600 goes to roughly 6–10 other paid contributors, in addition to the volunteers.

Volunteer roles stay unpaid:

- control operators (at least 3);
- research replicator (with bench hardware provided);
- open-house hosts.

## 3. Coordinator workload (480 hours)

| Work package | Hours | Deliverables |
|---|---:|---|
| WP1 Program management, finance liaison, ARDC reporting, task-order management | 90 | Work plan; monthly status notes; task orders issued and closed; interim and final reports |
| WP2 Station and lab build-out coordination, procurement, safety | 45 | Purchase orders and inventory register; installation checklist signed by adviser |
| WP3 Research design, experiments and analysis (software engineering delegated) | 140 | Pre-registration; experiment protocols; analysis; datasets; technical report |
| WP4 Curriculum coordination, instructor support, two advanced workshops | 70 | 12-workshop calendar; instructor briefs; advanced labs delivered |
| WP5 Documentation and open-source publication | 40 | Repositories with licenses; replication guide; Zenodo deposits |
| WP6 Partnerships, replication, evaluation design | 55 | Partner letters and MOUs; replication arranged; evaluation instruments |
| WP7 Sustainability and handover | 40 | Maintainer roster; operations manual; Year 2 plan |
| **Total** | **480** | |

**Rate: $40/h.** This is near the BLS May 2025 median for social and community service managers ($38.65 national, $37.92 Atlanta). It is below project management specialists ($49.19 national, $49.71 Atlanta), so it reads as a modest nonprofit rate for a role that combines program leadership and research design.

## 4. Flexible staffing: additional coordinators and technical help ($4,250)

**Purpose.** Lets the coordinator hand defined work to people with the right skills or time, so delivery does not bottleneck on one person.

| Task area | Planned hours | Rate | Amount | Typical deliverables |
|---|---:|---:|---:|---|
| Research software engineering | 40 | $40 | $1,600 | Bench automation, channel drivers, attenuator control, CI tests, data schema |
| Station installation and documentation technician | 20 | $35 | $700 | Cable runs, connectors, station manual, wiring diagrams (under adviser and electrician supervision) |
| Outreach and access coordination | 40 | $30 | $1,200 | Venue bookings, recruitment campaigns, accessibility logistics, partner liaison |
| Evaluation and data assistant | 25 | $30 | $750 | Sign-in records, follow-up surveys, consented ULS license checks, metrics tables |
| **Total** | **125** | | **$4,250** | |

Fabrication (workbenches, stage, enclosures) is volunteer work by the Fabrication Initiative and is valued in kind (decision D21).

### How it works (light touch, decision D25)

See `administration/light_touch_financial_procedures.md`.

- **Planning estimates.** These hours are planning estimates. The coordinator may hire additional coordinators, instructors or helpers, reassign hours between roles and people, or take hours himself, at the board-approved rates, without further board votes.
- **Ceiling.** The coordinator's pay ceiling is base hours plus this line (about 575 hours in total). The ceiling is stated in the application, so ARDC pre-approves it.
- **Payment.** Contractors sign one standard one-page agreement, provide a W-9 and invoice by email. If the coordinator takes the hours himself, they go through payroll, and the employer taxes come out of this line.
- **Approval and notice.** The treasurer approves payments, including the coordinator's. The board is told only about hires of board members or of the coordinator's relatives.

## 5. Continuity matrix (bus factor ≥ 2)

| Function | Primary | Backup | What makes handover possible |
|---|---|---|---|
| Program management and reporting | Coordinator | Treasurer + lead instructor | Work plan, task-order log, reporting templates |
| Station trustee and licensing | Austin (once General is issued, if appointed by the club) | Station adviser | Station operations manual, logs |
| Workshops | Lead instructor | Instructor pool | Open curriculum repository with instructor notes |
| MeshChat / Reticulum builds | Current maintainer | Second maintainer (to recruit) | Workflow README, runner docs |
| Research bench | Coordinator | Research software engineer (pool) + replicator | Replication guide, scripted setup, CI tests |
| Finances | Treasurer | Second board officer | Restricted-fund and task-order procedures |

## 6. Oversight and conflict of interest

- **Board resolution** approving:
  - the application;
  - the coordinator's rate and hours (Austin recused, recusal minuted);
  - the instructor and task-order rate schedules;
  - the task-order approval thresholds;
  - the adviser stipend.
- **Written conflict-of-interest policy**, with annual disclosures. The IRS sample policy in the Form 1023 instructions is a suitable base.
- **Hours.** Simple hours log (date, hours, one line), as wage law requires for hourly employees. Contractors invoice by email. The treasurer approves.
- **Reasonable-compensation file.** Keep the BLS comparison, the board minutes, the task-order log and the timesheets together.

## 7. Is paying the coordinator normal at ARDC? (evidence, checked 2026-12-20)

- **No published rates.** ARDC's public award pages show amounts but not budgets. None of the six example proposals or budgets it publishes shows an hourly rate, and four of those budgets are equipment-only.
- **Personnel is explicitly allowed.** ARDC's instructions list salaries and benefits with time estimates, and advise hiring professionals where volunteers lack experience.
- **Who ARDC has paid:** open-source developers (OpenWebRX, FreeDV, MMDVM, GNU Radio contractors); university researchers (Cal Poly's $51,945 award supports the PI and graduate students; PhD studentships at Mines and Leeds); and one community-education instructor (SCDC 2022, a part-time instructor, in a $36,048 award).
- **What is unusual here** was the concentration: the applicant as the main paid person, at a young makerspace. The revision lowers the rate to $40/h and cuts hours to 480. It spreads paid work across instructors, a curriculum author, an adviser and a delegated task-order pool. The coordinator's share falls from about 44% to about 32%.

## 8. Austin: what can and cannot be claimed today

| Claim | Status |
|---|---|
| Background in scientific research, genetics, biotechnology development, experimental methodology, electronics | **Applicant-stated.** Hold until the CV arrives, then write specific, checkable sentences. |
| Amateur radio license | **None yet.** Exams planned late December and January. Record the class and call sign only after the grant appears in ULS. |
| Operating experience | Do not claim any. The station adviser supplies operating depth. |
| Prior grants or project leadership | Unknown (RFI B6). |
