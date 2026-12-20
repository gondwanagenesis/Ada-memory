# Strategy Memo: Sandbox Open Communications Lab

**To:** Program lead, Sandbox board, treasurer
**Date:** 2026-12-20
**Status:** Internal; not for submission

---

## 1. Bottom line

1. **The program fits ARDC well.** ARDC's published priorities name three things that match this program:
   - hands-on projects for "radio clubs and **maker organizations**";
   - an "Open Source curriculum: incorporating amateur radio into computer networking and computer programming, ideally integrating the utilization of 44Net address space";
   - "projects that introduce new audiences to amateur radio, such as those in makerspaces."

   We found no ARDC grantee in metro Atlanta and no ARDC grant for Reticulum work.
2. **Eligibility will decide the timing.** ARDC funds US 501(c)(3) public charities, or others through a 501(c)(3) fiscal sponsor. We found **no public evidence** that Technology Empowerment Lab, Inc. holds an IRS determination. It does not appear in the IRS Business Master File or Pub 78. A Form 1023 fee was paid in late 2025, and the website dropped its "recognized 501(c)(3)" wording in October 2025. **Resolve this before anything else.**
3. **The public record does not support several claims in the original brief** (§3). The application can still say Sandbox has momentum, but it must point to the momentum that actually exists:
   - fast membership growth;
   - a busy calendar of free technical events;
   - a two-day security conference;
   - real self-hosted infrastructure;
   - a published Reticulum tutorial with a public Reticulum page (plus, pending confirmation of the operator, propagation and LoRa nodes);
   - an automated MeshChat build pipeline.
4. **Recommended request: $49,488 for 12 months**, one proposal with three components, plus a **$2,109** ARRL Foundation request, with no item requested from both funders. The fuller ambition (rooftop station, closed-loop AI experimentation at scale, a train-the-trainer program) goes into an explicit Phase 2 roadmap.
5. **Timing.** Submit January 15, 2027 **only if** the go/no-go criteria in §5 are met by January 8. Otherwise submit April 1, 2027 with a documented pilot workshop, which will be a stronger application.

## 2. Note on the brief

The master prompt arrived cut off at exactly 20,000 characters, mid-sentence in "Regulatory separation" under Component 2. Everything after that point never arrived. That likely includes the detailed Component 3 description, personnel, total budget, timeline, ARRL Foundation scope and deliverables. **This package builds those parts from the framing that did arrive.** Please send the rest of the prompt, split into messages under 20,000 characters, and the package will be reconciled with it.

## 3. What the research changed

| Brief said | Public record shows | What to do |
|---|---|---|
| Previous Reticulum classes are "among the strongest foundations" | **No public trace** of any Reticulum, MeshChat or LoRa class: not on the calendar (131 events), Mastodon, Meetup, Open Collective or wiki | If classes happened, **document them now**: dates, headcount, instructors, materials, photos with consent. If not, drop the claim and run a pilot (§5). |
| Reticulum classes may have raised money ("early investment") | No Reticulum, class or workshop transactions in the ledger | Don't claim it. Create genuine early investment instead (§7). |
| MeshChat: 13 releases incl. Dec 14, 2026 | **Correct**: 13 releases, about 300 downloads (280 earlier on Dec 20, 306 later that day). But they are **automated rebuilds of upstream**, with no source changes, pinned to an April 2026 upstream commit | Describe accurately as "an automated, self-hosted build pipeline." Improving it is a cheap, concrete deliverable. |
| `radio-design-stuff` is radio design | It is **branding artwork** for Sandbox Radio, an internet music stream | Don't cite it. Make sure reviewers don't confuse "Sandbox Radio" with the amateur station. |
| PCB workshop, $150/$75/reduced | The listing exists; **0 tickets sold** on Open Collective; not on the calendar | Ask whether it ran. Otherwise cite only the pricing model. |
| ~$149,373 inflows | Includes a $64,265 opening balance moved onto the platform; earned income since Dec 2024 is about **$93,800** | Use the approved wording in the evidence register. |
| ~$60,121 annual budget | That is Open Collective's automated **income estimate**. 2026 expenses were about $68,400 against about $48,500 income. | Never call it a budget. |
| ~$1,000 conference-fund transfer to Fabrication/Ops | **Verified, but to Ops only** (from the CounterSpy Conference project, May 2025), unspent | Fine to cite accurately. |
| Third floor, no wheelchair access | **Confirmed** on Sandbox's own homepage | Address it with the portable and partner-venue plan. |
| Friday 6 PM open house | **Confirmed**, current | Cite it. |

**Strengths the brief did not mention, which belong in the application:**

- **Membership momentum:** 47 monthly supporters ($3,090/month), up from 27 a year ago and 12 at opening. 94 distinct people have contributed online.
- **A busy calendar of free technical events since 2025:**
  - Digital Security Clinics;
  - Repair Days;
  - a biweekly sysop meetup;
  - CTF/OWASP Atlanta, ATL2600, a Linux Transition Workshop and soldering workshops.
