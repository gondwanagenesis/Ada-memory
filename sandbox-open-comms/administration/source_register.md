# Source Register

*All URLs were accessed 2026-12-20 unless noted. Status codes:*

- **V** — verified in the primary source
- **V-s** — seen only in a search-engine snippet; re-check
- **A** — applicant-provided
- **U** — unverified

Literature citations, with DOIs and arXiv IDs, are registered separately in `research/literature_and_tooling_review.md`. ARDC award records (439 rows, each with its URL) are in `research/ardc_grants_all.csv` and `research/ardc_comparables_detailed.csv`.

## Funder requirements

| Claim | Source | Status |
|---|---|---|
| 2027 ARDC deadlines are Jan 15, Apr 1, Jul 1 and Sep 1; review takes 60–120 days | https://www.ardc.net/apply/ | V |
| ARDC eligibility: 501(c)(3) public charity, government body or school; otherwise a fiscal sponsor, which must itself be a 501(c)(3), government body, university or school | https://www.ardc.net/apply/grant-application-instructions/ | V |
| Evaluation criteria (goals, design, budget, reach, sustainability, community support, geography, under-represented groups, "something special") | Same page | V |
| Indirect costs capped at 20% (covers rent, accountants, software, contingency) | Same page; https://www.ardc.net/proposal-help/ | V |
| ARDC aims to fund about $3.8M in 2026 and funds about 30% of proposals (2025) | Application instructions page | V |
| Open-access licences: GPL/AGPL, MIT, BSD, LGPL for software; CERN OHL for hardware; CC BY-SA, CC BY or CC0 for other materials | https://www.ardc.net/apply/ | V |
| Priority areas: R&D, Space, Open Source Education, including "amateur radio into computer networking… 44Net" and "hands-on projects… maker organizations" | https://www.ardc.net/apply/priority-areas-for-funding/ | V |
| Application questions (organization, why, plan, outreach, alignment, who, open access, supporting info) | Example proposals: https://www.ardc.net/wp-content/uploads/voice-of-idaho-amateur-radio-club-grant-proposal.pdf ; https://www.ardc.net/wp-content/uploads/USU_GAS_Team_Application_April_2024.pdf | V (live form needs login; re-check) |
| ARDC portal runs on Hypha; next deadline Jan 15, 2027 | https://grants.ardc.net/ | V |
| Post-award reporting; ARDC must be told in advance of budget changes over $5k or 5%; funds may be returned if misused; final reports inform future funding | https://www.ardc.net/apply/what-happens-after-you-get-an-ardc-grant/ | V |
| ARRL Foundation cycles: Feb 1–28, Jun 1–30, Oct 1–31; awards generally ≤ $3,000 ($5,000 in 2026); no ongoing operations or emergency-communications projects; preference for applicants with prior local fundraising | https://www.arrl.org/amateur-radio-grants | V |
| ARRL application fields and 250-word limits; Excel budget required | https://www.arrl.org/files/file/Foundation/Grant%20Application%20Form.pdf | V |
| ARRL Club Grant Program discontinued (funded by ARDC in 2024) | https://www.arrl.org/club-grant-program | V |
| ARRL youth licensing: $5 exam fee; $35 FCC fee reimbursed for under-18s | https://www.arrl.org/youth-licensing-grant-program | V |

## Organization evidence

| Claim | Source | Status |
|---|---|---|
| Friday 6 PM open house; 3rd floor, 483 Moreland Ave NE; not wheelchair accessible; "a project of Technology Empowerment Lab Inc" | https://sandboxatl.org/ (source: git.sandboxatl.org/sbx/sandboxatl.org/raw/branch/main/main/index.html) | V |
| EIN 99-1522721; 990-N filed for 2024; org address 483 Moreland Ave NE | IRS e-Postcard bulk data: https://apps.irs.gov/pub/epostcard/data-download-epostcard.zip | V |
| TEL absent from Pub 78 and the EO BMF (eo_ga, eo1–eo4; file dated 7 Dec 2026) | https://apps.irs.gov/pub/epostcard/data-download-pub78.zip ; https://www.irs.gov/pub/irs-soi/eo_ga.csv | V (absence) |
| $600 "IRS 501c3 application" expense, 2025-11-07 | Open Collective GraphQL API, sandbox-atl transactions | V |
| Open Collective stats: received $151,112.18; spent $114,557.82; balance $34,892.90; 812 contributions; 96 contributors; host TEL at 0% fee | https://opencollective.com/sandbox-atl (API) | V |
| $64,264.85 "Starting Balance" added 2025-04-02 | Same (ADDED_FUNDS) | V |
| Rent of $4,511.88/mo in 2026; office-space contribution from MIR of $1,500/mo; IT support income from 483 Moreland LLC | Same (expenses / added funds) | V |
| $1,000 balance transfer from CounterSpy to Ops Initiative, 2025-05-15 | Same | V |
| Circuit Board Design Workshop: 5/23 and 6/6/2026; $75 member / $150 general; 0 contributions | Open Collective event circuit-board-design-workshop-dadda81b | V |
| 130 public events Dec 2024–Mar 2027 | https://nc.sandboxatl.org/remote.php/dav/public-calendars/X9aJYZoxXkxjcmCo?export → `evidence/public_calendar_events_2024-2027.csv` | V |
| Governance, initiatives, paid-events policy, board rules, membership dues | Public wiki: https://wiki.sandboxatl.org/s/d91095db-2a13-49b5-9f82-9849f7e5182c (Outline API) | V |
| Wiki inventory (minimal) | Same, "Inventory" document | V |
| Forgejo org sbx (4 repos); Forgejo 17.0.1 | https://git.sandboxatl.org/api/v1/orgs/sbx/repos | V |
| 13 MeshChat releases from 2026-06-05 to 2026-12-14; 306 downloads; weekly cron; actions pinned to SHAs; no LICENSE | https://git.sandboxatl.org/sbx/reticulum-meshchat (API, workflow file) | V |
| Upstream MeshChat is MIT-licensed; v2.4.0 tagged 2026-07-06 | https://github.com/liamcottle/reticulum-meshchat (cloned by literature-review agent) | V |
| Reticulum tutorial first published 2025-09-01, updated 2026-04-13 | git.sandboxatl.org/sbx/sandboxatl.org/…/blog/content/meshchat/index.md | V |
| radio-design-stuff contains Sandbox Radio artwork; radio.sandboxatl.org runs AzuraCast | Repo tree; https://radio.sandboxatl.org/public/sandbox-radio | V |
| Mastodon @sandbox@kolektiva.social: 36 posts, no Reticulum posts | https://kolektiva.social/api/v1/accounts/lookup?acct=sandbox | V |
| Prior Reticulum workshops (dates, attendance) | — | U / A |

