# ARDC historical grants — dataset notes and analysis

Accessed 2026-12-20. Companion files: `ardc_grants_all.csv` (439 rows) and `ardc_comparables_detailed.csv` (53 rows).

## Method
- **Lists.** Parsed the first table on each year page: 2026 from https://www.ardc.net/apply/grants/, and 2019–2025 from `/apply/grants/20XX-grants/`. The old `/20XX-grants/` URLs redirect there. The second table on the 2021–2025 pages lists **charitable gifts**; those are excluded. `amount_raw` is copied exactly as shown. `amount_numeric` is blank for TBD. The European `€95.000` is read as 95000. For dual amounts (VRZA 2024, `€8,000 / $8,700 US dollars`) the first-stated EUR figure is used. No currency conversion.
- **Grant pages.** Text comes from the public WordPress REST API (`/wp-json/wp/v2/pages?parent=<year page id>`, 423 pages). It matched the rendered page in a spot check.
- **Statistics.** 2020–2025 annual reports, 2024–2026 GET reports, the ARDC Finances page, the 2024/2025 "Audited 990-PF" blog posts, and the 2026-12-02 Volunteer Day post.
- Grant pages are short summaries (~100–400 words). Budgets, requested amounts and line items are **not published**, so "personnel funded" only reflects what the summary says.

### Coverage gaps and data defects (as observed)
- **2019:** the list has only 2 awards. **2020:** the pages carry no amount header, so amounts come from the list only. One 2020 amount reads "$200,000 (max)" and is not counted as definite.
- **2026:** the list runs through the August 2026 cycle. 25 of 56 rows have no linked page, 8 are TBD, and 2 are in CAD. Bloomsburg Children's Museum ($136,000) has no page, so it could not be deep-read.
- **Pages missing from the lists:** Artisan's Asylum RF Workstation (May 2022, $11,781); HCARC Alabama Winlink "Portable Stations" (2022); CHRS Summer Camp (Mar 2026, $4,050). These are not in the all-awards CSV.
- **List errors:** the 2022 Von Braun Astronomical Society row links to the SCDC page. Its real page is `/2022-grants/engaging-the-public-with-amateur-radio-astronomy/` ($14,321). The CSV keeps the list's link. 2022 "Support for North Bay Area Mesh" ($92,000, Marin County Sheriff RACES) appears **twice**, with the same date and link.
- **List and page amounts differ:** MMDVM 2023 (list $125,000, page $150,000); LibreCube 2025 (list $76,602, page $175,000); Croatia YOTA vs Gator ARC 2022 (the two amounts look swapped, $12,700 and $56,763); Hampton U. 2022 ($200,746 vs $200,748); YOTA 2022 ($33,566 vs $35,566); AMSAT 2022 ($94,000 vs $93,975); Perryville HS 2022 ($4,100 vs $4,095). The CSV keeps the list values.

## Per-year metrics (computed from `ardc_grants_all.csv`, list amounts, USD only)
"Definite USD" means currency is USD, a number is shown, and there is no "max"/TBD qualifier.

| Year | Listed awards | Definite USD | Sum definite USD | Median USD | ≥$50k | ≥$75k | ≥$90k |
|---|---|---|---|---|---|---|---|
| 2019 | 2 | 2 | $120,000 | $60,000 | 1 | 1 | 1 |
| 2020 | 21 | 20 | $2,649,630 | $100,000 | 16 | 13 | 12 |
| 2021 | 68 | 64 | $10,114,880 | $41,900 | 31 | 26 | 24 |
| 2022 | 90 | 88 | $6,598,932 | $25,825 | 31 | 25 | 22 |
| 2023 | 70 | 70 | $6,358,193 | $29,103 | 24 | 18 | 16 |
| 2024 | 55 | 48 | $2,468,285 | $28,422 | 15 | 10 | 9 |
| 2025 | 77 | 77 | $2,793,006 | $19,053 | 14 | 10 | 7 |
| 2026 (through Aug) | 56 | 46 | $1,616,136 | $17,192 | 10 | 6 | 5 |
| **2025–2026** | **133** | **123** | **$4,409,142** | **$18,075** | **24 (19.5%)** | **16 (13.0%)** | **12 (9.8%)** |

If the apparent 2022 duplicate is dropped, 2022 becomes 89 listed, 87 definite, $6,506,932, median $25,500, with 30, 24 and 21 awards at or above the three thresholds.

