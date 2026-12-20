#!/usr/bin/env python3
"""Build the Sandbox Open Communications Lab budget (ARDC request) from line items.

Prices were checked 2026-12-20. Source flags:
  fetched  = price read from the vendor page (URL in equipment_sources.csv)
  snippet  = price from a search-result summary; get a quote before submission
  EST      = estimate with no source; get a quote before submission
  regular  = vendor's regular (non-holiday) price used, since purchases happen in 2027
  plan     = program planning figure (rate x quantity), not a vendor price

Run:  python3 build_budget.py   -> writes budget.csv and prints the summary tables.
"""
import csv, os

TAX = 0.089          # Georgia combined sales tax, Atlanta 30307 (Fulton or DeKalb), Q1 2027
SHIP_RADIO = 0.03    # shipping allowance, radio/computer gear
SHIP_SMALL = 0.05    # shipping allowance, small parts / boards
INDIRECT_RATE = 0.10 # of total direct costs; ARDC allows up to 20%; remaining facility share shown as in-kind cost share

# (component, category, item, qty, unit_usd, taxable, ship_rate, source_flag, note)
L = []
def add(comp, cat, item, qty, unit, taxable=True, ship=SHIP_RADIO, src="fetched", note=""):
    L.append(dict(component=comp, category=cat, item=item, qty=qty, unit=unit,
                  taxable=taxable, ship=ship, source=src, note=note))

# ---------------- PERSONNEL (no tax/shipping) ----------------
P = "Personnel"
add(P, "Personnel", "Program Director / Technical Director, 8 hrs/wk x 52 wks @ $30/hr (416 hrs)", 416, 30.00, False, 0, "plan",
    "Rate and hours proposed; board to set. Covers program management, station build, lab lead, reporting.")
add(P, "Personnel", "Station Trustee / amateur radio adviser stipend (design review, RF safety evaluation, mentoring)", 12, 100.00, False, 0, "plan",
    "Monthly stipend for design review, RF safety evaluation and mentoring; on-air control operation remains unpaid volunteer activity. Included in the regulatory opinion questions (97.113).")
add(P, "Personnel", "Research apprentice honoraria (completed lab note following protocol)", 6, 250.00, False, 0, "plan", "")
add(P, "Personnel", "Open-source build pipeline contract: MeshChat ARM64 + upstream tracking + license/docs", 1, 1200.00, False, 0, "plan",
    "Fixed-price deliverable contract.")

# ---------------- COMPONENT 2: EDUCATION ----------------
E = "Education"
add(E, "Instruction", "Workshop instructors: 10 workshops x 2 instructors @ $300", 20, 300.00, False, 0, "plan",
    "Includes prep, delivery, setup, follow-up (~10-12 hrs each).")
# Reticulum workshop hardware (from equipment research BOM)
add(E, "Workshop hardware", "Shared demo bench: Pi 5 4GB host + 2x Pi 5 1GB transport nodes + 2 of each RNode board type + switch", 1, 917.00, True, SHIP_SMALL, "fetched", "Equipment research BOM")
add(E, "Workshop hardware", "Loaner RNode pool (20 nodes, mixed Heltec V4 / RAK4631, antennas, cables)", 1, 838.00, True, SHIP_SMALL, "fetched", "Stays Sandbox property")
add(E, "Workshop hardware", "Participant node kits: take-home only if the regulatory opinion supports it, otherwise added to the loaner pool", 20, 53.86, True, SHIP_SMALL, "fetched",
    "Avg of Heltec V4 kit ($55.84) and RAK4631 kit ($51.87); verify each board's FCC authorization before purchase")
add(E, "Workshop hardware", "Consumables: replacement parts, filament, cells, printed handouts", 1, 400.00, True, SHIP_SMALL, "EST", "")
add(E, "Workshop materials", "Antenna workshop (W5): HF wire-antenna and 915 MHz element stock, coax, connectors, 1:1 balun", 1, 350.00, True, SHIP_SMALL, "EST", "2 m antenna builds are in the ARRL Foundation request")
add(E, "Workshop materials", "PCB workshop (W8): 30 boards + components", 1, 450.00, True, SHIP_SMALL, "EST", "JLCPCB/OSH Park; includes tariff")
add(E, "Workshop materials", "SDR teaching set (W4): RTL-SDR Blog V4L kits", 6, 47.95, True, SHIP_SMALL, "fetched", "Also used by observatory")
add(E, "Workshop materials", "Portable soldering irons for off-site workshops (Pinecil V2 + 65 W PD supply)", 6, 45.99, True, SHIP_SMALL, "fetched", "Pinecil $25.99 fetched; PD supply $20 EST")
add(E, "Licensing", "FCC application-fee reimbursement for new licensees from the program (upgrades carry no FCC fee)", 20, 45.00, False, 0, "plan", "FCC fee $45 once FCC 26-85 takes effect; study materials and exam supplies are in the ARRL Foundation request")
add(E, "Access", "Transport cases for portable workshop kits", 3, 120.00, True, SHIP_RADIO, "EST", "")
add(E, "Access", "Accessible partner-venue fees and local transport for >=3 off-site sessions", 1, 500.00, False, 0, "EST", "Many libraries are free; budgeted conservatively")
add(E, "Outreach", "Printing, event listings, signage", 1, 400.00, False, 0, "EST", "")

