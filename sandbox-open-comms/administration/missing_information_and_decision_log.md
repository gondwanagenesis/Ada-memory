# Missing-Information Register and Decision Log

*Updated 2026-12-20. The request for information (RFI) in Part A is the consolidated list of questions only Austin, the board/treasurer, instructors or partners can answer. Items are ordered by how much they block submission.*

---

## Part A: Consolidated request for information (prioritized)

### Tier 1: Blocks any ARDC submission

| # | Question | Who | Why it matters | Due |
|---|---|---|---|---|
| A1 | **Has Technology Empowerment Lab, Inc. received its IRS 501(c)(3) determination letter?** If yes, send a PDF and the effective date. If not, send the Form 1023 filing date, Pay.gov receipt and any IRS correspondence. (Public IRS files of 7 Dec 2026 do not list EIN 99-1522721; the ledger shows the $600 user fee paid 7 Nov 2025.) | Treasurer / board | ARDC eligibility requires 501(c)(3) public-charity status or a fiscal sponsor | 23 Dec |
| A2 | The Georgia certificate of incorporation, current annual registration, bylaws and current board/officer list (names and roles). | Board | Eligibility, signatory authority, conflict-of-interest management | 31 Dec |
| A3 | Does the board authorize (a) applying to ARDC and the ARRL Foundation, (b) creating the Open Communications Lab initiative and an earmarked Open Collective project, and (c) sending a pre-application inquiry to ARDC? | Board | Organizational authorization; nothing may be sent without it | 8 Jan |
| A4 | Will the board set the program-coordinator compensation **without Austin participating**, minute that decision, and adopt a written conflict-of-interest policy if none exists? | Board | IRS private-benefit concerns, ARDC reviewer confidence | 31 Jan |
| A5 | Who is the treasurer or bookkeeper who will run restricted-fund accounting, payroll (W-2) and contractor (1099) payments? Is a payroll provider in place? | Treasurer | Financial administration of a grant that pays wages | 31 Jan |

### Tier 2: Needed for a competitive application

| # | Question | Who | Why it matters |
|---|---|---|---|
| B1 | **Reticulum / decentralized-networking workshops already held:** dates, venue, instructor(s), number registered and attended, hardware used, curriculum and slides, photos (with consent), fees charged, donations received, where funds were deposited, and any waiting lists or follow-up demand. *No public trace exists on the calendar, Open Collective, Mastodon or wiki.* | Austin / instructors | The proposal's "existing momentum" claim depends on this |
| B2 | **Circuit Board Design Workshop (23 May and 6 Jun 2026):** did it run? Attendance by tier, low-income places, revenue (Open Collective shows $0 tickets), costs, net proceeds, instructor, materials and photos. | Austin / host | Electronics-education track record |
| B3 | Any other radio- or electronics-related events not on the public calendar (soldering nights, LoRa or Meshtastic meetups, SDR demos)? | Members | Track record |
| B4 | **Physical equipment inventory**, especially radios, SDRs, LoRa boards, soldering stations, test equipment (the oscilloscope listed as "sourced"), computers that could be dedicated to the station or lab, networking gear and furniture. Use the template in `project/infrastructure_plan.md` §1. | Austin + members | ARDC expects existing resources to be used first |
| B5 | Lease: term and expiry, renewal options, any clause on roof access or antennas, and the landlord's contact for a permission request. Floor area of the 3rd floor and the proposed program area (square feet). | Board | Antenna feasibility; facility-allocation method; continuity beyond the grant |
| B6 | **Austin's CV**: degrees, research roles, publications or reports, biotech projects, instrumentation or electronics work, project-management examples, and links to work samples. *Until received, the application will make no specific professional claims.* | Austin | "Who will carry out your project" is the most common ARDC failure point |
| B7 | Exam plan: Technician and General on 10 Jan 2027 (Atlanta VE Team, PDK; free; FRN required), or an online HamStudy session? Send the call sign once it is issued; do not record it before. | Austin | Station trusteeship; credibility |
| B8 | Candidates for: experienced licensed station adviser (General or Extra), two or more Reticulum instructors, a research collaborator who could independently replicate the bench, an outreach coordinator, and fabrication leads. Use the expression-of-interest form in `outreach/`. | Austin | The project must not depend on Austin alone |
| B9 | Has the member who maintains the MeshChat build pipeline (Forgejo user "brooke") agreed to (a) be named, (b) instruct, and (c) add a second maintainer and a LICENSE file? | Austin | Accuracy and bus factor |
| B10 | Membership: current member count (keyholders), approximate number of regular open-house visitors, and any existing survey data. Voluntary demographic data only if it already exists. | Board | Reach and community-support evidence |
| B11 | Rent records for Jun and Aug–Oct 2025: paid off-platform, deferred, or abated? | Treasurer | Internal reconciliation; financial statements |
| B12 | Insurance: current general-liability limits, whether events with minors are covered, and whether an equipment or inland-marine rider exists for station and lab gear. | Treasurer | Risk management; possible budget line |

