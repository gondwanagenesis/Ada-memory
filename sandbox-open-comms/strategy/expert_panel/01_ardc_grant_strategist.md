# Review 01: ARDC grant strategist (independent read of draft v1.0)

*22 Dec 2026. Read against ARDC's criteria, the 439-award history, the budget workbook and the evidence dossier. I did not read the other notes in `strategy/`.*

## 1. Verdict

The idea fits ARDC: open curriculum, 44Net and a makerspace audience is its Open Source Education priority. The applicant is real and careful about compliance. But it asks for too much, too early.

- **Size:** $68,800 is about 1.4× Sandbox's 2026 recurring income (~$48.6k), and this would be its first grant.
- **Precedent:** only 24 of 123 awards in 2025–26 were ≥$50k (median $18k); makerspace awards have a median of ~$28k. Bellingham, the one first-time makerspace award above $60k, returned $45,378.

**(a) Blanks filled modestly:** most likely a request for more information, then a reduced award of $35–50k (station, curriculum, cohorts; less coordinator pay and research). Full funding: roughly 1 in 10.

**(b) Blanks empty** (tax status, licensed lead, landlord, letters): declined or held as ineligible. Don't submit in that state. ARDC reviews quarterly, so waiting one cycle is cheaper than a weak first impression.

| Criterion | Filled | Empty | Reason |
|---|---|---|---|
| ARDC goals / open access | 4 | 3 | Learning, Doing, 44Net; licensing and DOIs exemplary |
| Project design | 3 | 1 | Measurable, but five workstreams on ~9 h/week; no named ham |
| Budget | 2 | 2 | Itemized, but 62% personnel, ~$4,600 per new license |
| Reach & impact | 3 | 2 | ~60 learners and ≥15 licenses is modest for the money |
| Sustainability | 2 | 2 | Host runs a ~$20k/yr deficit; $1k pledge not yet adopted |
| Community support | 3 | 1 | Strong members; no letters, no ham-club role |
| Geography | 4 | 4 | Atlanta appears unfunded (check Forsyth County, §6) |
| Under-represented | 3 | 3 | Makerspace audience, ~46% low-income dues; no targets |
| Something special | 3 | 2 | Mesh-to-ham bridge plus replicated bench; "self-driving"/multi-channel/LLM reads as hype |

## 2. Top 5 strengths

1. Exact fit to ARDC's own examples: amateur radio in networking and programming, 44Net, makerspaces engaging their communities.
2. Verifiable technical culture: self-hosted forge and CI, 13 MeshChat builds, public ledger, monthly contributors up from 23 to 40–46.
3. Honest metrics: places vs. attendance; referrals vs. attempts vs. ULS-verified licenses; failures reported. This is what the 2026 GET report rewards.
4. Regulatory literacy: §97.113 encryption and pay lines, club call via an administrator, NEC 810, RF exposure.
5. Budget craft: sourced prices with tax and shipping, a facility-share method, no ARRL double-funding, 10% indirect.

## 3. Top 8 weaknesses (ranked)