## Partners and venues

| Claim | Source | Status |
|---|---|---|
| GT ARC: meetings 2nd Monday, Open Shack 4th Tuesday, Van Leer E496-A; officer emails; president KN4MXH (2026–27) | https://w4aql.gtorg.gatech.edu/ and /contact | V |
| Atlanta Radio Club: monthly meetings at St Patrick's, Dunwoody | https://www.atlantaradioclub.org/ | V |
| Atlanta Radio Club Inc. is a 501(c)(3), EIN 58-1274392, ruling 1977 | IRS EO BMF eo_ga.csv | V |
| Freeside Technology Spaces, Decatur Makers and Cherokee Makerspace are 501(c)(3)s | IRS EO BMF eo_ga.csv | V |
| Atlanta VE Team: free exams on the 2nd Sunday at PDK; next sessions Jan 10 and Feb 14, 2027; FRN and photo ID required | https://www.atlantave.team/schedule.php | V |
| Joan P. Garner Library at Ponce: 980 Ponce de Leon Ave NE; 404-612-8700; meeting rooms offered | https://www.fulcolibrary.org/locations/ponce/ | V |

## Compensation and costs

| Claim | Source | Status |
|---|---|---|
| BLS OEWS May 2025 median hourly pay: project-management specialists $49.19 national / $49.71 Atlanta MSA (plus other comparators) | https://api.bls.gov/publicAPI/v1/timeseries/data/OEUN000000000000013108208 and related series | V |
| ADALM-PLUTO $253.32; Mini-Circuits attenuators; RTL-SDR V4L $37.95 | See the literature review price table | V |
| Icom IC-7300MK2 list price $1,499.95; seen at $1,349–1,399 | Search results (gigaparts.com, dxengineering.com) | V-s |
| Yaesu FTM-200DR $529–550; Powerwerx SPS-30DM $149.99; Diamond X50A $94.95–99.99; Alpha Delta ATT3G50U $69.95–69.99; LMR-400 $1.72–1.94/ft | Search results | V-s |
| Yaesu FT-65R $119.95–169.95; ARRL License Manual (5th ed.) $32.95 | Search results | V-s |
| Red Pitaya STEMlab 125-14 starter kit $470.11 (DigiKey); Analog Discovery 3 $379 list; RM3100 breakout about $25–90 | Search results | V-s |
| FCC application fee $35 | 47 CFR 1.1102 (literature review) | V |

## Regulation

| Claim | Source | Status |
|---|---|---|
| §97.113(a)(2)–(4) and the teacher exception at (a)(3)(iii); §97.309; §97.5(b)(2); §97.17 CSCSA filing; §97.119; §97.221 | eCFR renderer API (see literature review §6) | V |
| §97.307: HF limit of 2.8 kHz bandwidth (FCC 23-93, 88 FR 85126, effective 2024-01-08); VHF/UHF symbol-rate limits unchanged | https://www.federalregister.gov/documents/2023/12/07/2023-26770/ | V |
| Club-station call-sign administrators (5); DA 25-766 | https://www.arrl.org/club-call-signs ; https://docs.fcc.gov/public/attachments/DA-25-766A1.pdf | V |
| Amateur allocation above 275 GHz (optical) | 47 CFR 97.301 | **U — verify before citing** |
| LF/MF (2200 m, 630 m) prior-notification requirement | 47 CFR 97.303 | **U — verify** |
| Reticulum licence field-of-use restriction (no use in AI/ML training datasets) | https://reticulum.network/manual/license.html | V |
| Reticulum manual on amateur use and plain (unencrypted) destinations | https://reticulum.network/manual/interfaces.html ; https://reticulum.network/manual/understanding.html | V |
