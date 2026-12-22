# Panel review 05: Education, outreach and evaluation

*Reviewer: STEM/makerspace education specialist and program evaluator. Independent review of ARDC draft v1.0 and its supporting files, 2026-12-22.*

## 1. Verdict and scores

**Verdict: revise before submission; fundable once fixed.** The definitions beat most ARDC education applications, and making everything free is what reviewers reward. But the funnel runs backwards, no target has a baseline, and the license numbers are about a third too high. All three are fixable by January 15.

| Dimension | Score | Why |
|---|---|---|
| Curriculum design | 3 | Good practical checks; broken sequence; overloaded sessions |
| Feasibility of targets | 2 | No baseline; assumes 92% of cohort seats sit the exam |
| Outreach / equity | 2 | Channels listed, but no tactics or commitments |
| Accessibility | 2 | Candid, but the full pathway still needs the stairs |
| Evaluation rigor | 3 | Good definitions; gaps in linkage, verification and timing |
| Sustainability | 2 | Cohorts stop after the grant |
| Replicability | 3 | Good module structure; untested, with no named partner |

## 2. Top 5 strengths

1. **Definitions that resist inflation.** Places, attendances, distinct and repeat learners, attempts and licenses verified in ULS (the FCC licence database) are counted separately. Most comparable awards report no outcomes at all.
2. **Everything is free, fees included.** That matches the GET report's "provide everything a participant needs".
3. **The encryption boundary is taught, not just obeyed.** Encryption is fine on Part 15 links and banned on ham bands (§97.113(a)(4)), a lesson that sticks with security people.
4. **Observable practical checks**, with a sound target: "≥ 70% pass".
5. **Real evidence of economic access.** 200 of 432 dues payments in 2026 were at the low-income rate, and partner groups already meet on site.

## 3. Top 8 weaknesses, ranked

1. **Blocker: the funnel runs backwards.** Sessions 1–6 never mention amateur radio. The bridge session (7) and the study jam (10) fall in M6–M10, but cohort 1 runs M3–M5. 44Net also comes before anyone is licensed. The plans also disagree on when the first accessible session happens (M3 or M6–M8).
2. **Blocker: no baseline.** No past event has a headcount, and no Reticulum workshop is documented. "Many already run mesh networks" is unsupported, since the 306 MeshChat downloads are global. Costs read as about $1,150 per learner and $4,600 per license. Comparables: SCDC about $124 per learner, BGDE about $500 per learner, BARC/Artisan's about $665 per license.
3. **Major: the license targets are unrealistic.** Twenty-two attempts from 24 seats means 92% of seats sit the exam. Free classes typically lose 20–40% of registrants before the first session, and 15–25% more after that. The ARRL draft promises 15 attempts and 10 licenses from the same cohorts. Cohort 2's 3-month follow-up falls after the grant ends.
4. **Major: several sessions don't fit 3 hours.**
   - Session 5 (gateway, IP, 44Net, fault-finding) holds two sessions' worth of content.
   - Session 4 shares two NanoVNAs among 8–10 people, giving queues of more than an hour, and indoor RSSI mostly measures multipath.
   - Session 8 puts 10 people on one or two rigs.
   - Labs 11–12 need bench B, which will be off-site.
   - Session 3 teaches soldering only after session 2 has built the node.
5. **Major: "Reticulum first" is a narrow door.** Laptops, `rnodeconf`, identities and transport nodes make a hard first evening, and radio waits until session 7. Reticulum works better as step two.
6. **Major: the accessible sessions don't form a pathway.** Someone who cannot climb stairs gets sessions 1, 7 and 10, but no build, antenna or on-air session. A kit cart cannot go down three flights, and remote operation from the library is untested.
7. **Major: outreach is a list, not a plan.** No partner is confirmed, and none has a specific ask or target. "Younger" and "under-represented" are never defined. Food, transit and timing are not addressed, and reimbursing fees "after licensing" deters low-income learners.
8. **Major: the evaluation has holes.**
   - No persistent ID links records.
   - One sign-in can't verify 75% attendance.
   - A "referral" is easily inflated.
   - Prior ham exposure, the core claim, is an optional demographic.
   - There is no complementary suppression.
   - The counts only add up if cohort sessions are included: 20 repeaters × 3 = 60 of 85 attendances, leaving 25 for the other 35–50 learners.

Minor: cohorts end with the grant. Background checks are only "recommended", even though minors take home encrypted messengers.

## 4. Specific changes

### 4.1 Re-sequenced curriculum (11 modules plus a study-hall guide)

| # | Module | Month | Notes |
|---|---|---|---|
| 1 | **What's in the air?** ADS-B, APRS, repeaters and FT8 on a $30 SDR | M3; M7 at library | Receive-only; ham signals on day one (801 Labs, TOBB and NEST precedent) |
| 2 | **Off-grid messaging:** build an RNode | M3; M6 at library | Pre-imaged laptops; spare boards pre-flashed |
| 3 | **From mesh to ham:** Part 97, the license, the station | M4, library | Learners book exams; feeds cohort 1 (M4–M5) |
| 4 | **Antennas you can measure:** 915 MHz antenna, NanoVNA, basic soldering | M4 | Pre-cut parts; ≥ 1 VNA per 3 learners |
| 5 | **Reticulum networks:** transport, paths, a planted fault | M5 | Old 1 plus half of old 5 |
| 6 | **On the air (supervised):** FT8 / APRS / logging rotation | M5–M6 | Contacts pre-arranged with the Atlanta Radio Club |
| 7 | **A community mesh, measured** | M6 | Unchanged |
| 8 | **Packet and APRS on a Pi** (Direwolf), plus an open-source fix | M7 | Replaces generic open source |
| 9 | **Your first 44Net tunnel** | M8 | Licensed learners pair with unlicensed ones |
| 10–11 | **Advanced labs** | M9–M10 | 4 seats × 2 runs, or recorded IQ data plus one bench |
| — | **Monthly volunteer study hall** | M3–M12 | Replaces paid session 10 |