1. **Eligibility (blocker).** The applicant is not in Pub 78 or the EO BMF, and ARDC funds only 501(c)(3)s or sponsored groups. Email giving@ardc.net now with the 1023 receipt; line up a fiscal sponsor.
2. **No licensed ham in charge (blocker if empty, major if filled).** The paid lead is newly licensing with no RF record; station manager, adviser, VE team and control operators are placeholders. That fails "people, expertise". BARC/Artisan's and HacDC were led by licensed volunteers.
3. **Partners without letters (major; blocker if none).** Six partners named, none confirmed. ARDC calls letters "important" for county bodies (the library) and schools (Georgia Tech).
4. **Size vs. track record (major).** 2025–26 education awards above $40k went to institutions (KNUST, Harbor Creek SD) or repeat grantees (NEST, SCDC, JARL Kyoto phase 2).
5. **Personnel (major).** $42.5k (62%). A paid community-education coordinator has no visible precedent; SCDC's part-time instructor is the closest. The disclosed "fallback" to 42% invites the question it means to answer. ARDC: "use volunteer labor when appropriate."
6. **Scope and research overclaim (major).** Research is ~26% (~$17.7k) of an Education request. Phase B and the LLM arm have weak ham relevance, and "deviation from established physics" reads as fringe. RQ1 on a cabled white-noise link is largely answerable from theory. Component C is a quarter of a 3,700-word draft.
7. **Thin audience evidence (major).** No mesh, Reticulum or radio event has ever appeared on the calendar, and there is no workshop record. At ~$4,600 per license (BARC/Artisan's: 29 on $19.3k), GET's "high cost per participant" penalty applies.
8. **Host finances and facility (major).** 2026: ~$69.4k of expenses vs. ~$48.6k of income; reserves fell from ~$65.5k to ~$41.5k. There is no landlord status, which ARDC wants settled in advance. The draft links the ledger but never addresses the deficit.

## 4. Specific edits

**Narrative**
- Delete the line-3 status header and all `strategy/` references.
- **§1 "[■ If documented…]":** delete unless records exist. Instead run Workshop 1 free in January and report: "On __ Jan 2027, __ attended a free pilot; __ were new; __ joined the license list."
- **§2 "Nobody shows them … on the air."** → "Few have seen what a license adds: more spectrum, HF range, and amateur networks like AREDN, APRS and 44Net. Few know why encrypted tools like Reticulum stay on unlicensed links."
- **§2 "gap for experimenters" paragraph** → "Hams compare modes on the air, where conditions never repeat. We found no open, sub-$1,000 cabled bench that runs such tests automatically and is checked by an independent copy. We will build one and teach with it."
- **§2 "…which members' dues and a sublease cover."** → "…which dues, a sublease and reserves cover. The 10% indirect carries only the program's ~$4,500 share of space, plus admin." Add one true sentence on closing the gap.
- **§3.2 session 7** → "From mesh to ham: Part 97, AREDN and licensed-mode mesh." AREDN is ARDC-funded and missing from the draft.
- **§3.4 "Phase A is conducted only, behind…"** → "Phase A is fully cabled; nothing radiates. A licensed supervisor holds a transmit-enable switch."
- **§3.4:** delete Phase B, the multi-channel rationale, the 97.301 placeholder, the LLM arm and the "deviation from established physics" bullet. Roadmap: "Year 2, if justified: multi-site replication; bench tests of open amateur modes (M17, 9600-baud packet)."
- **§5:** cut "almost word for word". "costing under $1,000 per copy" → "whose core parts cost under $1,000, excluding the host".
- **§5 Geography** → "We found no ARDC award to an Atlanta recipient in 2019–2026. Nearly half of 2026 dues were paid at the low-income rate."
- **§3.8:** change "has committed" to "will vote on __" until minuted.
- **§8.1:** replace "Coordinator fallback, disclosed" with "We will seek ARDC approval in advance for any change over $5,000 or 5%, or to the coordinator's hours."
- **Voice:** reads AI-polished (self-scoring, aphorisms, bullets everywhere, no person in it). ARDC warns about AI drafts. Add 100 first-person words from Austin and the station lead.

**Budget (Recommended sheet)**

| Change | Amount |
|---|---:|
| Delete 12 Multi-channel lines + shipping | −$2,477.82 |
| Delete bench mini-PC (use inventory) | −$490.05 |
| Coordinator 480 → 280 h, bench software budgeted openly | $19,200 → $11,200 |
| Employer costs | $2,487.30 → $1,875.30 |
| Delete research-software and station-tech pool lines | −$4,000; −$1,400 |
| Instructors: 12 × $300 lead + 12 × $100 assistant | $7,200 → $4,800 |
| Curriculum authoring 60 → 80 h | $2,400 → $3,200 |
| No landlord letter: delete roof HF antenna and mount | −$598.95 |

Result: direct $43,945 + 10% indirect = **$48,350**.

**Workbook:** attach one scenario only. Delete "Request per distinct learner". Fix the "Director rate $48/h" and "director wages" labels. Remove the `strategy/` pointer.

## 5. Questions a reviewer would ask

1. Determination date, or 1023 filing date plus a sponsor? Public-support test impact?
2. Who is the licensed station lead, licensed how long, signed up?
3. Has Sandbox ever run a mesh or radio session? How many came?
4. Antenna permission? If denied, is HF limited to parks?
5. What is Austin's RF or instrumentation experience? Why does the research lead out-earn all instructors?
6. What do magnetic, optical and acoustic channels give a ham?
7. Why ~$4,600 per new license?
8. Whose 44Net Connect account do unlicensed learners use?
9. Where do graduates operate afterward?
10. Lease term and deficit: what happens to the station if Sandbox moves?
11. How independent is the replicator?

## 6. Factual errors, inconsistencies, unverifiables

- "Dues and a sublease cover" costs: the 2026 ledger shows a deficit.
- "$1,000 committed": not adopted.
- RQ numbering runs RQ1, RQ2, RQ4; the budget cites RQ4–5; the research plan's RQ3 is the LLM arm.
- "Red Pitaya … about $1,200 each": the kit is $470; $1,200 is the per-node total.
- "Under $1,000 per copy" applies only to core parts (~$880).
- Dataset 1 is at MS2 (M5) here but MS3 (M8) in the implementation plan. Pre-registration (M6–8) comes after Dataset 1.
- Take-home kits: 24 in the budget, 30 in the evaluation plan.
- "Repair days": one in 2026 (five in 2025).
- Forsyth County AuxComm ($50,080, May 2026): its ARDC page names no state, and Georgia has a Forsyth County. Verify.
- MeshChat repo (§8.4 link): no LICENSE file; README says nightly, cron is weekly; pinned to v2.3.0 although v2.4.0 shipped; one committer.
- The ARRL manuals request is due in the June 2027 cycle, close to cohort 1.
- Unverifiable now: 501(c)(3), workshop history, landlord, partners, VE team, venue.

## 7. Recommended amount and scope

**$48,350 for 12 months, as Phase 1.**

Scope: 12 workshops, two cohorts with on-site exams, the station, the Phase A bench with independent replication (two datasets, two teaching labs) and 12 modules. Phase B and the LLM arm move to Year 2.

- It is ~1.0× annual income, not 1.4×.
- It sits beside NEST ($42.6k) and SCDC ($46.3k), above the makerspace median; the station and open curriculum justify the gap.
- It keeps the license cohorts, which the workbook's $45.9k "Foundation" scenario wrongly cuts.
- The coordinator falls to ~27%, with honest hours and no fallback.
- It mirrors the phasing of JARL Kyoto ($26.7k, then $76.7k) and SETI ($99k, then $195k). A strong final report is the route to more paid hours.

**Floor:** ~$35k if letters and named hams stay thin (drop bench B and the replication; coordinator 200 h). With a fiscal sponsor, raise indirect for its fee (≤20%).