### Tier 3: Strengthens the application

| # | Question | Who |
|---|---|---|
| C1 | Existing relationships with Georgia Tech ARC (W4AQL), Atlanta Radio Club, Freeside, Decatur Makers, the Fulton County library, OWASP Atlanta or ATL2600 that could yield **letters of support with specific commitments**. | Austin / members |
| C2 | Willingness of instructors to be paid as 1099 contractors versus W-2. | Instructors / treasurer |
| C3 | Any in-kind donations or loans of radios or test gear offered by members or clubs (with estimated value). | Members |
| C4 | Preference among the name options (recommended: *Sandbox Open Communications Lab*). | Austin / members |
| C5 | Photos of the space, the rack, prior workshops and the proposed station area (no identifiable minors; get consent). | Members |

---

## Part B: Assumptions currently used (replace with facts when available)

| ID | Assumption | Where used | Risk if wrong |
|---|---|---|---|
| S1 | TEL will hold 501(c)(3) recognition, or a fiscal sponsor will be in place, by the ARDC submission | All ARDC documents | Ineligible |
| S2 | Prior Reticulum workshops occurred with modest attendance (≥ 8 learners) | Narrative §"track record" phrased conditionally | Weaker "momentum" claim |
| S3 | Rooftop antennas need landlord permission; a portable/indoor HF plan is the base case | Infrastructure plan, budget | Station capability |
| S4 | Austin is licensed (General) by Feb 2027 | Personnel, compliance | Trustee choice changes; adviser must be trustee |
| S5 | Instructors are paid as independent contractors at $300 per workshop (prep + delivery + follow-up ≈ 8 h, about $37.50/h) | Budget | Payroll cost increase if reclassified |
| S6 | Employer costs ≈ 11.4% of wages (FICA 7.65%, GA SUTA new-employer rate assumed 2.7% on the first $9,500, FUTA 0.6% on the first $7,000, payroll service about $60/mo) | Budget | Verify GA DOL rate and payroll provider quote |
| S7 | Georgia/Atlanta sales tax about 8.9% applies to equipment purchases (Georgia generally does not exempt nonprofits) | Budget | Verify with treasurer |
| S8 | Program dedicated area ≈ 300 sq ft plus about 6 hours/week of main-room use; facility share $375/month | Budget (indirect) | Re-compute once floor area is known |
| S9 | Grant start ≈ June 2027 (January cycle) | Timeline | Shift calendar |

---

## Part C: Decision log

