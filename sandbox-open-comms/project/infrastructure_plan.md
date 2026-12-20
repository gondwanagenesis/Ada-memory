# Infrastructure Plan

*Three functional areas inside Sandbox's 3rd-floor space: (A) amateur radio station, (B) teaching and assembly area, (C) experimental bench. All furniture is built by members with Sandbox's existing tools; grant money buys materials only. Every purchase must trace to a workshop, a station session or a research deliverable (see the "Purpose" column in `budgets/ardc_budget.xlsx`).*

## 1. Inventory first (pre-submission task)

The wiki inventory is minimal (computers, CNC, projectors, 3D printers, about 14 monitors, an embroidery machine, a server rack; an oscilloscope was "sourced"). **No radio, SDR, soldering or RF test equipment is publicly recorded.** Before final budgeting, complete this register (a spreadsheet in the private drive; summary into the application):

| ID | Item | Make/model | Qty | Condition (works/untested/broken) | Owner (communal/private/loan) | Location | Proposed use (A/B/C) | Est. value | Photo? |
|---|---|---|---|---|---|---|---|---|---|
| e.g. INV-001 | Desktop PC | Dell OptiPlex … | 1 | works | communal | rack shelf | A station PC | $150 | ✓ |

**Priority checklist:** laptops (loaners for workshops); small-form-factor PCs (station PC and bench host); monitors (already plentiful); network switches and Wi-Fi APs; Raspberry Pis and other SBCs; soldering irons and stations; multimeters; oscilloscope; bench power supplies; any HTs, SDRs (RTL-SDR, HackRF, Pluto), LoRa boards; coax, connectors, adapters; plywood or lumber stock; shelving; power strips (UL-listed only).

**Rule:** if a working item exists, remove the corresponding budget line or downgrade it to "spare or replacement".

## 2. Space layout (to be confirmed by membership consensus)

| Area | Footprint | Requirements |
|---|---|---|
| A. Station | about 6 ft × 3 ft desk plus chair clearance (about 40 sq ft) | Near a window or an existing cable entry; a dedicated outlet circuit if available; away from the bench to avoid cross-coupling; visible from the main room for open-house demos |
| B. Teaching / assembly | 2 benches, 8 ft × 2.5 ft, plus stools (about 120 sq ft including aisles), or the existing main tables used at workshop times | Ventilation for soldering fume extraction; grounded outlets; projector line of sight |
| C. Experimental bench | about 6 ft × 2.5 ft bench plus a lockable cabinet (about 30 sq ft) | ESD mat; quiet location; **lockable storage** for SDRs (so transmit-capable hardware is never used unsupervised); separate from the station's computers and network |
| Storage | 8 ft wall run, French cleat plus shelf | Labeled bins for kits, a check-out log |

Dedicated area is about 200–300 sq ft, plus about 6 hours a week of main-room use for workshops. This is the basis for the facility share inside indirect costs. Recompute once the floor area is known (RFI B5).

## 3. Component A: amateur radio station

### 3.1 Operating scope

- **HF** (all bands, 100 W maximum; mostly digital modes such as FT8 and FT4, plus SSB) for General-class and higher control operators.
- **VHF/UHF** FM and APRS (Atlanta repeaters, APRS digipeaters, local nets).
- **Digital and networked:** FT8 and Winlink via software; APRS built into the mobile rig; AX.25 packet through a sound-card interface. All open and unencrypted.
- **Receive-only SDR displays** for demonstrations, using existing or low-cost RTL-SDRs.
- **Remote/accessible operating:** remote control via the open-source *wfview* or Hamlib `rigctld` running on a small station server. This lets a licensed control operator run supervised sessions for participants at an accessible venue. It must comply with the remote-control rules in 97.109 and 97.213; the adviser reviews the setup.

### 3.2 Equipment (Recommended scope; prices are planning estimates and need quotes)

