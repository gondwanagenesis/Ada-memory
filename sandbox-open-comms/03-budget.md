# Budget and Budget Justification

**Status:** Draft v0.1, 2026-12-20. Generated from `budget/build_budget.py`, which also writes `budget/budget.csv`, the spreadsheet ARDC prefers. Equipment prices were checked 2026-12-20 against vendor pages, and every source URL is in `budget/equipment_sources.csv`. **About 20% of direct costs are estimates or search-snippet prices. Get quotes for those before submission.**

---

## 1. Summary: ARDC request (12 months)

| Component | Amount ($) | Share |
|---|---:|---:|
| Personnel (Program Director, adviser stipend, apprentice honoraria, open-source build contract) | 16,380.00 | 33.1% |
| Component 2: Education program (instructors, workshop hardware and materials, licensing support, access, outreach) | 13,437.50 | 27.2% |
| Component 1: Community station (equipment, protection, installation) | 9,346.96 | 18.9% |
| Component 3: Experimental laboratory (observatory, conducted testbed, field kits) | 4,479.95 | 9.1% |
| Other direct (regulatory review, club license fee, dissemination) | 1,345.00 | 2.7% |
| **Total direct** | **44,989.41** | |
| Indirect at 10% of direct (share of facility, insurance, bookkeeping, contingency) | 4,498.94 | 9.1% |
| **TOTAL REQUEST** | **49,488.35** | 100% |

**Why about $50,000.** The request is deliberately sized for a first-time applicant that is covering three components. The figure:

- is about 2.5 times ARDC's 2025–26 median grant (about $17–19K). It is above single-purpose makerspace station grants ($11K–$19K) and comparable to multi-component education programs (for example, New England Sci-Tech at $29.9K–$42.6K, and the SCDC Youth Electronics Academy at $46.3K). Large infrastructure projects run higher (Computer Deconstruction Lab, $88.7K);
- stays inside ARDC's published grant terms for awards of $50,000 or less;
- avoids the scale at which a first-time makerspace grantee has previously struggled (one 2021 makerspace grant of $62.8K was largely returned);
- leaves room for a results-based Phase 2 request (§7).

**Cost per participant.**

Ten funded workshops of 8–15 people give at most 150 seats. Because the program aims for at least 30% repeat attendance, we project **80–110 unique workshop participants**. People reached through volunteer-led open nights, study groups and exam sessions are counted and reported separately.

| Measure | Basis | Value |
|---|---|---|
| Education component only | $13,438 ÷ 90 unique workshop participants (midpoint) | about **$150** (about $122 at 110) |
| Whole program | $49,488 ÷ 90 | about $550 (about $450 at 110) |

The whole-program figure is not a fair per-student cost. The station and laboratory are durable infrastructure that serves later years, the open-curriculum users and the public web SDR audience. Report both figures honestly.

## 2. Key assumptions

- **Sales tax:** 8.9% (Georgia DOR rate for Atlanta in both Fulton and DeKalb, Q1 2027). Georgia does not broadly exempt 501(c)(3) purchases. *Treasurer to confirm whether any exemption applies.*
- **Shipping:** 3% (radio and computer gear) and 5% (small parts and boards).
- **Regular prices are used where holiday prices end December 31, 2026**, because purchases happen in 2027 (IC-705, FTM-150R).
- **Several items are out of stock at the primary dealer.** Plan to buy across two or three dealers (GigaParts, R&L, Ham Radio Outlet Atlanta at 6071 Buford Hwy NE, Doraville area; confirm by phone).
- **Personnel:** contract or stipend basis, no benefits. The rate and hours are proposals for the board to set (see §4).
- **No MFJ products** (the company closed in 2024).
- **LoRa hardware:** commercially available boards that the RNode firmware officially supports, checked for FCC equipment authorization before purchase. The take-home kit model is subject to the regulatory opinion budgeted under Other direct (`08-regulatory-compliance.md` §2).

## 3. Line items

*Each line total includes sales tax and shipping where applicable. Price source: fetched = vendor page; regular = vendor's regular price; snippet = search summary (quote needed); EST = estimate (quote needed); plan = program rate × quantity.*

#### Personnel