- **CounterSpy:** a two-day public security conference held at Sandbox in April 2025 (verified).
- **Real self-hosted infrastructure:** Forgejo with CI runners and a container registry, wiki, Nextcloud, single sign-on, and a donated 42U rack.
- **Live Reticulum presence:** a public NomadNet node and an LXMF propagation node, plus a LoRa node at Sandbox's location on the independent rmap.world map.

## 4. Recommended framing

> **Sandbox has already built the hard parts of a community communications lab:** a 24/7 member-run facility, a fast-growing technical community, a track record of free public technical education, self-hosted infrastructure, and an early Reticulum network presence. **What it lacks is the radio layer:** a station, licensed operators, and a structured path that takes people from decentralized networking into amateur radio and open research. ARDC's support adds that layer and turns scattered member activity into a permanent, open, reusable program.

This keeps the "accelerating demonstrated momentum" framing from the brief, but anchors it in verifiable facts. **Amateur radio is presented honestly as the new element.** That is a strength here, because ARDC explicitly wants to bring makerspace audiences into the hobby.

**Name.** Use **"Sandbox Open Communications Lab."** It is professional, broad enough for the three components, and avoids sensational wording.

- Always identify the applicant as **"Sandbox, a program of Technology Empowerment Lab, Inc., Little Five Points, Atlanta."** An unrelated "Sandbox ATL" exists, and "Sandbox Radio" is the internet stream.
- Avoid "Autonomous" in the title. Describe Component 3 as **"automated, reproducible experimentation with AI-assisted analysis"** (see `07-research-program.md` §2).

## 5. Eligibility and the January 15 go/no-go decision

### Eligibility decision tree

| Situation | Path |
|---|---|
| TEL holds an IRS determination letter showing 501(c)(3) **public charity** status | Apply directly. Attach the letter. Check the public-support-test effect of a $50K private-foundation grant with the treasurer, as ARDC advises. |
| Form 1023 is pending | Email ARDC (giving@ardc.net) **this week** and ask how it treats pending applications. Options: a fiscal sponsor for this grant, or waiting for the determination. Do not submit as if exempt. |
| No application on file, or status unclear | A 501(c)(3) fiscal sponsor is required. ARDC "usually cannot find a fiscal sponsor for you." This takes weeks to arrange, so plan for April 1. |

### Go/no-go criteria for January 15 (decide by January 8)

1. Eligibility is documented, or ARDC has confirmed in writing how to proceed.
2. The board has authorized the application and the budget, with a named signatory.
3. The treasurer has confirmed the financial figures and the legal-entity details.
4. An experienced licensed adviser or trustee has agreed to be named.
5. At least two letters of support have been received, ideally a VE team or radio club plus an accessible venue.
6. Quotes have replaced the largest estimated budget lines.

**If any of 1–4 fails, target April 1, 2027.** Use the extra ten weeks to:

- run a **self-funded pilot workshop** (W1, Reticulum first steps) with documented attendance and feedback. This turns the biggest evidentiary gap into the strongest evidence;
- have the Technical Director licensed and the license visible in ULS;
- form the club and file for a club call sign;
- get a written landlord response on antennas;
- launch the early-investment campaign (§7).

**Recommendation.** Prepare everything now for January 15, but treat April 1 as the likely better submission unless eligibility documentation and records of past Reticulum classes surface in the next two weeks. A complete application in April beats a weak one in January. ARDC has four deadlines a year.

## 6. Request size and structure

**$49,488 for 12 months** (detail in `03-budget.md`):

| Line | Amount |
|---|---|
| Personnel | $16,380 |
| Education | $13,438 |
| Station | $9,347 |
| Laboratory | $4,480 |
| Other direct | $1,345 |
| Indirect (10%) | $4,499 |

Why this size:

- **Benchmarks.**
  - ARDC's median grant was about $19K in 2025 and about $17K in 2026; about 30% of proposals were funded in 2025.
  - Single-purpose makerspace station grants were $11K–$19K: 801 Labs $10.9K, Boston ARC with Artisan's Asylum $19.3K, Artisan's Asylum $19.1K.
  - Multi-component education programs reached $25K–$46K (for example, New England Sci-Tech $29.9K–$42.6K as a repeat grantee, and the SCDC Youth Electronics Academy $46.3K). Infrastructure projects ran higher (Computer Deconstruction Lab, $88.7K).
  - A first-time makerspace grant of $62.8K (Bellingham, 2021) was largely returned unspent.
- **≤ $50K** keeps the award inside ARDC's published small-grant terms. It is also already "substantial" at about 2.5 times the median.
- **Three components, with stage-gating.** The station and education program are delivered first. The laboratory is scoped to three core features (receive-only observatory, conducted testbed with sweep runner, measurement protocol and datasets), matching ARDC's stated preference for tightly scoped R&D. Testbed sweeps use classical experiment design. Machine-learning analysis of observatory data is a year-one stretch goal (the Reticulum License restricts ML on Reticulum-generated data), and closed-loop experimentation at scale is Phase 2.
- **ARRL Foundation, $2,109:** training and APRS handhelds, 2 m antenna-building materials, license manuals and exam-session supplies. No item is requested from both funders. Apply in the February 1–28 window, or June 1–30 if you want to cite the ARDC decision.

