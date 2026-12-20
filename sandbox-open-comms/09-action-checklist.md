# Pre-Submission Action Checklist

**ARDC deadline:** January 15, 2027 (confirmed: https://www.ardc.net/apply/ and the grants.ardc.net portal). Next deadline: April 1, 2027.
**Internal submission target:** January 13. **Go/no-go decision:** January 8 (`00-strategy-memo.md` §5).

**Owner key:** PL = program lead / Technical Director · TR = treasurer · BD = board · OPS / FAB = initiative leads.

---

## Week of December 20–27

- [ ] **TR:** send legal-entity and eligibility facts: exact legal name, EIN, IRS determination letter or Form 1023 status, Georgia standing, signatory. *Blocking.* (`templates/treasurer-data-request.md`)
- [ ] **PL:** email ARDC (giving@ardc.net) to introduce the project and ask: (1) how ARDC treats a pending 501(c)(3) application or a fiscal sponsor arrangement; (2) whether they will give pre-submission feedback; (3) the current form questions and word limits; (4) whether teaching encrypted Reticulum traffic over a 44Net Connect tunnel held by the club fits the 44Net acceptable-use policy.
- [ ] **BD:** authorize preparing the application. Agree in principle on the Program Director's rate and hours, and the conflict-of-interest procedure.
- [ ] **PL:** post the instructor call (`templates/instructor-recruitment-call.md`). Replies due January 5.
- [ ] **PL:** approach two or three experienced licensed operators about the adviser/trustee role (`templates/adviser-invitation.md`). Anyone already trustee of another club station cannot be trustee of a new one (97.17(d)); they can advise while another licensed member is trustee.
- [ ] **PL:** book a **remote exam session** (Technician + General) for January 2–4 via https://hamstudy.org/sessions/online. Register the FRN in CORES first (SSN required). Backup: Atlanta VE Team, **Sunday January 10, 12:00 PM, DeKalb-Peachtree Airport, 2000 Airport Road, Room 227** (free; bring photo ID and the FRN).
- [ ] **PL and OPS:** take an inventory of what Sandbox and members already own: radios, test gear, SDRs, LoRa boards, Raspberry Pis, monitors, server capacity for the observatory.
- [ ] **PL:** ask whoever taught past Reticulum classes for dates, attendance, materials and photos with consent. **If none exist, plan a pilot.**
- [ ] **PL:** ask who operates the "Sandbox Atlanta" NomadNet and propagation nodes and the "SandboxLoRav4" node, and check their configuration against the Part 15 policy.

## December 28 – January 3

- [ ] **PL:** request letters of support (`templates/letter-of-support-request.md`): a VE team, a radio club, the Georgia Tech ARC (W4AQL), an accessible venue. Letters due January 9.
- [ ] **BD/PL:** send the landlord the antenna request (`templates/landlord-antenna-request.md`). A response is *not* required before submission; the station design works without one.
- [ ] **PL:** request quotes for the largest estimated lines: an HRO Atlanta consolidated radio quote, an electrician for NEC 810 bonding, a programmable attenuator, PCB fabrication.
- [ ] **PL:** fix the small errors in the MeshChat tutorial and point Linux users to Sandbox's own builds.
- [ ] **Build maintainer** (if willing): update the MeshChat submodule to track upstream releases and add an MIT license file.
- [ ] **PL:** create the "Open Communications Lab" Open Collective project and start the member micro-campaign and in-kind pledge list (strategy memo §7).
- [ ] **PL:** take the exam (target January 2–4). Pay the $35 FCC fee in CORES as soon as the VEC files. The fee rises to $45 once FCC 26-85 takes effect (not before about January 21).

## January 4–8

- [ ] **TR:** confirm the financial figures and approve the wording in the evidence register §2.
- [ ] **PL:** collect instructor replies. Name only those who consent.
- [ ] **PL:** record the adviser's commitment and name, call sign and class.
- [ ] **PL:** run a reputational review: search "Sandbox Atlanta" as a reviewer would, and agree the organization description with the board.
- [ ] **January 8: go/no-go.** Check the six criteria (strategy memo §5). If no-go, re-plan for **April 1** and schedule the pilot workshop.

## January 9–13 (if go)

- [ ] **PL:** replace every [[bracket]] in `02-ardc-application.md`. Delete any sentence whose evidence is not verified.
- [ ] **PL:** update `budget/build_budget.py` with quotes, re-run it, and export `budget.csv` to XLSX.
- [ ] **Sandbox member (not the AI draft):** edit the application text for voice, clarity and brevity.
- [ ] **BD:** final review and approval. The signatory confirms.
- [ ] **PL:** check FCC ULS. If the license is granted, insert the call sign and class; if not, state "examinations passed [date], license pending."
- [ ] **January 13: submit** at grants.ardc.net and save the acknowledgement.

## After submission

- [ ] Form the **Sandbox Amateur Radio Club**: charter, officers, at least four members, club FRN. File the club call sign application through a Club Station Call Sign Administrator (ARRL VEC charges no processing fee; FCC fee $35, or $45 once FCC 26-85 takes effect).
- [ ] Prepare the ARRL Foundation application for the February 1–28 window (`04-arrl-foundation-application.md`).
- [ ] Send the ARRL Regulatory Information Branch the six questions in `08-regulatory-compliance.md` §10.
- [ ] Write to the Reticulum author about the research and dataset plans and the license's AI/ML condition (`08-regulatory-compliance.md` §9).
- [ ] Run the pilot workshop (W1) and document it, whatever the ARDC decision.
- [ ] Expect ARDC's decision about 2–4 months after the deadline. Plan for a project start around June 2027.
