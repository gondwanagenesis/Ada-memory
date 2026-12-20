> Research notes compiled 2026-12-20 from public sources by research assistants working for the grant team. Quotes and URLs are as captured on that date. Verify before relying on any item, and treat interpretations marked [I] as non-authoritative.

# Equipment cost findings — Sandbox Atlanta station + comms lab (checked 2026-12-20)

Companion data: /tmp/claude-0/s/867920732428/scratchpad/equipment_prices.csv (111 rows; every row has source URL + provenance note)
Raw pages (untrusted): /tmp/claude-0/s/867920732428/scratchpad/raw_equip/
Calc scripts: /tmp/claude-0/s/867920732428/scratchpad/scripts/build_csv.py, packages.py

## Provenance legend (see CSV `notes`)
- **fetched** = page retrieved in-session, price parsed from schema.org JSON-LD / Shopify JSON / page text.
- **search snippet** = price from search-engine summary; page not retrieved (blocked or JS). Lower confidence.
- **ESTIMATE** = no source; my planning figure. Replace with quotes before submission.
Retailer access: GigaParts, Rokland, LilyGO, RAK, PiShop, Adafruit, SparkFun, Bioenno, Vibroplex, Elecraft, KiwiSDR, airspy.us, Siglent, Brother, Uline, R&L (homepage only) worked. DX Engineering (Imperva), HRO (403), Powerwerx (Cloudflare), MyAntennas (429), Zoro (403) blocked automated access → not used as primary sources.

## Key findings / caveats
1. **Icom IC-7300 superseded by IC-7300MK2** (GigaParts $1,349.95, list $1,499.95; R&L $1,348.95 special to 12/25/26). Legacy IC-7300 still in stock $1,049.95 ($949.95 after $100 rebate, expires 2026-12-31).
2. **Several current prices are holiday/rebate prices** (FT-710 $1,049.95 vs earlier $1,199–1,299; FTM-150R $249.95 vs reg $349.95; IC-705 $1,249.95 vs reg $1,349–1,399). If purchases occur after a 2027 award, budget at regular prices or rely on the 10% contingency.
3. **Stock churn is severe**: many GigaParts items OOS/backorder (Diamond X50A, SX-200, AA-55 Zoom, Alpha Delta ATT3G50U, RIGrunner, FTM-500DR, Airspy HF+ Discovery, G90). Plan alternates and buy from 2–3 dealers (GigaParts, HRO Atlanta, R&L, DX Engineering).
4. **MFJ closed (2024)**: MFJ-branded stock still appears (e.g., MFJ-1984MP $89.95 OOS) — avoid; no factory support. Current PSU brands: Samlex, Powerwerx, Astron, (Alinco DM-330MVT discontinued per search results).
5. **RTL-SDR Blog V4 is EOL**; replacement V4L kit $47.95 / dongle $37.95. rtl-sdr.com advises US buyers to use its Amazon US store to avoid tariff surprises.
6. **Raspberry Pi memory-driven price hikes**: Pi 5 4GB $110, 8GB $175 (PiShop; Adafruit $130/$200). **Pi 5 1GB $45** is in stock and adequate for `rnsd` transport nodes. Pi Zero 2 W $17.25 but OOS.
7. **RNode firmware 1.86** officially supports: LilyGO T-Beam v1.1 (SX1276/8, SX1262/8), T-Beam Supreme, T-Deck, LoRa32 v1.0/2.0/2.1, T3S3 (SX1276/8, SX1262/8, SX1280), T-Echo; Heltec LoRa32 v2/v3/v4, Heltec T114; RAK4631; Seeed XIAO ESP32S3 + Wio-SX1262; homebrew ATmega1284p/2560, Feather ESP32, generic ESP32 (source: github.com/markqvist/RNode_Firmware README, a public mirror). README warns of fake/LLM-generated "RNode" products sold at inflated prices — flash boards ourselves with `rnodeconf --autoinstall` or Liam Cottle's web flasher; community vendors listed: Liberated Embedded Systems, Simply Equipped.
8. **Direct-from-China LoRa prices exclude shipping + US tariffs** (LilyGO T3S3 $15.31, Heltec V4 $19.90–26.90). Budget at US-reseller prices (Rokland) which embed tariffs; LilyGO's US-warehouse T-Beam Supreme ($33.30–35.88) is a good middle path.
9. **JLCPCB** requires DDP for US individual orders and pre-collects tariffs (rates adjusted 2026-03-17; search snippet says ~35% for PCBs). OSH Park (US) = $5/sq in per 3 copies, no tariff.
10. **HRO Atlanta** location per ARRL dealer list/directories (search results; hamradio.com returned 403): **6071 Buford Hwy NE, Suite A, Atlanta GA 30340** (Doraville/Chamblee area, not Norcross); 770-263-0700. Confirm by phone. Local pickup saves shipping on heavy items; GA tax still applies.
11. **FT-891 and G90 lack USB audio** → digital modes need an external interface (e.g., Digirig; price not verified). IC-7300MK2, FT-710, IC-705, X6200 have built-in USB audio/CAT.

