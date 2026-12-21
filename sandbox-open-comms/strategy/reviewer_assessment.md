# Skeptical Reviewer Assessment (simulated ARDC Grants Advisory Committee read)

*This review was performed on `proposals/ardc_application_draft.md` v0.9 and the attached budget, using ARDC's published evaluation criteria. The reviewer persona is an experienced, volunteer, technically literate ham who has read hundreds of proposals, has limited time, and knows the makerspace precedents (including Bellingham's returned award).*

## 1. Scores (1 = weak, 5 = strong)

| Criterion (ARDC) | Score now | With pre-submission fixes | Reviewer's reasoning |
|---|:-:|:-:|---|
| ARDC goals (learning, experimenting, doing; open access) | 4 | 5 | Squarely on the Open Source Education priority; open licensing is excellent |
| Project design (people, expertise, time, structure, track record) | **2** | 4 | The plan is detailed, but track record and named people are mostly placeholders. Program lead has no license yet. Three components plus a multi-channel phase is a lot for a two-year-old, volunteer-run space |
| Budget (appropriate for outcomes; equipment choices) | 3 | 4 | Equipment is sensible and itemized. 44% to one coordinator is the sticking point. Many lines are "estimate" |
| Reach and impact | 3 | 4 | 55–70 learners for $67k is about $1,090 per learner. Open curriculum, datasets and replication help, but only if partners actually reuse them |
| Sustainability | 3 | 4 | Durable equipment and open materials are good. The host organization's own finances look tight on Open Collective |
| Community support | **2** | 4 | Growing membership is real evidence, but there are no letters yet |
| Geographic area | 3 | 3 | Atlanta is not obviously over-served by ARDC; not a low-income or international focus |
| Under-represented communities | 3 | 3–4 | A new audience for ham radio (makers, software, younger people) is credible. No data yet |
| Something special | 4 | 4 | Reticulum is unfunded territory. An open, cheap self-driving comms bench with an artifact-rejection benchmark is distinctive |

**Verdict as drafted: "Promising, not fundable yet."**

- If eligibility is unresolved: decline outright.
- If eligibility is resolved but the rest is unchanged: likely a request for more information, or a reduced award with personnel trimmed.
- With all fixes in §3: competitive for the Recommended amount.

## 2. Reviewer's comments, verbatim style, and our response