| Item | Example model | Est. cost | Notes |
|---|---|---:|---|
| HF/6 m transceiver, 100 W | Icom IC-7300MK2 | $1,400 | List $1,499.95; seen at $1,349–1,399 (Dec 2026). Built-in USB audio and CAT for digital modes; widely supported by open-source software |
| VHF/UHF mobile with APRS | Yaesu FTM-200DR | $550 | Seen at $529–550 |
| 13.8 V power supplies ×2 | Powerwerx SPS-30DM | $300 | $149.99 each (manufacturer); separate supplies for HF and VHF |
| HF antenna (permanent) | Multiband end-fed half-wave with 49:1 transformer, or a vertical (adviser's choice once the roof plan is known) | $300 | Plan A; plus rope and insulators |
| VHF/UHF base antenna | Diamond X50A | $100 | $94.95 (2025 Diamond price sheet) to $99.99 |
| Non-penetrating roof mount and mast | — | $250 | Plan A only, subject to landlord approval |
| Portable HF antenna kit | Portable vertical or EFHW field kit | $250 | Plan B base case, plus accessible-venue demos |
| Coax | LMR-400, 2 × 100 ft | $390 | About $1.72–1.94/ft |
| Connectors and crimp tool | N/PL-259 crimp set | $150 | — |
| Coax surge protectors ×2 | Alpha Delta ATT3G50U | $140 | $69.95–69.99 each |
| Grounding and bonding hardware | Copper bus bar, #6 AWG, clamps | $220 | Installed under electrician and adviser supervision |
| Digital-mode interface | Digirig or equivalent | $100 | For packet and Winlink via the VHF rig |
| SWR/power meter and 100 W dummy load | — | $180 | Teaching and safety checks |
| Station server | Raspberry Pi 5 kit | $150 | wfview server, logging, APRS gateway |
| Headsets ×2, cabling, Powerpole, fuses, ferrites | — | $240 | — |
| Class C (CO₂) fire extinguisher, RF-exposure signage | — | $70 | Safety |
| Station PC, monitors | **Existing** | $0 | Use inventory (in-kind) |
| **Subtotal before tax and shipping** | | **$4,790** | Plus about 8.9% sales tax and about $200 shipping |

### 3.3 Antenna feasibility

**Plan A: rooftop, needs written landlord permission (RFI B5).**
- VHF/UHF vertical and HF antenna on non-penetrating mounts or an existing structure.
- Coax enters through an existing penetration or a weatherproof window feedthrough.
- Surge protectors at the entry point, bonded to the building grounding electrode system per NEC Article 810, verified by a licensed electrician ($800 budgeted).
- The landlord letter must cover: antenna placement, cable route, access for maintenance, insurance, and removal at lease end.

**Plan B: portable base case, used if permission is denied or delayed.**
- Indoor or window-mounted VHF/UHF antenna for local repeaters and APRS.
- HF via the portable kit at nearby parks. Parks-on-the-Air style outings double as outreach.
- HF digital receive demonstrations using a public web SDR.
- The station desk, radios and curriculum are unchanged. Only the HF antenna moves.

**Do not budget a tower.** None is needed for the stated outcomes.

### 3.4 Safety and compliance checklist (adviser sign-off before first transmission)

- [ ] Routine RF-exposure evaluation completed for each antenna, frequency and power combination (47 CFR 1.1307(b), 1.1310) and filed in the station manual.
- [ ] Grounding, bonding and surge protection inspected; disconnect procedure posted.
- [ ] Power supplies on dedicated, UL-listed power strips; no daisy-chaining; extinguisher mounted.
- [ ] Station license posted: club call sign or trustee arrangement (see compliance file); control-operator roster; logbook.
- [ ] Station computers on a network segment separate from the experimental bench and member services.

## 4. Component B: teaching and assembly area

| Item | Qty | Unit | Total | Purpose |
|---|---:|---:|---:|---|
| Reusable LoRa node lab kits (RNode-supported board, antenna, battery, USB cable; enclosure 3D-printed in-house) | 16 | $55 | $880 | Sessions 2–6 |
| Take-home starter node kits (board, antenna, cable) | 30 | $35 | $1,050 | First-time builders keep their node, so they can keep participating from home |
| Raspberry Pi 5 gateway and transport-node kits | 6 | $125 | $750 | Session 5; permanent Sandbox transport node |
| Isolated workshop LAN (managed switch plus 2 Wi-Fi APs) | 1 | $280 | $280 | Sessions 1, 5 and 9 |
| Soldering irons (Pinecil-class) with stands and tips | 8 | $40 | $320 | Session 3; repair days |
| Fume extractors | 2 | $80 | $160 | Health and safety |
| Digital multimeters | 8 | $30 | $240 | Sessions 3–4 |
| Consumables (solder, wire, connectors, heat-shrink, PLA filament) | — | — | $400 | All hands-on sessions |
| **Subtotal before tax and shipping** | | | **$4,080** | |

Antenna analysis in Session 4 uses the NanoVNA units budgeted under the experimental bench. Those units are shared and scheduled; they are not double-funded.

## 5. Component C: experimental bench

See `research/research_plan.md` §5 for the full bill of materials, the measurement chain and the safety interlocks. Summary:

- **Two identical benches.** Bench A stays at Sandbox. Bench B is loaned to the independent replicator, then returns for workshops.
- **Each bench:** a transmit/receive SDR pair, fixed and step attenuators, a power combiner for impairment injection, a shielded enclosure and SMA cabling.
- **Shared instruments:** a low-cost spectrum analyzer (for leakage checks) and a VNA.
- **Host computer:** an existing machine from inventory, dedicated to the bench and **not** connected to station control.
- **Multi-channel extension (Phase B):** two separately powered nodes, each with a Red Pitaya STEMlab, audio interface, magnetic-induction coils, magnetometer, optical and acoustic kits, a GNSS timing module and artifact sensors, plus a member-built motorized linear and rotation stage (about $1,200 per node; see `research/multi_channel_extension.md` §3). The stage and coil formers are 3D-printed and CNC-cut in-house.

## 6. Furniture and storage (member-built)

### 6.1 Pieces

| Piece | Size (W × D × H) | Construction |
|---|---|---|
| Station desk with hutch shelf | 72 × 30 × 29 in; hutch shelf 72 × 12 in, 14 in above desk | 3/4 in plywood top with doubled front edge; 2×4 apron frame; laminated 2×4 legs; lower shelf 10 in off the floor for power supplies; rear cable tray; ground bus bar mounted under the rear apron |
| Assembly benches ×2 | 96 × 30 × 36 in (stool height) | 3/4 in plywood top (full sheet ripped to 30 in); 2×4 frame; 96 × 18 in lower shelf; front edge banded for durability |
| Lab bench | 72 × 30 × 30 in | As station desk; ESD mat and ground point; rear power strip; overhead 12 in instrument shelf; **lockable cabinet** below for SDR storage |
| Wall storage | 8 ft run | French cleat rail (plywood rips at 45°), cleat-mounted shelf and bin rails; labeled kit bins with a check-out log |
| Mobile kit cart | 24 × 36 in | Plywood box on 4 locking casters; carries portable kits to the accessible venue |

### 6.2 Cut and material list (planning)

| Material | Qty | Est. unit | Est. total |
|---|---:|---:|---:|
| 3/4 in birch or sanded plywood, 4 × 8 ft | 5 sheets | $70 | $350 |
| 2×4×8 ft studs (select) | 24 | $5 | $120 |
| Structural screws, pocket screws, bolts, corner brackets | — | — | $90 |
| Water-based polyurethane, sandpaper, edge banding | — | — | $90 |
| ESD bench mats with wrist straps and ground cords | 2 | $45 | $90 |
| Locking casters | 4 | $15 | $60 |
| Lockable cabinet hardware (hasp, padlock, hinges) | — | — | $40 |
| Parts bins and organizers | — | — | $150 |
| Cable management (trays, J-hooks, Velcro) | — | — | $80 |
| UL-listed surge-protected power strips | 6 | $25 | $150 |
| Monitor arms | 2 | $40 | $80 |
| **Subtotal before tax** | | | **$1,300** |

**Sheet allocation:**

| Sheet | Pieces cut from it |
|---|---|
| 1 | Station top 72 × 30 + hutch shelf 72 × 12 + offcut |
| 2 and 3 | One bench each: top 96 × 30 + shelf 96 × 18 |
| 4 | Lab top 72 × 30 + instrument shelf 72 × 12 |
| 5 | French cleats, cart box, lower shelves |

CNC-cut joinery is optional. Members' labor is recorded as in-kind (hours × a nominal $25/h; not budgeted).

**Electrical-safety rules for all areas:** grounded outlets only; no daisy-chained strips; cords never cross walkways; soldering only at benches with fume extraction; and battery charging (LiPo or Li-ion) only in a fire-resistant bag or container.
