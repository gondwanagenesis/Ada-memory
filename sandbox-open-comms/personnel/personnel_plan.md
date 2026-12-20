# Personnel Plan

*Status: proposed structure. No person named here has committed to anything unless marked "confirmed". Paid positions are contingent on funding and board approval.*

## 1. Design principles

1. **The program must not depend on one person.** Every critical function has a primary and a backup holder (§4).
2. **Pay for work that volunteers cannot reliably sustain.** That means program management, curriculum authoring, scheduled instruction and research analysis. Fabrication, mentoring, open-house hosting and operating stay volunteer-led, as they are today.
3. **Pay never buys amateur radio operation.** No paid person acts as control operator of an amateur station during paid time (47 CFR 97.113(a)(3); see `project/compliance_and_safeguarding.md`).
4. **Independent oversight of compensation.** The board approves pay rates with interested persons recused, minutes the decision, and reviews timesheets quarterly.

## 2. Core team (target: 6–7 people, roles combined where sensible)

| Role | Paid? | Time | Status | Main responsibilities |
|---|---|---|---|---|
| **Program Director & Research Lead** (Austin). Application title: *Program Coordinator & Research Lead* (reviewer-assessment revision) | W-2, $48/h, 560 h | ≈ 10.8 h/week | Proposed | Program management, research design and analysis, procurement, instructor coordination, documentation, evaluation, ARDC reporting, partnerships |
| **Lead Networking Instructor / Curriculum Author** | 1099: $300 per workshop + $40/h curriculum authoring (60 h) | ≈ 6 workshops + authoring | To recruit (natural candidate: the member who wrote the Reticulum tutorial and maintains the MeshChat pipeline) | Reticulum/MeshChat modules, node-building labs, open curriculum repository |
| **Second Instructor(s)** (pool of 2–4) | 1099: $300 per workshop | ≈ 18 instructor-slots shared | To recruit | Co-teaching (two instructors per workshop), electronics and soldering, Linux and networking |
| **Station Technical Adviser** (experienced General/Extra licensee) | Stipend $1,200 (advising, design review, installation supervision; **not** for operating) | ≈ 30 h/yr | To recruit (ARC or GT ARC) | Station design review, RF-safety evaluation, grounding and lightning protection, mentoring, backup trustee, compliance review |
| **Volunteer control operators** (≥ 3 licensees) | Volunteer | Rotating, 2 sessions/month | To recruit | Run public supervised operating sessions; logs |
| **Research Collaborator / Replicator** | Volunteer (bench hardware provided) | ≈ 40 h | To recruit (GT student, GTRI researcher, or Freeside/Decatur Makers member) | Independently build bench B from documentation; run the replication protocol; co-author the report |
| **Outreach & Access Coordinator** | Volunteer | ≈ 3 h/month | To recruit | Library and partner venues, recruitment, voluntary surveys, accessibility logistics |
| **Fabrication Lead** | Volunteer | Months 1–2 burst | To recruit (Fabrication Initiative) | Workbench, shelving and enclosure build; CNC and 3D printing |
| **Treasurer / Grant Administrator** | Volunteer (bookkeeping in indirect) | ≈ 2 h/month | Existing board role (confirm) | Restricted-fund ledger, payroll, 1099s, budget-versus-actual, receipts, inventory audit |

## 3. Program Director: workload and deliverables (560 hours)

| Work package | Hours | Deliverables tied to the hours |
|---|---:|---|
| WP1 Program management, finance liaison, ARDC reporting | 90 | Work plan; monthly status notes; interim and final ARDC reports; budget-versus-actual with treasurer |
| WP2 Station and lab build-out coordination, procurement, safety | 60 | Purchase orders and inventory register; installation checklist signed off by adviser; RF-exposure evaluation filed |
| WP3 Research bench design, automation software, experiments, analysis (RF bench plus multi-channel extension) | 190 | Bench v1.0 (code, BOM, assembly guide); channel-driver interface; experiment protocols; ≥ 3 published datasets; rediscovery and artifact benchmark; technical report |
| WP4 Curriculum coordination, instructor support, teaching two advanced workshops | 80 | 12-workshop calendar; instructor briefs; two advanced lab workshops delivered |
| WP5 Documentation and open-source publication | 50 | Forgejo repositories with licenses; replication guide; Zenodo DOIs for datasets and report |
| WP6 Partnerships, replication, outreach, evaluation | 60 | Partner MOUs or letters; replication run at a second site; participant surveys and outcome summary |
| WP7 Sustainability and handover | 30 | Maintainer roster; Year 2 plan; operations manual for the station and bench |
| **Total** | **560** | |

**Compensation benchmark** (BLS OEWS, May 2025, median hourly wage):

| Occupation (SOC) | National | Atlanta MSA |
|---|---:|---:|
| Project management specialists (13-1082) | $49.19 | $49.71 |
| Social and community service managers (11-9151) | $38.65 | $37.92 |
| Biological scientists, all other (19-1029) | $47.56 | — |
| Electrical/electronic engineering technicians (17-3023) | $37.59 | — |
| Electronics engineers, except computer (17-2072) | $62.60 | — |
| Software developers (15-1252) | $65.38 | $63.92 |
| Self-enrichment teachers (25-3021), the workshop-instructor comparator | $22.50 | $26.68 |