# ---------------- COMPONENT 1: STATION ----------------
S = "Station"
add(S, "HF", "Icom IC-7300MK2 100 W HF/6 m transceiver (built-in tuner, USB audio/CAT)", 1, 1349.95, src="fetched")
add(S, "HF", "Icom IC-705 portable all-band transceiver (for accessible-venue and field teaching)", 1, 1349.95, src="regular", note="Holiday price $1,249.95 ends 12/31")
add(S, "HF", "LDG Z-100Plus automatic tuner (for IC-705)", 1, 199.99)
add(S, "VHF/UHF", "Yaesu FTM-150R dual-band FM base/mobile", 1, 349.95, src="regular", note="Holiday price $249.95")
add(S, "VHF/UHF", "Comet GP-3 2 m/70 cm base antenna", 1, 108.95)
add(S, "Antennas", "Par EndFedz EF-80-10-JR end-fed half-wave (no-rooftop station antenna)", 1, 189.95)
add(S, "Antennas", "Chameleon MPAS Lite portable vertical (field and partner venues)", 1, 303.96)
add(S, "Antennas", "Portable tripod + fiberglass mast", 1, 199.95, src="EST", note="Model replaced; price to confirm")
add(S, "Feed line", "LMR-400-class coax 100 ft with PL-259", 1, 304.95)
add(S, "Feed line", "RG-8X-class coax 100 ft with PL-259", 2, 119.95)
add(S, "Feed line", "PL-259 connectors", 8, 3.49)
add(S, "Feed line", "Common-mode chokes (LDG RU-1:1)", 2, 39.99)
add(S, "Protection", "Coax surge protectors (Alpha Delta ATT3G50U)", 2, 68.95)
add(S, "Protection", "NEC Art. 810 bonding materials (#6 Cu, bus bar, clamps)", 1, 250.00, src="EST")
add(S, "Protection", "Licensed electrician: bonding and antenna entry", 1, 500.00, taxable=False, ship=0, src="EST")
add(S, "Power", "Samlex SEC-1235M 30 A 13.8 V supply", 1, 224.70)
add(S, "Power", "West Mountain RIGrunner 4005-C DC distribution", 1, 92.95)
add(S, "Power", "Anderson Powerpole PP30 25-pair kits", 2, 31.99)
add(S, "Power", "Bioenno 20 Ah LiFePO4 battery + 6 A charger (portable/field)", 1, 227.94)
add(S, "Test", "NanoVNA-H4 vector network analyzers (also W5)", 2, 109.95)
add(S, "Test", "Diamond SX-200 SWR/power meter", 1, 93.95)
add(S, "Test", "Palstar DL1500 dummy load", 1, 289.95)
add(S, "Computers", "Refurbished mini-PCs for 2 operating positions (OptiPlex 7070 Micro class)", 2, 309.99, src="snippet")
add(S, "Computers", "1500 VA sine-wave UPS", 1, 239.95, src="snippet")
add(S, "Computers", "Gigabit switch", 1, 27.99, src="snippet")
add(S, "Storage/safety", "Lockable steel equipment cabinet + freight", 1, 635.00, src="fetched", note="$485 + $150 freight EST")
add(S, "Storage/safety", "Class C-rated extinguisher at operating position", 1, 76.49, src="snippet")

