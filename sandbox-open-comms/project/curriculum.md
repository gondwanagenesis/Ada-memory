# Open Curriculum: "From Mesh to Ham to Lab"

*Draft v0.1. To be published under **CC BY-SA 4.0** (text, slides, diagrams), with code under **MIT** and hardware designs under **CERN-OHL-S v2**, in a Sandbox Forgejo repository (`sbx/open-comms-curriculum`, proposed). These licenses are on ARDC's preferred list. The curriculum builds on existing Sandbox material rather than replacing it: the 2025/2026 "Using Reticulum with Meshchat" tutorial, the interfaces file, Sandbox's Nomad Network page, and the MeshChat AppImage pipeline.*

## Format

| Parameter | Plan |
|---|---|
| Sessions | 12 workshops in Year 1: 8 core, 2 radio-bridge, 2 advanced lab |
| Length | 3 hours (about 2.5 h hands-on) |
| Capacity | 10 seats (lab sessions 8), two instructors each |
| Cost to participants | **Free.** Take-home node kit provided to first-time builders; suggested donation to Sandbox. Being free also avoids the paid-events approval process. |
| Accessible delivery | At least 3 sessions (1, 7 and 10) repeated or held at an accessible venue (target: Joan P. Garner Library at Ponce de Leon or a partner space) using portable kits |
| Age | 18+ by default; 14–17 with guardian consent under the safeguarding procedure |
| Prerequisites | None for sessions 1–4 and 7; a laptop helps (8 loaner laptops from Sandbox stock, pending inventory) |
| Assessment | Each session ends with a short practical check, e.g. "your node announces and is reachable from the instructor's node". Completion is logged per participant (pseudonymous ID). |

## Regulatory boundary built into the syllabus

- **Sessions 1–6 and 9** use wired Ethernet, Wi-Fi and **Part 15 LoRa (902–928 MHz)** at legal power. Reticulum's default encryption is fine on these links and is taught openly.
- **Sessions 7, 8 and 10** cover amateur radio. Amateur transmissions use only open, publicly documented, unencrypted modes (FT8, APRS, AX.25 packet, voice), with station identification and a licensed control operator present. Participants are taught *why*: 47 CFR 97.113(a)(4) prohibits messages encoded to obscure their meaning.
- **Sessions 11–12** use the cabled, shielded experimental bench. Nothing is radiated.

## Session plan