## 7. Build genuine "early investment" now

The brief hoped to show early financial support. The ledger doesn't support that claim, but it can become true within weeks:

1. **Create an Open Collective project, "Open Communications Lab,"** under Sandbox, with a modest goal (for example $1,000) for starter supplies: a few RNode boards, coax, a pilot-workshop budget.
2. **Run a short member campaign** and record **in-kind pledges** (radios, test gear, monitors, servers) in a written inventory.
3. **Run the pilot workshop** with this money, and document attendance and feedback.

This gives ARDC "community support" evidence and gives the ARRL Foundation the "evidence of other successful fundraising" it asks for.

## 8. Strengths to lead with

1. **New audiences.** Sandbox's members and event-goers come from software, security, sysadmin and maker backgrounds, the people ARDC wants and traditional clubs rarely reach.
2. **Networking to radio.** A curriculum that starts with decentralized networking (Reticulum, MeshChat, 44Net) and leads into licensing and digital amateur radio. This is ARDC's stated curriculum priority, and it fills a gap: we found no open curriculum that does this.
3. **Openness by default.** Self-hosted Forgejo; materials under CC BY-SA; code under MIT; datasets under CC BY with DOIs; a public web SDR.
4. **Reproducible measurement.** A conducted testbed and a receive-only observatory produce public data on Reticulum and LoRa performance in a dense urban setting, where little open data exists.
5. **Compliance done carefully.** The encryption separation, Part 15 configuration register, control-operator interlocks and published regulatory opinion show reviewers a team that understands the rules.
6. **Geography and access.** No ARDC grantee in metro Atlanta has been identified, and accessibility is planned for from the start.

## 9. Weaknesses and how the application handles them

| Weakness | Mitigation in the package |
|---|---|
| No amateur radio history at Sandbox | Present radio as the new layer. Recruit an experienced adviser/trustee. Name letters of support from established clubs or VE teams. |
| Technical Director newly licensed (pending) | State the license status honestly. The adviser covers experience. The program never depends on one person. |
| Operating deficit in 2026 (about −$20.9K) and a declining balance | The grant does not depend on Sandbox cash. The application shows growing member support. Sustainability relies on a sliding-scale model and diverse funders. **The board should have its own answer ready** about the 2027 budget. |
| Eligibility unconfirmed | Resolve first (§5). |
| Facility not accessible | Portable kits, ≥ 3 partner-venue sessions, remote web SDR and Reticulum access. Disclose it plainly. |
| No antenna permission | A no-rooftop station design. Rooftop deferred to Phase 2, pending written approval. |
| Regulatory complexity (encryption, Part 15 LoRa, paid instructors, automation) | `08-regulatory-compliance.md`, plus a budgeted, published regulatory opinion. |
| Scope (three components) | Stage-gated plan, tightly scoped lab, explicit Phase 2. |

## 10. Due diligence before submission

- **Public profile.** Reviewers will search "Sandbox Atlanta." Before submitting, review what they will find (press coverage, wiki pages, social accounts). Decide with the board how to describe the organization, and make sure the public website clearly presents the education mission. Keep the application language strictly program-focused and nonpartisan.
- **Existing LoRa node.** Review the configuration of any LoRa node Sandbox already operates against the program's Part 15 policy (500 kHz bandwidth or §15.249 power; `08-regulatory-compliance.md` §2) before citing it.
- **Tutorial fixes.** Correct the small errors in the MeshChat tutorial ("4 interfaces" lists three) and point Linux users to Sandbox's own builds before reviewers read it.
- **Build-pipeline fixes.** Update the MeshChat build pipeline so it tracks upstream releases (it currently misses upstream v2.4.0 and later) and add a license file. This is quick and visibly improves the evidence.
- **AI-drafted text.** ARDC explicitly asks applicants to edit AI-assisted text for "clarity, brevity, and accuracy." Have a Sandbox member who knows the program edit the final text in their own voice.
- **Early contact.** Email ARDC's grants team (giving@ardc.net) before submission. They offer pre-submission feedback, and the eligibility question needs their answer anyway.

## 11. What happens next

See `09-action-checklist.md` for the dated checklist. The five most urgent actions, this week:

1. Treasurer: send the legal and eligibility details (`templates/treasurer-data-request.md`).
2. Email ARDC about eligibility and pre-submission feedback.
3. Board: authorize preparing the application.
4. Send the instructor call and approach two or three experienced licensed operators about the adviser role. A person who is already trustee of another club station cannot be trustee of a new one (47 CFR 97.17(d)), so the trustee may need to be someone else.
5. Technical Director: book a remote exam session for January 2–4 (the PDK in-person session on January 10 is the backup).