| Category | Item | Qty | Unit ($) | Line total incl. tax & shipping ($) | Price source |
|---|---|---:|---:|---:|---|
| Personnel | Program Director / Technical Director, 8 hrs/wk x 52 wks @ $30/hr (416 hrs) | 416 | 30.00 | 12,480.00 | plan |
| Personnel | Station Trustee / amateur radio adviser stipend (design review, RF safety evaluation, mentoring) | 12 | 100.00 | 1,200.00 | plan |
| Personnel | Research apprentice honoraria (completed lab note following protocol) | 6 | 250.00 | 1,500.00 | plan |
| Personnel | Open-source build pipeline contract: MeshChat ARM64 + upstream tracking + license/docs | 1 | 1,200.00 | 1,200.00 | plan |
| | **Subtotal: Personnel** | | | **16,380.00** | |

#### Education

| Category | Item | Qty | Unit ($) | Line total incl. tax & shipping ($) | Price source |
|---|---|---:|---:|---:|---|
| Instruction | Workshop instructors: 10 workshops x 2 instructors @ $300 | 20 | 300.00 | 6,000.00 | plan |
| Workshop hardware | Shared demo bench: Pi 5 4GB host + 2x Pi 5 1GB transport nodes + 2 of each RNode board type + switch | 1 | 917.00 | 1,044.46 | fetched |
| Workshop hardware | Loaner RNode pool (20 nodes, mixed Heltec V4 / RAK4631, antennas, cables) | 1 | 838.00 | 954.48 | fetched |
| Workshop hardware | Participant node kits: take-home only if the regulatory opinion supports it, otherwise added to the loaner pool | 20 | 53.86 | 1,226.93 | fetched |
| Workshop hardware | Consumables: replacement parts, filament, cells, printed handouts | 1 | 400.00 | 455.60 | EST |
| Workshop materials | Antenna workshop (W5): HF wire-antenna and 915 MHz element stock, coax, connectors, 1:1 balun | 1 | 350.00 | 398.65 | EST |
| Workshop materials | PCB workshop (W8): 30 boards + components | 1 | 450.00 | 512.55 | EST |
| Workshop materials | SDR teaching set (W4): RTL-SDR Blog V4L kits | 6 | 47.95 | 327.69 | fetched |
| Workshop materials | Portable soldering irons for off-site workshops (Pinecil V2 + 65 W PD supply) | 6 | 45.99 | 314.30 | fetched |
| Licensing | FCC application-fee reimbursement for new licensees from the program (upgrades carry no FCC fee) | 20 | 45.00 | 900.00 | plan |
| Access | Transport cases for portable workshop kits | 3 | 120.00 | 402.84 | EST |
| Access | Accessible partner-venue fees and local transport for >=3 off-site sessions | 1 | 500.00 | 500.00 | EST |
| Outreach | Printing, event listings, signage | 1 | 400.00 | 400.00 | EST |
| | **Subtotal: Education** | | | **13,437.50** | |

#### Station