| # | Date | Decision | Alternatives considered | Rationale | Reversible? |
|---|---|---|---|---|---|
| D1 | 2026-12-20 | *(Superseded by D18)* Recommend the **1 Apr 2027** ARDC cycle as the target, with a go/no-go check for 15 Jan on 8 Jan | 15 Jan as the firm target | Eligibility, workshop evidence, landlord, membership consensus, adviser and pilot are all unresolved with 26 days and holidays left | Yes |
| D2 | 2026-12-20 | Recommended ARDC request **$68,800** (after D15, D19, D21); Full scope ($75,450) only under the stretch conditions; Foundation scope ($45,900) documented as a fallback | $75k (applicant preference); $50k (earlier plan) | Makerspace precedent (median ≈ $28k; two awards ≥ $50k); 2025–26 median ≈ $18k; tightening budget; no paid-coordinator precedent; org revenue ≈ $49k | Yes |
| D3 | 2026-12-20 | *(Superseded by D19)* Director: 560 h at $48/h = $26,880 (W-2), hours tied to deliverables | 750 h / $36,000; 500 h / $24,000 | $48/h sits just below the BLS May 2025 median for project management specialists ($49.19 national, $49.71 Atlanta). Hours sized to the Year 1 deliverables; keeps one person under half of the request | Yes |
| D4 | 2026-12-20 | Name: **Sandbox Open Communications Lab** | Sandbox Open Radio Laboratory; Atlanta Open Communications Laboratory; Sandbox Open Communications Initiative | "Radio" collides with Sandbox Radio (internet music station); "Lab" signals hands-on research; keeps the Sandbox brand | Yes |
| D5 | 2026-12-20 | ARDC category **Education**, mapped to the *Open Source Education* priority, with research deliverables | R&D primary; Support & Growth | The priority text explicitly names "amateur radio into computer networking and computer programming" and "hands-on projects… maker organizations"; R&D-primary would be judged against university-grade research | Yes |
| D6 | 2026-12-20 | Facility costs carried **inside indirect costs** (10% of direct), not as a direct rent line | Direct $500/month rent line | ARDC lists rent explicitly as indirect; avoids an "operating support" reading; the method is transparent | Yes |
| D7 | 2026-12-20 | Research bench uses **cabled, attenuated, conducted** RF only, at ≤ 0 dBm, inside a shielded enclosure; no over-the-air experiments in Year 1 | Over-the-air experiments on amateur bands | Removes interference, encryption and control-operator issues from the research; keeps the automated system separate from the public station | Partly |
| D8 | 2026-12-20 | Encrypted Reticulum exercises only on wired, Wi-Fi and Part 15 LoRa links; amateur-band digital activity limited to open, publicly documented, unencrypted modes | Reticulum over amateur RF | 47 CFR 97.113(a)(4) prohibits messages encoded to obscure their meaning | No (legal) |
| D9 | 2026-12-20 | Paid personnel never act as control operator during paid time; public operating sessions are volunteer-run | Paid coordinator as control operator | 97.113(a)(3) pecuniary-interest and employer rules; Sandbox is not clearly an "educational institution" for the 97.113(c) teacher exception | Revisit after counsel review |
| D10 | 2026-12-20 | ARRL project limited to one-time equipment and study materials; FCC license fees, station gear and personnel stay in ARDC only | Overlapping budgets | No double funding; ARRL excludes ongoing operations | No |
| D11 | 2026-12-20 | Describe MeshChat work as "packaging and continuous release engineering", not development | — | Accuracy; reviewers can check the repository | No |
| D12 | 2026-12-20 | Treat "radio-design-stuff" and Sandbox Radio as **out of scope** for amateur-radio claims | — | It is graphic design for an internet music stream | No |
| D13 | 2026-12-20 | Primary ARRL cycle **June 2027**; February only if local fundraising and a club letter are documented by 15 Feb | February 2027 | ARRL gives preference to applicants with prior local fundraising and club support | Yes |
| D15 | 2026-12-20 | **Component C extended to multi-channel physical-layer exploration** (conducted RF plus near-field magnetic, optical, acoustic) with AI-controlled geometry, a rediscovery and planted-artifact benchmark, and a pre-registered anomaly protocol. Adds ≈ $2,730 including indirect | RF-only bench; framing the application around undisclosed aims | Matches Austin's actual research interest. The application must state what the equipment is for. Quantum "superposition" signaling is excluded (no-communication theorem; cost); faster-than-light aims are not stated | Yes |
| D14 | 2026-12-20 | Workspace kept in `sandbox-open-comms/` inside this repository; Sandbox's own Forgejo is the intended public home for curriculum and code once approved | Commit to Sandbox Forgejo now | No authorization to publish on Sandbox infrastructure yet | Yes |
| D16 | 2026-12-20 | Push the workspace to branch `claude/eloquent-lamport-bc882v` of the **public** GitHub fork | Keep local only | Austin explicitly authorized pushing after being told the repository is public; consider moving to private storage before review | Partly (history persists) |
| D25 | 2026-12-22 | **Light-touch financial procedures and flexible staffing.** Controls cut to what ARDC, the IRS and wage law require. The coordinator can hire additional coordinators and helpers, reassign hours, or take more himself, within the flexible staffing line (pre-approved in the application; ceiling about 575 h). One upfront board resolution replaces per-assignment approvals; the treasurer approves payments | Heavier controls: 14-day open call, task orders, approval thresholds, weekly coded timesheets, three bids | Austin wants maximum independence. These remain the legal and credibility minimum | Yes |
| D24 | 2026-12-22 | **All activities held at Sandbox**; accessible-venue sessions, venue fees and the repeat workshop removed (Austin's decision). One neutral sentence kept: materials online, plus the Atlanta VE Team's free PDK session for anyone preferring another location. **Recommended $65,650** | Off-site sessions | Austin's program choice; the PDK sentence keeps exam access compliant with §97.509(k) and answers an obvious reviewer question | Yes |
| D23 | 2026-12-22 | **Physical Channels Kit integrated into the education pathway.** Two nodes send data by radio, magnetism, light and sound. Used for workshop 2 ("How information travels"), demonstrations, advanced lab 12 and automated experiments (RQ3; open-ended exploration described in one clause). Panel fixes adopted: radio-first curriculum, Phase A RF redesign, ham safety hardware, realistic targets, itemized indirect. Trims: rooftop items contingent on the landlord, fewer contributor hours, assistant-instructor model. **Recommended $66,450** | Drop Phase B (strategist); one-channel pilot (scientist) | Austin's core interest kept, low-key and well justified; the kit is 4% of the budget | Yes |
| D22 | 2026-12-21 | Austin will obtain a **$1,000 board cash commitment** (post-grant consumables and kit replacement); added to the application and the board resolution template | No cash match | Community financial support is an ARDC criterion | Yes |
| D21 | 2026-12-21 | **Expert revision → application v1.0, $68,800.** Changes: outcomes-first structure; 2 Technician cohorts with on-site VE exams (license target ≥ 15); 44Net in core curriculum; named volunteer Station Manager; pool renamed "technical contributors" and fabrication hours made volunteer; travel $300; take-home kits 24; exam-fee support; ask ARDC staff to review the draft ≈ 6 Jan | Keep v0.9 | Patterns among ARDC winners and ARDC's evaluation-report criteria (`strategy/expert_revision_memo.md`) | Yes |
| D20 | 2026-12-21 | **Coordinator fallback on pool work.** Allowed only after a 14-day open call finds no one; requires board approval with recusal; paid as W-2 hours at the same $40; maximum 160 extra hours (640 total); ARDC told in advance above 5% of the grant; disclosed in the application with a 32–42% share range | Hard ban on coordinator pool work (D19 rule 3) | Austin needs to cover tasks no one else can do. A transparent, capped fallback keeps the delegation claim honest and is reviewer-acceptable | Yes |
| D19 | 2026-12-21 | **Coordinator at $40/h for 480 h ($19,200) plus an $8,550 delegated task-order pool** (245 h at $30–40) the coordinator cannot draw on; Recommended total $67,750 | $48/h × 560 h concentrated in one role | Austin's choice: lower rate, and the ability to delegate. Coordinator share falls from ≈44% to ≈32%; pay spread across about 8+ people; matches ARDC's "hire professionals" guidance | Yes |
| D18 | 2026-12-20 | **D1 reversed by Austin: submit for 15 Jan 2027** (target the 14th) | Keep April | Applicant's call. Risks accepted: eligibility, evidence and letters may be pending at submission. Mitigation: sprint plan; pending items disclosed honestly; Recommended scope only | — |
| D17 | 2026-12-20 | Application title for Austin's role: *Program Coordinator & Research Lead* | "Technical Program Coordinator" | Reviewer simulation: a more proportionate title for a 560-hour role at a young organization | Yes |