| # | Reviewer concern | Response and revision | Status |
|---|---|---|---|
| 1 | "I can't find this organization in IRS records. Is it a 501(c)(3)?" | Hard blocker. Obtain the determination letter, or ARDC's written acceptance of pending status, or a fiscal sponsor. The summary field now requires it. | **Open: Tier 1** |
| 2 | "Where is the evidence of the Reticulum workshops you mention?" | The draft no longer asserts them. It uses placeholders that must be filled with dates and attendance, or deleted. Verifiable facts lead: calendar, MeshChat pipeline, tutorial, membership growth. | Revised; evidence **open** |
| 3 | "$30k of $67k goes to the proposal author, who is about to take his Technician exam. Why him, and why so much?" | **Revised (D19):** the coordinator now has 480 h at $40/h, about 32% of the request. Delegated work is paid from a separate task-order pool. The coordinator can use it only through a disclosed, capped fallback (maximum share about 42%). Hours are tied to seven work packages. The title is *Program Coordinator & Research Lead*. The board sets rates with him recused. The application stresses that operating expertise comes from a named adviser and volunteers, and that his paid role is management and research. **Still needed:** CV facts (research and instrumentation experience), so the role reads as earned. | Revised; CV **open** |
| 4 | "Three projects in one. Can a volunteer hackerspace deliver all of this?" | The single-pathway framing and milestone table address this. Phase B now has an explicit scope-reduction rule. The Foundation scope ($47.7k) is documented if ARDC prefers a smaller first phase. Two maintainers per function. | Revised |
| 5 | "Your research questions about bandit link adaptation are not new." | Agreed: the novelty is not the algorithms. It is a low-cost, openly published, replicated measurement platform with pre-registered comparisons on real hardware, plus an artifact-rejection benchmark for automated experimentation. The draft says so and cites prior art (cognitive radio, bandit link adaptation, NVIDIA's lab). | Addressed |
| 6 | "Magnetic, optical, acoustic, why is this amateur radio?" | A paragraph was added: amateur LF/MF allocations (magnetic induction), allocations above 275 GHz (optical experimentation; **verify 97.301 wording**), acoustic as a teaching and artifact control. ARDC also states that funded projects are "not necessarily restricted to wireless technologies." | Revised; one verification **open** |
| 7 | "AI hype?" | Conservative design: the optimizer is primary, the LLM arm optional and audited. Rediscovery and planted-artifact tests. Pre-registration, negative results published, external review. No claims of discovery. | Addressed |
| 8 | "Encrypted mesh on ham bands?" | Explicitly excluded, with the rule citation. A regulatory boundary is built into the syllabus. | Addressed |
| 9 | "Antennas on a leased third floor?" | Portable base case plus Plan A pending a landlord letter. Budget shows both. | Landlord letter **open** |
| 10 | "Is this paying the rent for a struggling space?" | Text now says the grant does not fund general operations. Only a proportional facility share sits inside the 10% indirect rate, and members bear the rest. Facility allocation method is in the workbook. | Revised |
| 11 | "Too many 'Estimate' lines." | Get quotes or saved carts for every item over $250 before submission. Verified prices are already used for the SDRs, attenuators and RTL-SDR. | **Open** |
| 12 | "No letters of support." | Outreach drafts are ready for ARC, GT ARC, the library, makerspaces and a GT/GTRI researcher. Ask for specific commitments. | **Open** |
| 13 | "Who verifies license outcomes?" | ULS verification with consent; referrals versus attempts versus licenses defined separately. | Addressed |
| 14 | "The space isn't accessible." | Three sessions at an accessible venue, a mobile kit cart, and remote station access supervised on site. | Addressed (venue confirmation **open**) |
| 15 | "Is the MeshChat work actually yours?" | Described accurately as release engineering and packaging. **Fix the repository before submission:** add a LICENSE, correct "nightly" to weekly, update the submodule to upstream v2.4.0, and add a second maintainer. | Fix **open** |
| 16 | "The program lead's public calendar has a lot of non-technical events." | Give the Lab its own program page and repository. Keep the application focused on the program's own record. | Recommendation |

## 3. Pre-submission fix list (in priority order)

1. 501(c)(3) proof, or ARDC confirmation of pending status, or a fiscal sponsor.
2. Board resolution: authorization, signatory, compensation decision with recusal, conflict-of-interest policy.
3. Evidence pack for prior workshops (or remove the claims).
4. Austin's CV facts and license (after 10 Jan exams).
5. Signed adviser commitment; at least two instructor commitments; a replicator commitment.
6. At least two letters with specific commitments (ARC or GT ARC, plus library or makerspace).
7. Landlord letter, or formal adoption of the portable base case.
8. Pilot demonstration plus independent reproduction (one page plus plots).
9. Quotes for items over $250; finish the equipment inventory and delete lines for items already owned.
10. MeshChat repository hygiene (LICENSE, README, submodule, second maintainer).
11. Program page on sandboxatl.org linking the curriculum repository and calendar.
12. Re-run this review on v1.0 and cut anything not tied to a deliverable.

## 4. Things a reviewer will not see but we must get right

- **Public-support test.** CPA review before accepting a large private-foundation grant.
- **Payroll set-up and GA DOL employer registration** before month 1.
- **Restricted-fund ledger and approval thresholds** in place before funds arrive.
- **Insurance confirmation**, especially for events with minors and for an equipment rider.
- **Consistency.** The work, the reports and the published outputs must match what the application says.