| Category | Item | Qty | Unit ($) | Line total incl. tax & shipping ($) | Price source |
|---|---|---:|---:|---:|---|
| HF | Icom IC-7300MK2 100 W HF/6 m transceiver (built-in tuner, USB audio/CAT) | 1 | 1,349.95 | 1,510.60 | fetched |
| HF | Icom IC-705 portable all-band transceiver (for accessible-venue and field teaching) | 1 | 1,349.95 | 1,510.60 | regular |
| HF | LDG Z-100Plus automatic tuner (for IC-705) | 1 | 199.99 | 223.79 | fetched |
| VHF/UHF | Yaesu FTM-150R dual-band FM base/mobile | 1 | 349.95 | 391.60 | regular |
| VHF/UHF | Comet GP-3 2 m/70 cm base antenna | 1 | 108.95 | 121.92 | fetched |
| Antennas | Par EndFedz EF-80-10-JR end-fed half-wave (no-rooftop station antenna) | 1 | 189.95 | 212.56 | fetched |
| Antennas | Chameleon MPAS Lite portable vertical (field and partner venues) | 1 | 303.96 | 340.13 | fetched |
| Antennas | Portable tripod + fiberglass mast | 1 | 199.95 | 223.75 | EST |
| Feed line | LMR-400-class coax 100 ft with PL-259 | 1 | 304.95 | 341.24 | fetched |
| Feed line | RG-8X-class coax 100 ft with PL-259 | 2 | 119.95 | 268.45 | fetched |
| Feed line | PL-259 connectors | 8 | 3.49 | 31.24 | fetched |
| Feed line | Common-mode chokes (LDG RU-1:1) | 2 | 39.99 | 89.50 | fetched |
| Protection | Coax surge protectors (Alpha Delta ATT3G50U) | 2 | 68.95 | 154.31 | fetched |
| Protection | NEC Art. 810 bonding materials (#6 Cu, bus bar, clamps) | 1 | 250.00 | 279.75 | EST |
| Protection | Licensed electrician: bonding and antenna entry | 1 | 500.00 | 500.00 | EST |
| Power | Samlex SEC-1235M 30 A 13.8 V supply | 1 | 224.70 | 251.44 | fetched |
| Power | West Mountain RIGrunner 4005-C DC distribution | 1 | 92.95 | 104.01 | fetched |
| Power | Anderson Powerpole PP30 25-pair kits | 2 | 31.99 | 71.59 | fetched |
| Power | Bioenno 20 Ah LiFePO4 battery + 6 A charger (portable/field) | 1 | 227.94 | 255.07 | fetched |
| Test | NanoVNA-H4 vector network analyzers (also W5) | 2 | 109.95 | 246.07 | fetched |
| Test | Diamond SX-200 SWR/power meter | 1 | 93.95 | 105.13 | fetched |
| Test | Palstar DL1500 dummy load | 1 | 289.95 | 324.46 | fetched |
| Computers | Refurbished mini-PCs for 2 operating positions (OptiPlex 7070 Micro class) | 2 | 309.99 | 693.76 | snippet |
| Computers | 1500 VA sine-wave UPS | 1 | 239.95 | 268.51 | snippet |
| Computers | Gigabit switch | 1 | 27.99 | 31.32 | snippet |
| Storage/safety | Lockable steel equipment cabinet + freight | 1 | 635.00 | 710.57 | fetched |
| Storage/safety | Class C-rated extinguisher at operating position | 1 | 76.49 | 85.59 | snippet |
| | **Subtotal: Station** | | | **9,346.96** | |

#### Laboratory

| Category | Item | Qty | Unit ($) | Line total incl. tax & shipping ($) | Price source |
|---|---|---:|---:|---:|---|
| Observatory | KiwiSDR 2 public web SDR (0-30 MHz) | 1 | 395.00 | 442.01 | fetched |
| Observatory | RX-888 MkII direct-sampling SDR (WSPR/FT8 multi-band reception) | 1 | 175.00 | 195.82 | snippet |
| Observatory | HF receive antenna + GPS antenna for observatory | 1 | 120.00 | 134.28 | EST |
| Observatory | Front-end protection / filters | 1 | 80.00 | 89.52 | EST |
| Observatory | 2 TB SSD for observatory data (host: existing Sandbox server, in-kind) | 1 | 150.00 | 167.85 | EST |
| Testbed | RNode boards dedicated to conducted testbed (Heltec V4) | 8 | 26.97 | 245.75 | fetched |
| Testbed | USB programmable attenuator, lab grade (RUDAT-6000-60 class), calibration reference | 1 | 700.00 | 783.30 | EST |
| Testbed | Low-cost digital step attenuator modules (0-31.5 dB), Pi-controlled | 4 | 30.00 | 136.68 | EST |
| Testbed | Fixed SMA attenuators (10/20/30 dB) | 16 | 15.00 | 273.36 | EST |
| Testbed | 4-way SMA power splitter/combiners (900 MHz) | 4 | 60.00 | 273.36 | EST |
| Testbed | Shielded enclosures (die-cast + RF gasket) | 8 | 45.00 | 410.04 | EST |
| Testbed | SMA cables and adapters | 1 | 200.00 | 227.80 | EST |
| Testbed | Testbed controller: Pi 5 4GB + 2x Pi 5 1GB + PSUs + microSD | 1 | 298.70 | 340.22 | fetched |
| Testbed | tinySA Ultra+ spectrum analyzer (levels, leakage, Part 15 checks) | 1 | 219.95 | 246.13 | fetched |
| Field | Field measurement kits: T-Beam Supreme w/ GPS + 18650 + whip + case | 3 | 100.91 | 344.81 | fetched |
| Field | Outdoor 915 MHz antenna (<= 6 dBi) + jumper for fixed node | 1 | 89.97 | 100.68 | EST |
| Field | USB hubs, mounting hardware | 1 | 60.00 | 68.34 | EST |
| | **Subtotal: Laboratory** | | | **4,479.95** | |

#### Other direct

| Category | Item | Qty | Unit ($) | Line total incl. tax & shipping ($) | Price source |
|---|---|---:|---:|---:|---|
| Compliance | Regulatory/legal review (kits, compensation, LoRa emission class); results published | 1 | 1,000.00 | 1,000.00 | EST |
| Compliance | Club station FCC application fee | 1 | 45.00 | 45.00 | plan |
| Dissemination | Presenting results at a regional hamfest / workshop (table, printing, travel) | 1 | 300.00 | 300.00 | EST |
| | **Subtotal: Other direct** | | | **1,345.00** | |

| | **Total direct** | | | **44,989.41** | |
| | **Indirect (10%)** | | | **4,498.94** | |
| | **TOTAL REQUEST** | | | **49,488.35** | |

## 4. Justification by component

### Personnel ($16,380)

- **Program Director / Technical Director, $12,480** (416 hours: 8 hours/week × 52 weeks at $30/hour). Covers:
  - program management and funder reporting;
  - station design and installation coordination;
  - research lead for the laboratory threads;
  - workshop scheduling with the instructors;
  - publishing materials.

  This is deliberately modest: day-to-day delivery relies on paid instructors and member volunteers. **The board sets the rate and hours. The Program Director does not approve their own invoices** (`05-project-plan.md` §3).
- **Station Trustee and adviser stipend, $1,200** ($100/month). Pays an experienced licensed operator for station design review, the RF exposure evaluation and mentoring. On-air control operation is **unpaid volunteer activity**, which reduces pecuniary-interest questions under 47 CFR 97.113. The stipend itself is among the questions put to the regulatory opinion.
- **Research apprentice honoraria, $1,500** (6 × $250). Paid on completion of a lab note that follows the published measurement protocol. This rewards participants who progress from the education pathway into research and lowers the barrier for people who cannot volunteer unpaid time.
- **Open-source build pipeline contract, $1,200** (fixed price). Extends Sandbox's existing automated Reticulum MeshChat build pipeline:
  - track upstream MeshChat releases automatically (builds are currently pinned to an April 2026 upstream commit);
  - add ARM64 builds for Raspberry Pi;
  - add a license file and documentation;
  - report fixes upstream.

### Component 2: Education ($13,438)

- **Instructors, $6,000:** 10 workshops × 2 instructors × $300. Each payment covers about 9–12 hours (about 3 of preparation, 3–4 of delivery, 1–2 of setup and teardown, 1–2 of follow-up), roughly $25–33 per hour.
- **Workshop networking hardware, $3,681.** Breakdown:
  - a reusable demo bench (Raspberry Pi transport nodes plus two of each supported RNode board type), $917;
  - a 20-node loaner pool that stays Sandbox property, $838;
  - 20 participant node kits at about $54. They become take-home kits (free for reduced-price places, otherwise at cost) **only if** the budgeted regulatory opinion supports that model; otherwise they join the loaner pool. Each board's FCC authorization is verified before purchase;
  - consumables.
- **Other workshop materials, $1,553:**
  - HF wire-antenna and 915 MHz antenna-building stock (W5; 2 m builds are in the ARRL request);
  - a 30-board PCB run with components (W8);
  - six RTL-SDR receivers for W4, later shared with the observatory;
  - six portable soldering irons for off-site workshops.
- **Licensing support, $900.** FCC application-fee reimbursement ($45 each) for up to 20 participants who earn a **new** license through the program (upgrades carry no FCC fee). Study materials, license manuals and exam-session supplies are requested from the ARRL Foundation instead. Together they follow ARDC's guidance that the strongest education projects "provide everything a participant needs."
- **Accessible delivery, $903:** transport cases for portable kits, plus fees and local transport for at least three sessions at accessible partner venues. Sandbox's facility is not wheelchair accessible.
- **Outreach, $400:** printing, listings, signage.

### Component 1: Community station ($9,347)

- **HF:**
  - **Icom IC-7300MK2** ($1,350): the most widely documented beginner-friendly 100 W HF/6 m transceiver, with a built-in tuner and single-cable USB for digital modes. It suits a shared station used by many newcomers.
  - **Icom IC-705** ($1,350) with automatic tuner ($200): a battery-powered, all-band, all-mode portable radio. It lets the program **bring the station to accessible venues** and run field activities, which addresses the facility's accessibility limitation directly.
- **VHF/UHF:** a dual-band FM base radio and base antenna for local repeaters, nets and simplex. Training handhelds and APRS/packet handhelds are requested separately from the ARRL Foundation (§6).
- **Antennas and feed line** sized for the **no-rooftop scenario**:
  - an end-fed half-wave for window, balcony or indoor deployment;
  - a portable vertical with a tripod mast for field and partner venues;
  - low-loss coax and common-mode chokes.

  A rooftop antenna is deferred until written landlord approval exists (Phase 2).
- **Protection ($934):** surge protectors, NEC Article 810 bonding materials and a licensed electrician, in line with ARDC's guidance to include safety equipment and permissions.
- **Power, test and computers:**
  - a 30 A supply with DC distribution;
  - a LiFePO4 battery for portable operation;
  - two NanoVNAs (shared with W5), an SWR/power meter and a 1.5 kW dummy load for safe testing and training;
  - two refurbished mini-PCs for operating positions, a UPS and a switch.

  Monitors are an in-kind donation target.
- **Storage and safety:** a lockable equipment cabinet (shared equipment needs controlled access and a loan register) and a Class C-rated extinguisher at the operating position.

### Component 3: Experimental laboratory ($4,480)

- **Receive-only observatory ($1,029):**
  - a KiwiSDR 2 public web SDR, for remote learners and public access;
  - an RX-888 MkII for multi-band WSPR/FT8 reception;
  - receive antenna and front-end protection;
  - data storage.

  It runs on an existing Sandbox server provided in-kind by the Ops initiative *(confirm)*.
- **Conducted testbed ($2,937):**
  - eight RNode boards;
  - one lab-grade USB programmable attenuator as a calibration reference *(quote needed)*;
  - four low-cost Pi-controlled step attenuators;
  - fixed attenuators, splitters/combiners and shielded enclosures;
  - a Raspberry Pi controller cluster;
  - a tinySA Ultra+ spectrum analyzer to verify levels, leakage and Part 15 configurations.

  This is the core instrument for reproducible, unattended experiments without radiating.
- **Field kits ($514):** three GPS-equipped portable measurement kits and an outdoor 915 MHz antenna (≤ 6 dBi, within Part 15 limits) for the fixed node.

### Other direct ($1,345)

- **Regulatory review, $1,000.** A written opinion on the take-home kit model, paid instructors, and the emission classification of LoRa under Part 97. ARDC permits legal costs when the results are published, and **we will publish the opinion** for the benefit of other Reticulum and LoRa educators.
- **Club station FCC fee, $45.**
- **Dissemination, $300:** presenting results at a regional hamfest or workshop.

### Indirect ($4,499, 10%)

Covers a share of facility rent, utilities and internet; an insurance rider for antenna work and off-site workshops *(confirm with carrier)*; bookkeeping; and contingency. ARDC allows up to 20%. The rest of the program's real facility cost is contributed by Sandbox (§5).

## 5. Sandbox's contribution (in-kind and cost share)

*Proposed. Confirm each item with the relevant initiative lead and the treasurer, and value it only once confirmed.*

| Contribution | Basis | Proposed value |
|---|---|---|
| Facility: station space, workshop room, lab rack space, 24/7 member access | Facility costs about $62.5K/year (rent about $54.1K plus utilities and internet, per the public ledger). The program's use is estimated at 10–15%, of which 10% of direct costs is charged as indirect. | Uncharged facility share: **to be calculated** |
| Existing equipment: 3D printers, soldering station, oscilloscope, server rack and hosting, network | Sandbox inventory (wiki) | List only; value if required |
| Self-hosted infrastructure: Forgejo with CI runners and container registry, wiki, Nextcloud, single sign-on | Operated by Sandbox's Ops initiative | List only |
| Observatory host server | Ops initiative *(confirm)* | Market value about $300–460 |
| Volunteer time: open radio and mesh nights, on-air control operators, lab volunteers, curriculum review, Ops and Fabrication support | Estimate about 400 hours in year one | Value at the current Independent Sector rate *(look up the 2026 figure)* |
| Donated or lent equipment: monitors, antenna analyzer, used HF gear from members or clubs | Donation targets; none committed | Value only when received |
| Member-funded "early investment" campaign (recommended; see strategy memo) | New Open Collective project for the lab | Actual amount raised |

## 6. ARRL Foundation request (complementary, ≤ $3,000)

**Program:** ARRL Foundation general grant. Window **February 1–28, 2027** (alternative: June 1–30, 2027). **Project:** "Licensing Pathway and Hands-On Operating Kit." No item is requested from both funders.

| Item | Qty | Unit ($) | Total ($) | Source |
|---|---:|---:|---:|---|
| Yaesu FT-65R dual-band training handhelds (supervised operating, license-class demos) | 4 | 124.95 | 499.80 | fetched |
| BTECH UV-PRO handhelds with KISS TNC (APRS and AX.25 packet: an introduction to digital amateur networking) | 2 | 197.89 | 395.78 | fetched |
| 2 m antenna-building materials (tape-measure Yagi / J-pole builds in license classes) | 15 | 20.00 | 300.00 | EST |
| License manuals (current Technician/General pools) for the lending library | 10 | 33.00 | 330.00 | EST |
| Spare batteries and speaker-mics for training handhelds | 1 | 150.00 | 150.00 | EST |
| Weatherproof carrying case for field kit | 1 | 120.00 | 120.00 | EST |
| Sales tax (8.9%) and shipping (3%) on the above | | | 213.68 | calc |
| Exam-session support at accessible venues (printing, signage) | 1 | 100.00 | 100.00 | EST |
| **Total ARRL Foundation request** | | | **2,109.26** | |

ARRL-funded antenna builds are measured with the NanoVNAs in the ARDC budget.

Notes:

- ARRL does not fund emergency-communications projects or ongoing operations. Frame this as one-time equipment for licensing education.
- The Foundation prefers applicants with other successful fundraising. Cite member support, the lab's early-investment campaign and the pending ARDC request.

## 7. Phase 2 roadmap (not requested now)

These items preserve the full ambition of the initiative. They are shown so reviewers see the trajectory, but **they are not part of this request**. A follow-on proposal would rest on year-one results.

| Item | Indicative cost | Condition |
|---|---:|---|
| Rooftop or exterior HF antenna (vertical, mount, 150 ft LMR-400, bulkhead protection, engineering review) | $4,000–5,000 | Written landlord approval |
| Expanded closed-loop testbed: programmable attenuator matrix, more nodes, conducted-TX SDR (for example HackRF Pro into dummy loads) | $5,000–8,000 | Year-one orchestrator and datasets delivered |
| Part 97 field trials of a compliant Reticulum amateur profile (33 cm / 70 cm) | $2,000–4,000 | Favorable regulatory opinion; Trustee approval |
| Train-the-trainer program and replication kits for other Southeastern hackerspaces | $8,000–15,000 | Curriculum v1.0 and demonstrated outcomes |
| APRS iGate/digipeater (for example FTM-500DR) | about $700 | Station operational |

## 8. Items to quote before submission (EST or snippet prices)

The largest estimates:

- lab-grade programmable attenuator ($700);
- electrician ($500) and NEC 810 bonding materials ($250);
- refurbished mini-PCs (snippet);
- PCB run;
- splitters, enclosures and attenuators;
- regulatory review ($1,000).

Ask Ham Radio Outlet Atlanta for a consolidated quote on the radio items. A single local vendor quote is strong budget evidence.

## 9. If ARDC invites a larger scope

Items removed to reach about $50K can be restored, about $7,800 in total:

- 15% indirect instead of 10% (+$2,250);
- 480 Program Director hours instead of 416 (+$1,920);
- a dedicated observatory host;
- study materials and exam supplies (now requested from ARRL);
- monitors;
- an antenna analyzer;
- five more participant kits;
- the full open-source contract, consumables and cable management;
- higher dissemination and venue lines;
- the two APRS handhelds, otherwise requested from the ARRL Foundation.

The full build-out comes to about $57,300.
