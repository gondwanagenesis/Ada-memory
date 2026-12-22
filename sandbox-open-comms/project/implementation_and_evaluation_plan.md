# Implementation and Evaluation Plan

*Months are counted from the authorized ARDC grant start (M1). With the January 2027 submission, M1 is about June 2027 (decision expected 60–120 days after 15 January, then contracting).*

## 1. Logic model

| Inputs | Activities | Outputs (counted) | Short-term outcomes | Longer-term outcomes |
|---|---|---|---|---|
| ARDC funds; member volunteers; existing space, rack, fabrication tools; Reticulum materials; partner clubs and venues | Build the station, teaching area and bench; deliver 12 workshops; supervised operating sessions; licensing referrals; research experiments; replication; open publication | Workshops and seats; distinct learners; nodes built; operating sessions; datasets; curriculum modules; bench releases | New learners gain networking and RF skills; licensing attempts and licenses; new volunteer operators and instructors; replicated bench | A permanent pathway into amateur radio for a technology audience; reusable open curriculum and bench adopted elsewhere; Year 2 scale-up |

## 2. Pre-award phase (before submission and while the decision is pending)

| Task | Acceptance criterion | Owner | Dependency |
|---|---|---|---|
| Eligibility confirmed | 501(c)(3) letter, or an ARDC-accepted pending status, or a signed fiscal-sponsor agreement | Board | — |
| Organizational approvals | Board resolution plus membership rough consensus on the initiative and its space designation | Board, members | — |
| Evidence pack | Records of prior workshops; photographs; inventory | Austin | — |
| Landlord permission | Signed letter on antennas, roof access and cable entry, or the portable base case is adopted | Board | Lease review |
| Personnel commitments | Signed commitment forms: adviser, two instructors, research replicator | Austin | Recruitment |
| Pilot demonstration | Pilot report plus an independent re-run (see `project/pilot_demonstration_protocol.md`) | Austin + collaborator | Borrowed SDRs |
| Quotes | Written quotes or saved cart screenshots for every item over $250 | Austin + treasurer | Final design |

## 3. Twelve-month schedule

| Phase | Months | Key activities | Milestone and acceptance criterion | Lead |
|---|---|---|---|---|
| **Set-up** | M1–M2 | Restricted ledger and Open Collective project; payroll set-up; contractor agreements; procurement; furniture build; station installation with adviser and electrician; bench v0 assembled; workshop calendar published | **MS1 (end M2):** station passes the adviser's installation checklist (grounding, surge protection, RF-exposure evaluation filed, station manual v1); bench v0 runs experiment E1; 12-workshop calendar public | Coordinator; Adviser; Fabrication lead |
| **Launch** | M3–M5 | Workshops 1–5; supervised operating sessions twice a month begin; metrics baseline; curriculum modules 1–5 published | **MS2 (end M5):** ≥ 5 workshops delivered; ≥ 40 attendances; modules 1–5 public under CC BY-SA; ≥ 4 operating sessions logged | Lead Instructor |
| **Expand** | M6–M8 | Workshops 6–9, including the first at an accessible venue; bench v0.5 with closed-loop optimizer; experiments E1–E2 complete; replicator receives the bench B kit; interim report to ARDC | **MS3 (end M8):** ≥ 9 workshops; first dataset published with DOI; replicator has a bench B parts list and a build date | Coordinator |
| **Advance** | M9–M10 | Advanced labs 11–12; bench v1.0 release; independent replication run; licensing study jam and exam referrals | **MS4 (end M10):** bench v1.0 tagged; replication results in; ≥ 8 learners complete an advanced lab | Coordinator; Replicator |
| **Consolidate** | M11–M12 | Evaluation analysis; technical report; maintainer training; operations handover; final report; Year 2 plan | **MS5 (end M12):** final report submitted; ≥ 2 trained maintainers each for the station, bench and curriculum; all outputs public | Coordinator; Treasurer |

### Dependencies and critical path

Landlord permission → antenna installation → station sessions (M3). Procurement → bench v0 (M2) → optimizer (M6) → replication (M9–10).

If antenna approval slips, the portable HF and VHF/UHF plan keeps the station sessions on schedule (see `project/infrastructure_plan.md` §3).

If SDR supply slips, the bench uses the substitute board listed in the research plan.

## 4. Evaluation framework

### Definitions

These prevent inflated numbers.

- **Place offered:** a seat advertised and available in a delivered workshop.
- **Attendance:** a person signed in for at least 75% of a session.
- **Distinct learner:** a unique participant ID, pseudonymous and kept in a private register.
- **Repeat learner:** someone who attended at least 3 sessions.
- **Licensing referral:** a learner given exam-registration guidance who states an intent to test.
- **Exam attempt:** a learner who reports having sat an exam.
- **Confirmed license:** a new license or upgrade verified in FCC ULS, with the learner's consent to be counted.

### Targets (Recommended scope)

| Outcome | Year 1 target | Data source |
|---|---|---|
| Workshops delivered | 12 (≥ 3 at an accessible venue) | Calendar plus sign-in sheets |
| Places offered / attendances | 116 / ≥ 85 | Sign-ins |
| Distinct learners (de-duplicated across all activities) | ≥ 50 | Persistent learner code |
| Repeat learners | ≥ 15 | Register |
| Practical checks completed | ≥ 70% of attendances | Instructor checklists |
| Nodes assembled or configured | ≥ 30 | Kit log |
| Supervised operating sessions | ≥ 18 (twice monthly, M3–M12) | Station log |
| Station participant-sessions | ≥ 60, from ≥ 25 distinct people | Station log |
| Cohort enrollments / exam attempts / confirmed licenses | ≥ 32 / ≥ 16 / ≥ 12, stretch 15 (attempts from VE rosters, with consent) | Rosters; ULS with consent |
| New volunteer control operators or session assistants | ≥ 3 | Roster |
| New instructors trained (co-taught, then led) | ≥ 2 | Roster |
| Curriculum modules published (CC BY-SA 4.0) | 12 | Forgejo |
| External curriculum reuse | ≥ 1 partner runs ≥ 1 module independently | Partner report |
| Bench releases | v1.0 with BOM, code, assembly and replication guide | Forgejo tag |
| Published datasets (with DOI) | ≥ 3 | Zenodo |
| Independent replication | 1 bench built and ≥ 2 experiments re-run by a non-Sandbox-led person, with quantitative agreement reported (whatever the outcome) | Replication report |
| Advanced lab completers | ≥ 8 | Checklists |
| Technical report | 1 public report, plus a talk at a regional hamfest, user group or conference | Report, slides |

### Instruments

- **Sign-in sheet:** name or pseudonym, first-time or returning, optional email for follow-up.
- **Pre/post skills check:** five items per module.
- **Exit card:** usefulness, confidence, interest in licensing or research.
- **Three-month follow-up survey:** licensing status, continued participation.
- **Optional voluntary demographic questions:** age band, student status, how they heard about the program, first exposure to amateur radio. These are never required and are reported only in aggregate with at least 5 per cell.

### Learning loop

The team reviews metrics at each milestone. If attendance runs below 60% of places for two sessions in a row, it changes promotion channels, venue or timing, and records the change in the interim report. ARDC explicitly values reporting what did not work.

## 5. Reporting to ARDC

- **Interim (M6–M8):** progress against MS1–MS3, photos and links, budget-versus-actual, problems and changes.
- **Final (M12):** all metrics above, links to every public output, financial reconciliation, lessons learned, and the sustainability status.
- Budget changes over $5,000 or 5% are notified to ARDC in advance, per ARDC's post-award guidance. Photos of anyone under 18 use ARDC's photo release form.
