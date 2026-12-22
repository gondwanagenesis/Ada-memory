# Expert Panel Synthesis (application v1.0)

*2026-12-22. Five independent reviews, each written without access to the others or to the earlier strategy notes:*

1. *ARDC grant strategist*
2. *Amateur radio station and Part 97 compliance*
3. *Communications research science*
4. *Nonprofit finance and compliance*
5. *Education and program evaluation*

*Full reviews are in this folder.*

## 1. Overall verdict

**Unanimous: the concept is a strong fit for ARDC, but the application is not ready.**

- The idea matches ARDC's Open Source Education priority almost exactly.
- The honesty of the metrics, the regulatory literacy and the budget craft are above average.

Three things block funding as drafted:

1. **Eligibility.** The 501(c)(3) status is unverified and there is no fiscal-sponsor path.
2. **No named licensed operators.** Every ham role is still a placeholder.
3. **No baseline evidence of demand.** No mesh or radio event has ever appeared on Sandbox's calendar, and there are no attendance records.

Beyond the blockers, the reviewers found many fixable technical, regulatory and arithmetic problems.

| Reviewer | Bottom line |
|---|---|
| Grant strategist | Most likely outcome is "more information, then a reduced award of $35–50k". Full $68.8k is roughly a 1-in-10 chance. Recommends **$48,350 as Phase 1** |
| Ham compliance | Regulatory posture is better than average. About $1,300 of station hardware, a dozen corrections and one club letter fix it |
| Research science | "Fundable as education with research deliverables". Phase A needs an RF redesign; cut Phase B to a **one-channel pilot** |
| Finance | Arithmetic is clean. Not contractable without verified eligibility. Fallback clause is *defensible and arguably legally necessary*, but needs tighter mechanics |
| Education | Funnel runs backwards; targets lack a baseline; accessibility is incomplete. "Fundable once fixed" |

## 2. Consensus problems (fix regardless of scope)

### A. Blockers (before 14 January)

1. **Eligibility** (strategist, finance)
   - Send the Form 1023 receipt and call the IRS about status.
   - Ask ARDC in writing whether it will make a conditional award or use expenditure responsibility.
   - Line up a 501(c)(3) fiscal sponsor in parallel. A 501(c)(6) sponsor does not qualify. A sponsor variant costs $72,450 at a 5% fee or $74,800 at 8%.
2. **Named licensed operators** (strategist, ham)
   - A volunteer Station Manager who is also the **trustee**.
   - At least three volunteer control operators.
   - A club letter.
   - Paid people must not be trustee (97.113(a)(3) covers the station licensee).
3. **A demand baseline** (strategist, education). Run the first workshop as a free pilot in January, plus a short interest survey, and report real numbers.

### B. Regulatory and technical corrections (ham, research)

- **Remove the "above 275 GHz / optical amateur" claim.** Light lies above the ITU definition of radio, and free-space optical links are unlicensed.
- **60 m** is limited to 9.15 W ERP; "all bands, 100 W" is wrong.
- **LoRa in Part 15:** fixed-channel 125/250 kHz links fall under 15.249 (about −1 dBm EIRP). Use 500 kHz bandwidth under 15.247, or low power.
- **44Net Connect requires a verified call sign.** Run it through a club account, pairing licensed with unlicensed learners, or move it after licensing.
- **Remote operation must meet 97.213:** 3-minute fail-safe, authenticated access, posted license, and a keyed lockout against unlicensed keying.
- **RF exposure:** indoor or window HF needs a near-field evaluation for other tenants. Add common-mode chokes and an RFI/noise plan.
- **Bench framing:** describe it as a **non-radiating fixture kept below Part 15 15.209 leakage limits**, not as a control-operated amateur station. This avoids the conflict with paid research.
- **Physics wording:**
  - The r⁻⁶ magnetic power falloff holds only well beyond the coil radius.
  - Lasers do not fall off as r⁻² over a meter.
  - A Faraday cage does not block kHz magnetic fields.
  - The $35 USB isolators are too slow for audio interfaces.
  - GNSS PPS cannot resolve nanosecond latency.
- **Phase A RF design:**
  - The signal is too strong for the SNR region that matters, so hold it near −60 dBm and **inject analog noise**.
  - Remove TX gain from the search.
  - Add a second enclosure per bench.
  - **Measure the full table once and compare optimizers by replay**, because live runs would take more than 500 hours.
  - Add theory-model and outer-loop link adaptation baselines.
  - Base RQ2 tolerances on an uncertainty budget, with a unit swap and a test–retest run.
  - Reuse an existing modem (liquid-dsp or GNU Radio packet blocks).

### C. Education fixes (education, ham)