## Sales tax / shipping assumptions
- **Georgia DOR General Rate Chart, Oct 1–Dec 31 2026 and Jan 1–Mar 31 2027: Fulton (Atlanta) 8.9% and DeKalb (Atlanta) 8.9%** → 30307/Little Five Points is 8.9% on either side of the Fulton/DeKalb line (PDFs saved: raw_equip/dor_rate_2026q4.pdf, dor_rate_2027q1.pdf). Georgia does not broadly exempt 501(c)(3)s from sales tax — confirm whether the legal applicant holds any specific exemption; assume 8.9%.
- Shipping: 3% of subtotal for ham gear (many dealers free-ship over thresholds; heavy items/freight extra); 5% for small-parts orders (LoRa, Pi). Cabinet freight separately estimated $150.
- Contingency 10% on (subtotal + tax + shipping). Services (electrician) taxed in model for simplicity (slightly conservative).

## Package totals (computed in packages.py)
| Package | Subtotal | Tax 8.9% | Ship 3% | Contingency 10% | Total |
|---|---|---|---|---|---|
| Lean | $4,256 | $379 | $128 | $476 | **$5,239** |
| Recommended | $14,610 | $1,300 | $438 | $1,635 | **$17,984** |
| Expanded + rooftop | $18,555 | $1,651 | $557 | $2,076 | **$22,839** |

Lean = FT-710 only HF rig (portable demos on battery), FTM-150R + 2×FT-65R, GP-3, Digitenna + DIY dipole, 2×RG-8X 100', 1 choke/arrestor, bonding materials, SPS-30DM, RIGrunner, Powerpole, 20Ah LiFePO4+charger, NanoVNA-H4, small dummy load, 1 meter, 4×RTL-SDR V4L, 1 budget mini-PC + monitor + switch, 2 Pinecils + consumables, extinguisher, first aid, labeler. Assumes scope, bench meters, storage already owned.
Recommended = IC-7300MK2 + IC-705 + LDG Z-100Plus; FTM-150R, 4×FT-65R, 2×BTECH UV-PRO (APRS), GP-3; Par EF-80-10-JR-KW + Chameleon MPAS Lite + DIY dipole kit; LMR-400-class 100' + 2×RG-8X 100'; 2 chokes, 2 arrestors, bonding materials + electrician ($750 est); tripod mast; Samlex SEC-1235M, RIGrunner, 2×Powerpole kits, 2×20Ah LiFePO4+chargers; 2×NanoVNA-H4, AA-55 Zoom, SX-200, Palstar DL1500 + DL-1501, Siglent SDS804X HD, tinySA Ultra+, 3×Klein MM420; 6×RTL-SDR V4L, RSPdx-R2, Airspy HF+ Discovery, KiwiSDR 2, RX-888 MkII + HF RX antenna, HackRF Pro; 4 refurb OptiPlex 7070 Micro (2 positions, logging server w/ 2TB SSD, skimmer host), 2 monitors, switch, UPS; 2×FX-888DX, 6×Pinecil + PD supplies, ESD mats, consumables, 30-board PCB run; cabinet + freight, 2 extinguishers, first aid, labeler, cable mgmt.
Expanded = Recommended + Hustler 6-BTV + roof mount/radials (est $400) + LMR-400 150' + bulkhead arrestor + ground clamp + extra bonding/electrician + roof structural/landlord review (est $750) + FTM-500DR (APRS/C4FM iGate/digipeater) + 8 dBi outdoor 915 MHz antenna.