**Non-USD awards (not converted):**
- 2021: DARC €179,690, €249,424, €95.000 (OpenWebRX) and €163.400.
- 2022: Espoo RC 99,915 €; Fernwood Elem. $4,000 CAD.
- 2024: Surrey SD $9,000 CAD; AFGB $11,550 CHF; Czech RC €18,519; U. Leeds £153,234; VRZA €8,000/$8,700; U. Victoria $558,761 CAD; VRZA €14,000.
- 2026: RAQI $27,862 CAD; UMS $15,825 CAD.

**2025–26 sizes (123 definite USD awards):**

| Band | Awards |
|---|---|
| <$10k | 43 |
| $10–25k | 33 |
| $25–50k | 23 |
| $50–75k | 8 |
| $75–90k | 4 |
| $90–150k | 6 |
| ≥$150k | 6 |

## Verification of previously reported figures
| Claim | Result | Authority |
|---|---|---|
| 2025: 79 funded of 268 considered | **Confirmed** ("The GAC reviewed 268 proposals, of which 79 were ultimately funded"; "30% of proposals… selected"). The list shows 77. The report's financial section separately says "approximately 76 grants and 29 charitable gifts". | 2025 Annual Report p.7, 9–10 |
| 2025: ~$3.47M paid | **Confirmed**: $3,467,865 cash in grants & gifts (accrual $3,279,390). The annual report itself said "about $3.4 million" and, elsewhere, "about $3.6 million". This total includes charitable gifts. | 2025 Audited 990-PF blog post (2026-08-06) |
| 2025: median $19,600 | **Confirmed**: down from $27,000 in 2024. The list-computed median is $19,053. | 2025 Annual Report p.10 |
| 2024: 59 awards, ~$4.03M | **Confirmed**: 59 funded of 198 reviewed (28%); cash $4,029,781; accrual $3,421,327; "approved about $3.9 million". The list shows 55. | 2024 Annual Report; 2024 990-PF blog post |
| 2023: 69 awards, ~$5.88M | **Confirmed**: 69 funded of "over 190"; cash $5,880,342 (audited). The 2023 report's own pre-audit estimate was "~$6.7 million distributed / ~$5.3M approved". The list shows 70. | 2023 Annual Report; 2024/2025 990-PF blog tables |
| 2022: 101 awards, ~$8M | **Confirmed**: "close to 200 proposals, of which 101 were ultimately funded"; cash $8,004,191; accrual $6,904,678. The list shows 90. | 2022 Annual Report; 990-PF blog tables |
| 2026: ~346 proposals reviewed | **Confirmed**: "Volunteers reviewed 346 new grant proposals in 2026." No 2026 annual report or funded count is published yet. | ardc.net/celebrating-ardcs-volunteers-on-international-volunteer-day-2026/ |

## Named comparables: reported vs found
| Comparable | Reported | Found on page | Status |
|---|---|---|---|
| Computer Deconstruction Lab 2025 | $88,678 | $88,678 (May 2025) | Confirmed |
| Bellingham Makerspace 2021 | ~$62,785; ~$45,378 returned | $62,785; "decided to return a total of $45,378" | Confirmed |
| NEST 2022 / 2024 / 2025 | — | $29,900 / $39,850 / $42,565 | Found |
| HacDC ARC 2021 | — | $26,319 | Found |
| BARC & Artisans Asylum 2023; Artisan's Asylum 2024 | — | $19,300.64; $19,097 (plus an unlisted 2022 award of $11,781) | Found |
| 801 Labs 2022 | — | $10,911 | Found |
| Ham Radio Village | — | $18,000 (2023); $18,060 (2025) | Found |
| DSES "largest award" $299,959 | $299,959 | $299,959 (2022) | Amount confirmed; **"largest" differs**. Larger listed awards include MIT Radio Society $1,620,000 (2021), ARRL $1,522,500 (2023) and Internet Archive $889,405 (2021). DSES is the largest community-lab-type award found. |
| GNU Radio $258,000 | $258,000 | $258,000 (2026). Also $263,011 (2022) and $50,000 (2020). | Confirmed |
| SETI Institute $194,698 | $194,698 | $194,698 (2024; pilot $99,393 in 2023) | Confirmed |
| FieldKit 2026 | $118,250 | $118,250 | Confirmed |
| YCARS | $99,723 | $99,723 (2023) | Confirmed |
| JARL Kyoto Club 2026 | $76,714 | $76,714. The list recipient is Fondation Open Collective Europe. Phase 1 (2024) was $26,748. | Confirmed |
| OARC | $50,914 | $50,914 (2024) | Confirmed |
| OpenMesh Voice Network 2025 | $33,000 | $33,000 | Confirmed |
| SCDC (part-time instruction) | $36,048 | $36,048 (2022): "hire a part-time ham radio instructor" | Confirmed |
| OpenWebRX | ~€95,000 | "€95.000" (Apr 2021, via DARC); "dedicated software engineer… one year" | Confirmed |
| FreeDV | $420,486 | $420,486 (2023). The narrative says "$420,000". | Confirmed |