- **Radio first.** Open with "What's in the air?", a receive-only SDR session. Move the Part 97 bridge before cohort 1. Put 44Net after licensing, or pair licensed with unlicensed learners.
- **Realistic targets:** at least 50 distinct learners, at least 32 cohort enrollments, at least 16 exam attempts, and **at least 12 new licenses (stretch 15)**. Make the ARRL draft consistent with these.
- **Every stage at an accessible venue,** including a full license cohort and its exam.
- **VE sessions** run by an independent, unpaid team, with the Atlanta VE Team at PDK as the fallback.
- **Evaluation:** a persistent learner code across all records, a core intake form, and exam counts from VE rosters.

### D. Finance fixes (finance)

- **Itemize indirect** at $6,209, so the budget totals exactly $68,800. Drop the duplicate "payroll admin".
- **Facility shared use** should be about 2 h/week, not 6. Members' remaining facility cost is about $1,300, not $4,000.
- **Tighten the fallback.** The treasurer runs the 14-day open call. Pay is the *lower of* $40 or the posted task rate. Someone else accepts the deliverable. Notify ARDC before $3,440, not "$3,390", or have the clause pre-approved in the grant agreement.
- **Dedicated bank sub-account,** with no borrowing between funds. Make the $1,000 a **board-designated Sustainment Fund**.
- **Resolution template:** a separate compensation vote with comparability data, and the rate schedules included.
- **Attach a one-page 2027–28 organizational budget** that shows the operating gap and the plan to close it. Have a CPA model the public-support test; the sublease is the real risk.
- **Correct "dues and a sublease cover operating costs"** (the ledger shows a deficit) and **"has committed $1,000"** (not yet adopted).

### E. Errors and inconsistencies found

- Research questions run RQ1, RQ2, RQ4.
- "Red Pitaya about $1,200" is the node cost, not the board.
- "Under $1,000 per copy" covers only the RF core.
- Dataset 1 is timed differently in different documents.
- Kits: 24 in one place, 30 in another.
- Repair days: only one in 2026.
- MeshChat repo still needs a LICENSE, the README fix and the v2.4.0 update.
- Stale "$48/h director" labels remain in the workbook.
- The treasurer email says "about $67k".
- "At least eight people" overstates; roles overlap.
- **The prose reads AI-polished.** Add about 100 first-person words from Austin and the Station Manager (strategist).

## 3. Where reviewers disagree, and my recommendation

| Issue | Positions | Recommendation |
|---|---|---|
| **Amount** | Strategist: $48,350 Phase 1. Finance: 141% of income is a going-concern optic. Others: silent on amount but add costs (ham +$1,300 hardware and electrician; research +$580; education +$600) | **Middle path, about $57–60k** (Option B below), unless eligibility and letters are fully in hand |
| **Phase B (magnetic/optical/acoustic)** | Strategist: delete. Research: keep a **one-channel magnetic pilot** (one Red Pitaya, coils, non-metallic stage; RQ3 rediscovery plus planted-artifact pilot) and defer the rest to Year 2 | **Keep the one-channel pilot.** It preserves the core of Austin's research direction cheaply and credibly |
| **Coordinator hours and fallback** | Strategist: 280 h including bench software; delete the fallback. Finance: the fallback is lawful and arguably needed, because an hourly employee can't volunteer extra time on his own paid job | **Budget honest hours in the base** (including the bench software Austin will likely write), shrink the task pool, and **keep a tightened, smaller fallback** |
| **Reticulum as on-ramp** | Education: radio first; Reticulum second | Adopt: radio first |

## 4. Scope options (approximate; final numbers after the budget rebuild)

| Option | Scope | Request (≈) | Coordinator share | Reviewer view |
|---|---|---:|---:|---|
| **A. Panel Phase 1** | Strategist's cut: no Phase B; coordinator 280 h including software; assistant instructors; Plan B station | **$48–50k** | ≈ 27% | Most fundable for a first grant |
| **B. Middle (recommended)** | All consensus fixes; Phase A redesigned; **one-channel Phase B pilot**; coordinator about 400 h including software; small task pool; tightened fallback; ham hardware fixes; radio-first curriculum | **$57–60k** | ≈ 31% | Keeps the research identity and fixes every technical flag |
| **C. Keep size** | Everything in B plus the full two-node Phase B and the larger pool | **$70–72k** | ≈ 31% | Highest risk of a cut or decline in the January cycle |

## 5. Decisions needed from Austin

1. **Option A, B or C?**
2. **Phase B:** one-channel magnetic pilot now (recommended), or the full multi-channel version?
3. **Coordinator hours:** will Austin personally write most of the bench software? If yes, those hours move into his base line.
4. **Fiscal sponsor:** approach Atlanta Radio Club or a professional sponsor now, in parallel with the IRS status check?