| # | Title | Learning outcomes | Hands-on activity and practical check | Kit / equipment | Builds on |
|---|---|---|---|---|---|
| 1 | **Networks without the Internet: Reticulum fundamentals** | Explain identities, destinations, announces, transport nodes and paths; contrast with IP routing | Install RNS and MeshChat; join the Sandbox LAN interface; reach Sandbox's Nomad Network page; send an LXMF message. *Check: message delivered and path shown.* | Loaner laptops, workshop LAN, Pi transport node | Sandbox tutorial and interfaces file |
| 2 | **Build a LoRa node** | Flash RNode firmware; configure an RNode interface; know Part 15 limits | Flash a LoRa board; configure the frequency plan; two-node link across the room. *Check: node-to-node announce received.* | Lab LoRa kits; take-home kit | Reticulum manual (RNode chapter) |
| 3 | **Electronics and soldering fundamentals** | Safe soldering; Ohm's law; battery safety; multimeter use | Solder headers and battery connector; assemble a 3D-printed enclosure; measure voltage and current draw. *Check: node runs on battery and the measured draw is logged.* | Soldering stations, multimeters, fume extraction | Repair-day culture, Fabrication Initiative |
| 4 | **Antennas and RF fundamentals** | Wavelength, impedance, SWR, gain; read a VNA sweep | Build a quarter-wave ground-plane antenna for 915 MHz; sweep it on a NanoVNA; compare RSSI and SNR against the stock antenna. *Check: SWR plot plus a before/after link measurement.* | NanoVNA, coax jumpers, wire and connectors | — |
| 5 | **Linux gateways, IP networking and 44Net** | Run a Reticulum transport node on Linux; use `rnstatus`, `rnpath`, `rnprobe`; IP addressing and routing; connect a gateway to ARDC's 44Net via 44Net Connect (WireGuard); network hygiene | Configure a Raspberry Pi gateway bridging LoRa to the LAN; diagnose an injected fault. *Check: fault found and fixed.* | Pi gateway kits, isolated workshop switch and APs | Sysop meetups; Ops Initiative |
| 6 | **A community mesh, measured** | Formulate a testable question; control variables; record data | Multi-hop mesh across the floor and building: measure hop count, latency and delivery ratio versus placement. *Check: a group dataset and a one-paragraph finding.* | All node kits | Bridges to the research track |
| 7 | **From mesh to ham radio** | What amateur radio offers (bands, modes, community); license classes; Part 97 essentials (ID, control operator, no encryption, no business use) | Station tour; receive-only SDR exploration of local repeaters, APRS and FT8; licensing-pathway walkthrough. *Check: decode an APRS or FT8 signal.* | Station, RTL-SDR receivers | — |
| 8 | **Digital modes on the air (supervised)** | Operate FT8, APRS or packet legally; logging; third-party and guest operation | Licensed control operator supervises guest operation; log contacts; send an APRS position from the station. *Check: logged contact or APRS packet visible on a public map.* | HF/VHF station | Requires the station adviser or a volunteer control operator |
| 9 | **Contributing to open source** | Git basics; licenses; reproducible builds; documentation as contribution | Fork the curriculum repository on Sandbox Forgejo and fix or improve a page; case study of the MeshChat build workflow. *Check: merged pull request.* | Forgejo | MeshChat pipeline |
| 10 | **License study jam and exam referral** | Navigate the 2026–2030 Technician question pool; study strategy | HamStudy practice exams; borrow a manual; register for the Atlanta VE Team session (free, second Sunday monthly). *Check: practice-exam score recorded; exam date chosen.* | Lending library (ARRL-funded, if awarded) | — |
| 11 | **Advanced lab I: SDR fundamentals on the bench** | IQ samples, modulation, noise, BER versus SNR; compare against theory | Scripted BPSK/QPSK sweep through a step attenuator; plot BER against Eb/N0 alongside theory. *Check: a reproduced curve within the stated tolerance.* | Experimental bench | Research plan, experiment E1 |
| 12 | **Advanced lab II: automated experimentation and reproducibility** | How a closed-loop optimizer chooses experiments; baselines; reproducibility | Run the optimizer against the fixed-table baseline; on the optical or acoustic channel, let the motorized stage "rediscover" the inverse-square law; independently re-run a published dataset's protocol. *Check: results posted to the shared dataset with metadata.* | Experimental bench (×2) | Research plan, E2–E3 |

## Kit standard (per first-time builder)

LoRa microcontroller board with RNode-supported radio, 915 MHz antenna, USB cable, a 3D-printed enclosure made in-house, and optionally a battery. Exact board model to be selected from the RNode firmware's supported-hardware list at procurement time.

## Instructor notes and reuse

- Each module directory holds: `README.md` (outcomes, timing), `slides/`, `lab-sheet.md`, `instructor-notes.md` (setup, common faults, safety), a `bom.csv`, and a `checks.md` practical assessment.
- **Replication target.** At least one other makerspace (e.g., Freeside Technology Spaces or Decatur Makers, both 501(c)(3) organizations in metro Atlanta) runs at least one module from the published materials without Sandbox instructors present. This is measured as an external-reuse outcome.
- **44Net (core, from v1.0).** Session 5 covers amateur IP networking with ARDC's 44Net Connect. The Full scope adds a dedicated 44Net module that routes the station's experimental services over 44Net addresses.

## License cohorts (from v1.0)

Two Technician cohorts of about 12 people each, four 3-hour sessions per cohort, using the July 2026–June 2030 question pool, HamStudy practice exams and the lending library of manuals (ARRL request). Each cohort ends with an exam session hosted at the venue by an accredited VE team, to be confirmed (for example the Atlanta VE Team / Laurel VEC). The FCC $35 fee and any remote-exam fee are reimbursed after licensing. At least one cohort meets at the accessible venue.