# ---------------- COMPONENT 3: LABORATORY ----------------
R = "Laboratory"
add(R, "Observatory", "KiwiSDR 2 public web SDR (0-30 MHz)", 1, 395.00)
add(R, "Observatory", "RX-888 MkII direct-sampling SDR (WSPR/FT8 multi-band reception)", 1, 175.00, src="snippet")
add(R, "Observatory", "HF receive antenna + GPS antenna for observatory", 1, 120.00, src="EST")
add(R, "Observatory", "Front-end protection / filters", 1, 80.00, src="EST")
add(R, "Observatory", "2 TB SSD for observatory data (host: existing Sandbox server, in-kind)", 1, 150.00, src="EST", note="Host server provided in-kind by Ops; confirm")
add(R, "Testbed", "RNode boards dedicated to conducted testbed (Heltec V4)", 8, 26.97, ship=SHIP_SMALL)
add(R, "Testbed", "USB programmable attenuator, lab grade (RUDAT-6000-60 class), calibration reference", 1, 700.00, src="EST", note="Quote needed")
add(R, "Testbed", "Low-cost digital step attenuator modules (0-31.5 dB), Pi-controlled", 4, 30.00, ship=SHIP_SMALL, src="EST")
add(R, "Testbed", "Fixed SMA attenuators (10/20/30 dB)", 16, 15.00, ship=SHIP_SMALL, src="EST")
add(R, "Testbed", "4-way SMA power splitter/combiners (900 MHz)", 4, 60.00, ship=SHIP_SMALL, src="EST")
add(R, "Testbed", "Shielded enclosures (die-cast + RF gasket)", 8, 45.00, ship=SHIP_SMALL, src="EST")
add(R, "Testbed", "SMA cables and adapters", 1, 200.00, ship=SHIP_SMALL, src="EST")
add(R, "Testbed", "Testbed controller: Pi 5 4GB + 2x Pi 5 1GB + PSUs + microSD", 1, 298.70, ship=SHIP_SMALL)
add(R, "Testbed", "tinySA Ultra+ spectrum analyzer (levels, leakage, Part 15 checks)", 1, 219.95)
add(R, "Field", "Field measurement kits: T-Beam Supreme w/ GPS + 18650 + whip + case", 3, 100.91, ship=SHIP_SMALL)
add(R, "Field", "Outdoor 915 MHz antenna (<= 6 dBi) + jumper for fixed node", 1, 89.97, src="EST")
add(R, "Field", "USB hubs, mounting hardware", 1, 60.00, ship=SHIP_SMALL, src="EST")

# ---------------- OTHER DIRECT ----------------
O = "Other direct"
add(O, "Compliance", "Regulatory/legal review (kits, compensation, LoRa emission class); results published", 1, 1000.00, False, 0, "EST",
    "ARDC allows legal costs if results are published")
add(O, "Compliance", "Club station FCC application fee", 1, 45.00, False, 0, "plan", "")
add(O, "Dissemination", "Presenting results at a regional hamfest / workshop (table, printing, travel)", 1, 300.00, False, 0, "EST", "")


def line_total(x):
    # Round each component to cents so line totals, subtotals and the grand total agree exactly.
    base = round(x["qty"] * x["unit"], 2)
    tax = round(base * TAX, 2) if x["taxable"] else 0.0
    ship = round(base * x["ship"], 2)
    return base, tax, ship, round(base + tax + ship, 2)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    rows, comps = [], {}
    for x in L:
        base, tax, ship, tot = line_total(x)
        rows.append([x["component"], x["category"], x["item"], x["qty"], f"{x['unit']:.2f}", f"{base:.2f}",
                     f"{tax:.2f}", f"{ship:.2f}", f"{tot:.2f}", x["source"], x["note"]])
        comps[x["component"]] = comps.get(x["component"], 0) + tot
    direct = sum(comps.values())
    indirect = direct * INDIRECT_RATE
    total = direct + indirect
    with open(os.path.join(here, "budget.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["component", "category", "item", "qty", "unit_usd", "subtotal_usd", "sales_tax_usd",
                    "shipping_usd", "line_total_usd", "price_source", "note"])
        w.writerows(rows)
        w.writerow([])
        for c, v in comps.items():
            w.writerow(["SUMMARY", c, "", "", "", "", "", "", f"{v:.2f}", "", ""])
        w.writerow(["SUMMARY", "Total direct", "", "", "", "", "", "", f"{direct:.2f}", "", ""])
        w.writerow(["SUMMARY", f"Indirect {INDIRECT_RATE:.0%} (facility share, insurance, accounting, contingency)", "", "", "", "", "", "", f"{indirect:.2f}", "", ""])
        w.writerow(["SUMMARY", "TOTAL REQUEST", "", "", "", "", "", "", f"{total:.2f}", "", ""])
    print(f"{'Component':<16}{'Total':>12}{'Share':>8}")
    for c, v in comps.items():
        print(f"{c:<16}{v:>12,.2f}{v/total:>8.1%}")
    print(f"{'Direct':<16}{direct:>12,.2f}")
    print(f"{'Indirect':<16}{indirect:>12,.2f}  ({INDIRECT_RATE:.0%} of direct)")
    print(f"{'TOTAL':<16}{total:>12,.2f}")
    # per-category detail
    cats = {}
    for x in L:
        k = (x["component"], x["category"]); cats[k] = cats.get(k, 0) + line_total(x)[3]
    print()
    for (c, cat), v in cats.items():
        print(f"  {c:<14}{cat:<20}{v:>10,.2f}")
    est = sum(line_total(x)[3] for x in L if x["source"] in ("EST", "snippet"))
    print(f"\nLines needing quotes (EST/snippet): {est:,.2f} ({est/direct:.1%} of direct)")

if __name__ == "__main__":
    main()
