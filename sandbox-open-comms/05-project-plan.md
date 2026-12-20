# Internal Project Plan: Sandbox Open Communications Laboratory

**Audience:** Sandbox board, treasurer, program team. **Not for submission.**
**Status:** Draft v0.1, 2026-12-20. Months are counted from the grant start date (M1 = first month of funding). ARDC takes 60–120 days to evaluate, so for a January 15 submission expect M1 around **June 2027**. Calendar dates before submission are absolute.

---

## 1. Program structure

| Work package | Lead role | Purpose |
|---|---|---|
| WP0: Management, finance and compliance | Program Director + Treasurer | Grant administration, reporting, regulatory compliance, governance |
| WP1: Community station (Component 1) | Station Lead + Station Trustee | Design, approve, procure, install and operate the station; club station license |
| WP2: Education program (Component 2) | Education Coordinator | Ten funded workshops, volunteer activities, open curriculum, exam sessions |
| WP3: Experimental laboratory (Component 3) | Research Lead | Conducted testbed, receive-only observatory, orchestrator, datasets, reports |
| WP4: Open publication and dissemination | Program Director | Forgejo repositories, mirrors, DOIs, website, talks, reusable materials |
| WP5: Evaluation and sustainability | Program Director + Board | Metrics, participant feedback, year-two plan and funding |

## 2. Roles and staffing

*No person is named here until they have agreed in writing. "Proposed" means a role the program needs, not a confirmed appointment.*

| Role | Responsibilities | Proposed basis | Status |
|---|---|---|---|
| **Program Director / Technical Director** | Overall delivery, research lead, budget holder (with treasurer), funder reporting | Part-time paid position (see budget) | Applicant-provided: the proposer intends to fill this role and to be licensed before submission |
| **Station Trustee and Amateur Radio Adviser** | Club station trustee or adviser; station design review; control-operator policy; mentoring | Volunteer or modest stipend | **Open: recruit an experienced licensee (General or Extra)** |
| **Backup Station Lead** | Covers station operations when the Trustee is unavailable | Volunteer | Open |
| **Education Coordinator** | Scheduling, registration, venues, materials publication, evaluation surveys | Could be combined with Program Director in year one, or a small stipend | Open |
| **Instructors (10 workshops × 2)** | Teach and maintain workshop packs | $300 per workshop (proposed) | Open: recruitment call drafted |
| **Lab engineers / research apprentices** | Build and maintain testbed and observatory; collect and analyze data | Volunteer, with $250 honoraria for completed lab notes (6 budgeted) | Open |
| **Build pipeline maintainer** | Extend the MeshChat CI pipeline: track upstream releases, ARM64 builds, license, docs | Fixed-price contract ($1,200) | Ask the existing maintainer; name only with consent |
| **Treasurer** | Restricted-fund accounting, expense approval, financial reports | Existing Sandbox role, volunteer | Confirm willingness and capacity |
| **Ops / infrastructure liaison** | Hosting of data and compute on Sandbox infrastructure; network | Existing Sandbox Ops initiative, volunteer | Confirm |
| **Fabrication liaison** | Enclosures, mounts, test fixtures | Existing Fabrication initiative, volunteer | Confirm |
| **Advisory group (3–5 external)** | Quarterly review; letters of support; exam sessions; mentoring | Volunteer | Open: radio club, VE team, university club, accessible venue, academic |

**Key-person risk.** The program must not depend on one newly licensed person. Before submission, recruit the experienced adviser. Document a deputy for each role.

## 3. Governance and controls

