# Personnel Plan

*Status: proposed structure, revised 2026-12-21 (decision D19). No person named here has committed to anything unless marked "confirmed". Paid positions depend on funding and board approval.*

## 1. Design principles

1. **The program must not depend on one person.** Every critical function has a primary and a backup holder (§5).
2. **Pay is spread across the people doing the work.** The coordinator leads; defined technical, outreach and fabrication tasks are **delegated by task order** to other contributors from a separate pool. The coordinator may take pool work only under the disclosed fallback rule in §4.
3. **Pay for work volunteers cannot reliably sustain:** program management, curriculum authoring, scheduled instruction, research analysis and software engineering. Mentoring, open-house hosting and operating stay volunteer-led.
4. **Pay never buys amateur radio operation.** No paid person acts as control operator of an amateur station during paid time (47 CFR 97.113(a)(3); see `project/compliance_and_safeguarding.md`).
5. **Independent oversight of compensation.** The board approves rates with interested persons recused, minutes the decision, approves task orders above a threshold, and reviews timesheets quarterly.

## 2. Who is paid, and how much (Recommended scope v1.2, $66,450)

| Role | Basis | Amount | Status |
|---|---|---:|---|
| **Program Coordinator & Research Lead** (Austin) | W-2, 480 h × $40 (≈ 9 h/week) | $19,200 wages + $2,487 employer costs | Proposed |
| **Lead workshop instructors** | 1099, 13 sessions × $300 | $3,900 | To recruit |
| **Assistant instructors** (train to lead) | 1099, 13 sessions × $150 | $1,950 | To recruit |
| **Independent replicator** | 1099 honorarium | $500 | To recruit |
| **License-class instructor** | 1099, 8 sessions × $300 (2 Technician cohorts × 4) | $2,400 | To recruit (ideally an experienced ham or VE) |
| **Curriculum author** (lead networking instructor) | 1099, 60 h × $40 | $2,400 | To recruit (natural candidate: the member who wrote the Reticulum tutorial and maintains the MeshChat pipeline) |
| **Station technical adviser** (General/Extra) | 1099 stipend; advising, **not** operating | $1,200 | To recruit (ARC or GT ARC) |
| **Technical contributors, hourly by task** (§4) | 1099 task orders at $30–40/h | $4,250 | Assigned during the grant |
| **Total personnel** | | **$38,287** | |

- **Austin's share:** about **32.6%** of the request including employer costs (about 57% of personnel spending). If the fallback in §4 is used to its limit, the maximum is about **42%** (640 h, $25,600 wages).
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

## 4. Technical contributors, hourly by task ($4,250)

**Purpose.** Lets the coordinator hand defined work to people with the right skills or time, so delivery does not bottleneck on one person.

| Task area | Planned hours | Rate | Amount | Typical deliverables |
|---|---:|---:|---:|---|
| Research software engineering | 40 | $40 | $1,600 | Bench automation, channel drivers, attenuator control, CI tests, data schema |
| Station installation and documentation technician | 20 | $35 | $700 | Cable runs, connectors, station manual, wiring diagrams (under adviser and electrician supervision) |
| Outreach and access coordination | 40 | $30 | $1,200 | Venue bookings, recruitment campaigns, accessibility logistics, partner liaison |
| Evaluation and data assistant | 25 | $30 | $750 | Sign-in records, follow-up surveys, consented ULS license checks, metrics tables |
| **Total** | **125** | | **$4,250** | |

Fabrication (workbenches, stage, enclosures) is volunteer work by the Fabrication Initiative and is valued in kind (decision D21).

### Rules (written into the program's financial procedures)

1. **Task orders.** Each assignment is a one-page task order: scope, deliverable, hour cap, rate, due date and acceptance criterion. Payment follows delivery and an invoice with an hours log.
2. **Approval.** The coordinator proposes and the treasurer approves. A board member must also approve any task order over $1,500, and any cumulative total over $3,000 for one person.
3. **Coordinator fallback (disclosed in the application).** The coordinator may be assigned pool work only if every one of these holds:
   - (a) the task was offered openly to members and partner communities for at least **14 days** and no qualified, available contributor accepted;
   - (b) the board approves the assignment with the coordinator recused, and minutes it;
   - (c) the hours are paid as **additional W-2 hours at the same $40/h**, with employer costs charged to the pool, never as contractor invoices and never at a higher rate;
   - (d) the coordinator takes no more than **160 extra hours** in the year, so **640 hours ($25,600 wages) is the maximum**;
   - (e) if the total moved to the coordinator exceeds 5% of the grant ($3,440 at the current request), ARDC is told in advance, as its post-award rules require for budget changes of that size. Current threshold: $3,320, which is 5% of $66,450. Pay on fallback tasks is the lower of $40 or the posted task rate; the treasurer runs the open call; someone else accepts the deliverable (v1.2).

   Every fallback assignment is listed in the interim and final reports. Disclosed range: the coordinator's share is **32% base, about 42% maximum**, including employer costs.

   *Planning note:* the pool is for work we genuinely expect to delegate. If Austin already expects to do a task himself, for example most of the bench software, those hours belong in his base line, raising it openly, not in the pool.
4. **Conflicts.** No task orders to the coordinator's relatives or household members, or to board members, without board approval and recusal.
5. **Flexibility.** Hours may move between task areas inside the pool total as needs change. Changes over $5,000 or 5% of the project are notified to ARDC in advance, per ARDC policy.
6. **Classification.** Contributors are paid as independent contractors for defined deliverables with their own methods and schedule. If the treasurer's payroll adviser judges a recurring role to be employment, it moves to payroll and its employer costs come from the pool.
7. **Openness.** Task-order opportunities are announced to Sandbox members and partner communities first, so the pool also builds skills and draws in new contributors.
8. **Reporting.** The final report lists task areas, hours and deliverables, not personal details.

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
- **Timesheets.** The coordinator logs hours weekly by work package. Contractors invoice against task orders. The treasurer approves monthly and the board reviews quarterly.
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