## Observations (what the data shows)
1. **Hackerspace/makerspace awards are mostly small.** Ten awards went to makerspaces or makerspace-based clubs: 801 Labs $10.9k, Artisan's $11.8k, $19.3k and $19.1k, HacDC ARC $26.3k, NEST $29.9k, $39.9k and $42.6k, Bellingham $62.8k, CDL $88.7k. The range is $10.9k–$88.7k, median ≈$28.1k. Only two are at or above $50k:
   - CDL's award is mostly infrastructure (fiber, doors), not a program.
   - Bellingham returned $45,378 after "unforeseen difficulties".
2. **Repeat and phased funding is common.** NEST got three awards with rising amounts. Artisan's Asylum is linked to three awards. Other repeat grantees: SCDC ($36k, then $46k), Ham Radio Village (twice), JARL Kyoto ($26.7k, then $76.7k), SETI (pilot $99k, then $195k scale-up), DSES (EVE $50k in 2024, then Phase 2 $21k in 2026) and TOBB ETU ($32k, then $48.5k).
3. **Paid personnel is rarely stated, and mostly outside community education.** 10 of the 53 deep-read pages explicitly fund staff:
   - open-source developers: OpenWebRX, FreeDV, GNU Radio 2022 contractors, MMDVM, DARC AX.25 (returned in full, $150,445);
   - university researchers: Mines PhD, Olin lab manager/post-doc/stipends, Leeds PhD studentship;
   - SFC staffer;
   - **one community-education instructor:** SCDC 2022, "part-time ham radio instructor" (22 classes / 136 instruction hours / 290 students over two years).

   No page gives a salary, rate or paid hours. Since 2024, no page body uses hiring, salary or stipend language (the Leeds title is the only exception). GNU Radio's final update warns that managing paid contractors "was a significant time commitment, perhaps not compatible with volunteer labor."
4. **Networking topics.**
   - No award mentions Reticulum.
   - Meshtastic/LoRa awards are tiny (W6EK $1,656; GBARC $1,383), except WildfireMesh at $57,068 (kits, workshops, Spanish guides).
   - Larger mesh R&D money went to AlterMundi ($294k, then $314k, the latter integrating 44Net), IP400 ($60k) and LUMS AREDN/LoRa ($64k).
   - AI/ML awards are university-based (Purdue $64k, UCT $124k, Leeds £153k), plus OpenMesh's AI voice codec ($33k).
5. **SDR education is funded at every scale:** Delta ARC Kraken kit $1.3k, Innovation School SDR makerspace $5k, BGDE $25k, SETI/GNU Radio hackathon $26k, TOBB RTL-SDR lab $32k, NEST SDR club (inside $42.6k), SETI curricula $99k–$195k.
6. **The funding environment is tightening.** Cash paid fell from $8.0M (2022) to $3.47M (2025). ARDC targets a 4.5% distribution. The 2025 report says demand rose, the median fell to $19,600, and "largest grants were on a smaller scale". Proposals reviewed went 198 (2024) → 268 (2025) → 346 (2026).
7. **What ARDC's own reviewers reward.** The 2026 GET report says top education projects "provide everything a participant needs", "partner with an established venue like a library or museum", "have a plan for what happens after the grant ends, and report concrete numbers". Reviewers also scored "high cost per participant" lower.
8. **Reductions against requests cannot be seen.** No page states a requested amount, so cuts can't be measured. The only stated post-award changes are the two returns (Bellingham, DARC AX.25).

## Inferences (interpretation, not data)
- A $50k–$90k, 12-month hackerspace request would sit at the top of the observed hackerspace range. It would fall in roughly the top 10–20% of all 2025–26 awards.
- The closest program-type precedents are SCDC (paid instructor), NEST (repeat makerspace education, SDR club) and BARC/Artisan's (station inside a makerspace, with an outcome report). All are under $50k.
- A paid program-director role has **no visible precedent** on community-education pages. Paid roles appear mainly in open-source and university awards that have defined technical deliverables.
- The phased pattern (SETI, JARL, DSES, AllStarLink's $12k planning phase) suggests a pilot-then-scale structure is familiar to ARDC.
- Reticulum is unfunded territory. That could be read either as novelty or as unproven; the data does not say which.