1. **Board authorization.** The Sandbox board (or the legal entity's governing body) approves the application and budget before submission and designates an authorized signatory.
2. **Restricted fund.** Grant money is held in a separate ledger or Open Collective sub-project. Every expense needs receipts and approval by someone other than the payee.
3. **Conflict of interest.** Anyone paid from the grant (Program Director, instructors) recuses from approving their own pay or invoices. Pay rates are set by the board, not the payee. Document this in board minutes.
4. **Contractor paperwork.** Written agreements for paid instructors and staff (scope, rate, open-licensing of materials, no amateur transmissions for pay except as permitted; see §6). Handle 1099s as the treasurer requires.
5. **Equipment ownership.** All grant-funded equipment is Sandbox property, tagged and inventoried, with a loan register for take-out items. An inventory is published annually.
6. **Reporting cadence.** Monthly internal update to the board; funder reports per ARDC requirements (a report every 12 months and within 60 days of completion; prior approval for budget changes over $5,000 or 5%; records kept 4 years); quarterly public lab notes.

## 4. Timeline

### 4a. Pre-submission (now until the ARDC deadline)

*See `09-action-checklist.md` for the day-by-day list. The critical path:*

| Date (2026–27) | Milestone | Owner |
|---|---|---|
| Dec 20–23 | Send treasurer data request; ask board for authorization to apply; send instructor call; contact adviser candidates | Program lead |
| Dec 20–Jan 3 | Equipment inventory of what Sandbox and members already own | Program lead + Ops |
| Jan 2–4 | Technician + General exams at a remote session (backup: Atlanta VE Team, Sun Jan 10, PDK, free) | Technical Director |
| Dec 26–Jan 9 | Letters of support requested and received | Program lead |
| By ~Jan 6 | Treasurer figures and legal-entity details confirmed | Treasurer |
| By ~Jan 8 | Landlord asked about antennas (a response is not required before submission; the application describes the fallback plan) | Board / program lead |
| Jan 8 | **Go/no-go** for January 15 vs April 1 (strategy memo §5) | Board + program lead |
| Jan 9–12 | Final budget with quotes; board review of final draft | Program lead + board |
| Jan 13 | Submit (two days of buffer before the deadline) | Authorized signatory |
| After FCC grant | Record call sign; update application if the portal allows | Technical Director |

### 4b. Grant year (months relative to start)

| Month | WP1 Station | WP2 Education | WP3 Laboratory | WP0/4/5 |
|---|---|---|---|---|
| M1 | Final station design; landlord decision; club formation | Instructor contracts; venue partners; registration system | Measurement protocol draft | Ledger set up; kickoff; publish plan |
| M2 | Procure station equipment | **W1** Reticulum first steps | Procure testbed hardware | Board update |
| M3 | Install indoor or portable station; RF exposure evaluation | **W2** Build an RNode | Protocol v1.0 published; testbed assembly | Q1 public lab note |
| M4 | Station operational; club call sign | **W3** Network design | Testbed ≥6 nodes; observatory online | — |
| M5 | Operating schedule; on-air net launched | **W4** Radio fundamentals | First parameter sweeps (A1) | Interim report *(if required)* |
| M6 | Antenna tuning; rooftop proposal to landlord (Phase 2 item) | **W5** Antennas; exam session 1 | Field campaign 1 (A3) | Q2 lab note; mid-year review |
| M7 | Digital modes; logging | **W6** License bootcamp + exam | Orchestrator alpha; classical sequential sweeps | — |
| M8 | Public operating events | **W7** On the air | Dataset A1 published (DOI) | — |
| M9 | Station documentation published | **W8** PCB design (+ assembly session) | Thread D analysis | Q3 lab note |
| M10 | — | **W9** Measuring networks; exam session 2 | Orchestrator v1.0 | Year-two funding applications |
| M11 | Station handbook v1.0 | **W10** Open source + showcase | Field campaign 2; Thread D note | — |
| M12 | Annual inventory | Curriculum v1.0 published | Annual technical report; datasets | Final report; sustainability plan |

## 5. Risk register

| # | Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|---|
| R1 | FCC license not issued before submission | Medium | Medium | Describe licensing status truthfully. Do not depend on a call sign. Recruit an experienced adviser so the program never depends on a new licensee. | TD |
| R2 | Landlord denies rooftop or exterior antennas | Medium–High | Medium | Portable and indoor antenna plan; window feedthrough; partner-site and field operation; budget sized for the fallback, with rooftop as an add-on | Board |
| R3 | Facility not wheelchair accessible | Confirmed (Sandbox homepage) | High for equity | Portable workshop kits; ≥3 sessions at accessible venues; remote web SDR and Reticulum access; transparent disclosure | Ed. Coordinator |
| R4 | Encrypted Reticulum traffic on amateur frequencies by mistake | Low (with controls) | High | Written separation policy; hardware labeling; amateur-band configs reviewed by Trustee; training in W1/W6/W7 | Trustee |
| R5 | Automated system transmits improperly | Low (with controls) | High | Transmit interlock; conducted-first policy; 97.221-compliant configs only; kill switch; logs | Research Lead |
| R6 | Part 15 non-compliance of LoRa configurations, or kit distribution treated as device marketing (2.803) | Medium | Medium | Part 15 configuration register; 500 kHz bandwidth or 15.249 power; FCC-authorized boards; participants flash their own boards; conducted testing; published regulatory opinion before W2 | Research Lead |
| R7 | Low workshop turnout | Low–Medium | Medium | Build on past demand; partner promotion; repeat popular workshops; free entry | Ed. Coordinator |
| R8 | Instructor availability | Medium | Medium | Pool of ≥6 interested instructors; co-instructor pipeline; record materials | Ed. Coordinator |
| R9 | Key-person dependency (TD) | Medium | High | Deputies for each role; documented procedures; adviser; board oversight | Board |
| R10 | Scope too broad for year one | Medium | High | Stage-gating: Components 1 and 2 first; lab threads A and B core; C and D scale with capacity | TD |
| R11 | Equipment loss or damage | Low–Medium | Medium | Inventory and loan register; lockable storage; insurance check | Treasurer |
| R12 | RF interference complaints (building or neighbors) | Low–Medium | Medium | Modest power; good grounding and chokes; RFI response procedure; Trustee contact | Trustee |
| R13 | Grant administration through Open Collective (fees, restrictions) | Medium | Low–Medium | Confirm with treasurer and host before submission; budget any fees | Treasurer |
| R14 | Overstated claims damage credibility | Low (with this process) | High | Evidence register; no unverified claims; board review | TD |
| R15 | Using Reticulum-generated data to train ML models conflicts with the Reticulum License | Medium (if unmanaged) | Medium–High | ML only on observatory data; classical experiment design on the testbed; written guidance from the Reticulum author; dataset license notices | Research Lead |
| R16 | Applicant not yet a recognized 501(c)(3) public charity | Unknown, pending treasurer | Blocking | Resolve before submission; fiscal sponsor or April 1 timing | Board/Treasurer |
| R17 | Paid instructor acting as control operator raises a pecuniary-interest question (97.113) | Medium | Medium | Unpaid volunteer control operators for on-air segments; ARRL opinion | Trustee |

## 6. Compliance checkpoints

- **Before any transmission:** station RF exposure evaluation (47 CFR 97.13(c)); grounding and bonding per NEC Article 810; trustee sign-off.
- **During on-air segments of paid workshops:** an unpaid volunteer licensee is the control operator, until an opinion confirms that the 97.113(a)(3)(iii) teacher exception applies (`08-regulatory-compliance.md` §3).
- **Before any automated amateur transmission:** confirm band segment and emission under 97.221; identification; no encryption; trustee approval.
- **Before any over-the-air Part 15 configuration:** check it against Part 15 limits and add it to the configuration register.

## 7. Sustainability (beyond year one)

- **Equipment endures.** The station and lab hardware stay in service at Sandbox after the grant period.
- **People endure.** Trained co-instructors become leads, and research apprentices maintain the instruments.
- **Revenue model.** Sliding-scale workshop fees after year one, modeled on the pricing advertised for the 2026 PCB workshop. Kit sales at cost, if the regulatory opinion supports take-home kits. Possible club dues. Program activity may attract new Sandbox members.
- **Diversified funding.** ARRL Foundation, local foundations, and in-kind equipment donations; a possible year-two ARDC continuation request backed by year-one results.
- **Open materials.** The curriculum and orchestrator are reusable by other hackerspaces, which extends impact beyond Sandbox.