## Reticulum / LoRa workshop BOM (~10 workshops)
Per-participant take-home kit options (US-reseller pricing):
- Kit 1 Heltec V4 ($26.97 Rokland) + 915 whip $11.97 + USB-C $4.95 + 1S LiPo (est $9.95) + printed case (est $2) = **$55.84**
- Kit 2 RAK4631 WisBlock starter kit US915 incl. antenna ($34.97 Rokland; $29.99 RAK direct) + USB-C + LiPo est + case = **$51.87** (lowest power; best for battery nodes)
- Kit 3 T-Beam Supreme + 18650 + USB-C + case = **$69.41** (Rokland) / **$51.32** (LilyGO US warehouse) — GPS, built-in 18650 holder
- Kit 0 XIAO ESP32S3 + Wio-SX1262 ($15.97) + cable + case = **$22.92** (bare minimum / loaner)
Shared demo bench (one-time) = **$917**: Pi 5 4GB (MeshChat/NomadNet host) + 2×Pi 5 1GB transport nodes, PSUs, microSD, cooler; 2 each of T-Beam Supreme, RAK kit, Heltec V4, T3S3, XIAO (cross-platform demos); 4 whips; 8 dBi outdoor antenna + jumper + surge arrestor (est); 18650s; 10 USB cables; switch; USB hub (est).
Loaner pool 20 nodes (10 Heltec V4 + whip, 10 RAK kits, cables) = **$838**.
Take-home kits 40 × $53.86 (avg Kit1/Kit2) = **$2,154**.
Consumables (10% replacement allowance, 4 kg filament est, spare cells, handouts) = **$497**.
**Subtotal $4,406; +8.9% tax $392; +5% shipping $220; +10% contingency $502 = $5,521.**
To fit the preliminary $4,500 *fully loaded*: cut take-home kits to 25 (≈$4,408 loaded) or keep 40 kits and treat $4,500 as pre-tax.

## Likely already owned at a hackerspace (verify inventory first)
Soldering stations/irons, multimeters, oscilloscope, 3D printers + filament, ESD mats, bench PSUs, PCs/monitors/switch/UPS, label printer, first-aid kit, extinguishers (landlord may already provide/inspect), storage shelving, Raspberry Pis, USB cables, hand tools, crimpers (Powerpole crimper not priced).

## Loan / donation candidates
Retired business PCs/monitors (DRAM shortage makes these valuable), oscilloscope/analyzers from members, used HF rigs or antennas via local clubs/estates (verify condition), RTL-SDRs, coax and connectors, LiFePO4 packs. Do not list any loan as committed until confirmed in writing.

## Regulatory notes tied to equipment
- LoRa nodes at 902–928 MHz: run encrypted Reticulum traffic under Part 15 (unlicensed) settings and within Part 15 power/antenna limits; amateur (Part 97, 33 cm) operation must not use encryption intended to obscure meaning. Verify FCC equipment authorization of each board/module (RAK4630/4631 marketed as certified; confirm LilyGO/Heltec FCC IDs).
- HackRF/RX-888/KiwiSDR: HackRF transmit output is unfiltered — transmit only into dummy loads/attenuators or, on amateur bands, under a licensed control operator with external filtering meeting §97.307 spurious limits.
- KiwiSDR public web SDR needs an internet-reachable port (proxy service exists) — coordinate with Sandbox network admin.
- Antennas/coax entry: NEC 810 bonding to building grounding electrode system; landlord approval for any roof/balcony/window installation.