$48/h is slightly below the national and Atlanta medians for project management specialists. That is a reasonable comparator for a role combining program management with research design. For a nonprofit role it is defensible but not conservative, so the board may reasonably pick a figure between $40 and $48. Each $1/h change moves the budget by $560 in wages plus about $64 in employer costs.

**Why 560 h rather than 750 h.** 750 h ($36k) would be 48% of a $75k request (54% with employer costs), with no community-education precedent at ARDC. 560 h covers the Year 1 deliverables above when instructors author the curriculum and volunteers run operating sessions. If the stretch conditions for a $75k request are met, the extra hours go to WP6 (a second replication site) and to a 44Net networking module, not to existing work packages.

## 4. Continuity matrix (bus factor ≥ 2)

| Function | Primary | Backup | Documentation that makes handover possible |
|---|---|---|---|
| Program management and reporting | Program Director | Treasurer + Lead Instructor | Work plan, reporting templates, shared drive |
| Station trustee / licensing | Austin (once General is issued, if appointed by the club) | Station Adviser | Station operations manual, logs |
| Workshops | Lead Instructor | Instructor pool | Open curriculum repository with instructor notes |
| MeshChat / Reticulum builds | Current maintainer | Second maintainer (to recruit) | Workflow README, runner documentation |
| Research bench | Program Director | Research Collaborator | Replication guide, scripted setup, CI tests |
| Finances | Treasurer | Second board officer | Restricted-fund procedure (`project/compliance_and_safeguarding.md`) |

## 5. Oversight and conflict of interest

- **Board resolution** approving: the application; the director's rate and hours (Austin recused, recusal minuted); the instructor rate schedule; and the adviser stipend.
- **Written conflict-of-interest policy** (IRS Form 1023 sample policy is a suitable baseline), with annual disclosure statements from board members and paid personnel.
- **Timesheets.** The director logs hours by work package each week; the treasurer approves monthly; the board reviews quarterly against deliverables. Instructors invoice per workshop with an attendance sheet.
- **Classification.** The director is a W-2 employee: ongoing, controlled schedule and duties. Instructors are 1099 contractors with written agreements (per-workshop deliverable, own methods) **unless** the treasurer's payroll adviser recommends W-2.
- **Reasonable compensation file.** Keep the BLS comparison above, the board minutes and the timesheets together; this supports the IRS reasonable-compensation standard and ARDC audit requests.

## 6. Austin: what can and cannot be claimed today

| Claim | Status |
|---|---|
| Background in scientific research, genetics, biotechnology development, experimental methodology, electronics | **Applicant-stated** (brief). Hold until the CV and work samples arrive; then write specific, checkable sentences (degree, institution, role, years, outputs). |
| Amateur radio license | **None yet.** Exams planned January 2027. Record the class and call sign only after the FCC grant appears in the Universal Licensing System. |
| Operating experience | Do not claim any. Frame Austin as program and research lead; the Station Adviser supplies operating depth. |
| Prior grants or project leadership | Unknown; request in the RFI (B6). |

## 7. Is paying the coordinator normal at ARDC? (evidence, checked 2026-12-20)

- **No published wage rates exist to compare against.** ARDC's 439 public award pages show amounts but not budgets. The six example proposals and budgets ARDC publishes (Utah State, Cal Poly, Voice of Idaho, ARISS, Oregon HamWAN, University of Arizona) show no hourly rates. Four of those budgets are equipment-only.
- **Personnel is explicitly allowed.** ARDC's instructions list "Personnel… salaries and benefits… include an estimate of how much time", and say to "hire professionals if you don't have adequate experience on your volunteer team" and not to charge 100% of salaries for people with other work.
- **Who ARDC has paid** (10 of 53 deep-read award pages):
  - open-source developers (OpenWebRX one-year developer, about €95,000; FreeDV DSP developers, part of $420,486; MMDVM full-time engineer; GNU Radio contractors);
  - university researchers (Cal Poly's $51,945 award supports the PI and graduate students; Mines PhD; Leeds PhD studentship);
  - **one community-education instructor:** SCDC 2022, "hire a part-time ham radio instructor", in a $36,048 award.
- **What is unusual here** is the combination, not the rate:
  - a paid coordinator, who is also the applicant;
  - at a young makerspace;
  - taking about 44% of the request.

  The $48/h rate itself matches market data (BLS project-management median $49.19 national, $49.71 Atlanta).
- **Options to make it read as more conventional:**
  - (a) keep $48/h but show the deliverable-tied hours and board recusal (current draft);
  - (b) use $40/h, near the social and community service manager median (≈ $38–39). This saves about $4,900 including employer costs, takes the share to about 39%, and reads conservative;
  - (c) cap hours at 480 and shift 80 hours of research coding to a second paid contributor, which spreads pay across people.