This makes 13 deliveries, about $600 more. Soldering practice moves to Repair Days. Learners keep their node once they pass the build and antenna checks.

### 4.2 Targets

| Metric | Draft | Recommended | Reasoning |
|---|---|---|---|
| Places / attendances | 116 / ≥ 85 | ~130 / ≥ 85 | 16 seats for modules 1 and 3; over-register 1.4× against 30–50% no-shows |
| Distinct learners, de-duplicated | 55–70 | **≥ 50** (expect 55–65) | ~1.6 workshops each, plus cohort-only learners |
| Repeat learners (≥ 3 sessions, any kind) | ≥ 20 | ≥ 15 | Mostly cohort completers |
| Nodes | ≥ 40 | ≥ 30 | Only build sessions produce nodes |
| Enrolled / attempts / licenses | ≥ 30 referrals / ≥ 22 / ≥ 15 | ≥ 32 / ≥ 16 / **≥ 12 (stretch 15)** | 16 enrolled → ~11 start → 8–9 sit → ~85% pass per cohort, plus self-studiers |
| New control operators | ≥ 3 | ≥ 3, including assistants; ≥ 1 a graduate | Cohort 2 licenses too late to train |
| On air within 60 days of license | — | ≥ 60% | Retention measure |
| "Radio Friday" demo visitors | — | ≥ 100, counted separately | Cheap reach |

Bring the ARRL draft into line. In the narrative, state the education-only cost: $18,332, about $300 per learner before coordinator time.

### 4.3 Evaluation instruments

- **Linked records.** One learner code across sign-ins, rosters, the station log and exam records.
- **Core intake** (not optional demographics): prior license, radio and LoRa experience, Linux comfort (1–4), referral channel, goal.
- **Attendance** = a sign-in plus a completed check or a sign-out.
- **Skills:** score practical checks as independent, with help, or not yet. Use a retrospective pre/post confidence item on the exit card. For cohorts, record HamStudy practice-exam scores at sessions 1 and 4.
- **Exams.** Take attempts from VE rosters (with consent). Check ULS at M12. Follow up at 30 and 60 days.
- **Reporting:** partner-specific sign-up links, complementary suppression of small cells, and published instructor timing logs. Include an interim funnel table; if fewer than 8 cohort 1 members sit the exam, move cohort 2 to weekends.

### 4.4 Outreach tactics (no invented demographics)

- **Co-hosted sessions:** module 2 with Atlanta Women in Cyber; an SDR "signal hunt" CTF with OWASP and ATL2600.
- **Students:** W4AQL, Georgia State and Atlanta University Center CS and engineering groups, and NSBE and SWE chapters. Time the cohorts to the September–October and January–March semesters.
- **Practical:** library co-promotion, food, MARTA directions, weekend sessions, and FCC fees paid up front.
- **Process targets:** at least 4 co-hosted sessions and at least 30% of registrations through partner links. Report demographics only as collected.

### 4.5 Accessibility, safeguarding, sustainability, replication

- **Accessibility.** Offer every stage at an accessible venue. Store kits off-site, test remote operation over a cellular hotspot by MS1, and caption screencasts.
- **Safeguarding:** in Year 1, under-18s attend with a guardian. Require background checks for supervisors. Adults and minors do not exchange LXMF (Reticulum messaging) addresses, and youth sessions are never held alongside adult events. ULS publishes licensees' mailing addresses, so tell learners a PO box is acceptable (verify this).
- **Sustainability:** two volunteer-taught cohorts a year with a partner VE team, four pay-what-you-can starter workshops, a train-the-trainer session in M11, and a phased Year 2 (as NEST and SCDC did).
- **Replication:** publish a "starter track in a box" (disk image, cost per site, a facilitator guide with real timings, and the evaluation toolkit). A named partner runs modules 1–2 in M9–M11 using a fidelity checklist and the same exit card.

### 4.6 Text replacements

1. **§2:** "Many already come to Sandbox, and many already run mesh networks, LoRa devices and Linux servers." → "Sandbox's sysop meetups (about 20 in 2026) draw people who run their own servers. In a January 2027 survey, [■ N] of [■ N] wanted a LoRa node and [■ N] wanted a license class."
2. **§3.1:** "≥ 30 referrals, ≥ 22 exam attempts, ≥ 15 new licenses" → "≥ 32 cohort enrollments, ≥ 16 exam attempts, ≥ 12 new licenses (stretch 15; upgrades reported separately)".
3. **§4:** "Three workshops and one license cohort meet at an accessible venue…" → "Every stage of the pathway is offered at [■ venue]: each entry workshop, the Part 97 session, a full cohort with its exam, and at least three remote operating sessions."
4. **§3.2:** "First-time builders keep their node." → "Builders keep their node after passing the build and antenna checks."
5. **§3.8, add:** "Two volunteer-taught license cohorts a year continue with [■ VE team]." **§1 bracket:** if no records exist, delete it and cite a January pilot instead.

## 5. Questions a reviewer would ask

1. What was attendance at your last ten technical workshops?
2. Who teaches the cohorts, and which VE team has agreed?
3. Does 44Net Connect require a verified call sign? If so, what do unlicensed learners do?
4. Why Reticulum rather than Meshtastic or MeshCore, which have larger user bases?
5. How is cohort 1 recruited before any workshop mentions ham radio?
6. How does a wheelchair user complete the pathway?
7. Who are the "younger and under-represented" learners, and how will you know you reached them?
8. Who runs license classes in Year 2?
