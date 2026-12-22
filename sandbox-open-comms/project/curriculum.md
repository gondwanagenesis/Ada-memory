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

## Session plan (v1.2, radio first; revised after the expert panel)

| # | Module | Month | Practical check | Kit / equipment |
|---|---|---|---|---|
| 1 | **What's in the air?** ADS-B, APRS, repeaters, FT8 on a receive-only SDR | M3; repeated at the accessible venue in M7 | Decode an APRS or FT8 signal | 6 RTL-SDR receive kits |
| 2 | **How information travels:** send a message by light, sound, magnetism and radio, and see why radio wins at distance | M3 | Group measures how its link weakens with distance; one-paragraph finding | Physical Channels Kit (demo nodes) plus 5 group kits |
| 3 | **Off-grid messaging:** build an RNode running Reticulum | M3–M4 | Two-node announce received | Lab LoRa kits; pre-imaged laptops; pre-flashed spare boards |
| 4 | **From mesh to ham:** Part 97, the license, the station (no encryption on ham bands; why) | M4, at the accessible venue | Learner books an exam date | Station tour |
| 5 | **Antennas you can measure:** 915 MHz antenna, NanoVNA, basic soldering | M4 | SWR plot plus a before/after link measurement | NanoVNAs (≥ 1 per 3 learners; ARRL kits if awarded), pre-cut parts |
| 6 | **Reticulum networks:** transport, paths, a planted fault | M5 | Fault found and fixed | Pi gateways, isolated LAN |
| 7 | **On the air (supervised):** FT8 / APRS / logging rotation, with an unpaid volunteer control operator | M5–M6 | Logged contact or APRS packet | Station; contacts pre-arranged with a radio club |
| 8 | **A community mesh, measured** | M6 | Group dataset plus a finding | Node kits |
| 9 | **Packet and APRS on a Pi** (Direwolf), plus an open-source fix | M7 | Merged pull request | Pi kits, station VHF |
| 10 | **Your first 44Net tunnel** (club 44Net Connect account; licensed learners pair with unlicensed) | M8 | Gateway reachable on 44Net | Pi kits |
| 11 | **Advanced lab I:** the radio bench (noise, errors, theory) | M9 | Reproduced curve within the stated tolerance | Radio bench |
| 12 | **Advanced lab II:** automated experiments; rediscover how a link weakens with distance | M10 | Results posted to the shared dataset | Physical Channels Kit plus the bench |
| — | **Monthly volunteer study hall** (license prep) | M3–M12 | Practice-exam score logged | HamStudy, lending manuals |

Licensing: two Technician cohorts (about 16 enrolled each, 4 sessions). Cohort 1 runs M4–M5 and cohort 2 at the accessible venue around M9. Each ends with an exam session held by an independent, unpaid VE team; the Atlanta VE Team at PDK is the fallback.

## Kit standard (per first-time builder)

LoRa microcontroller board with RNode-supported radio, 915 MHz antenna, USB cable, a 3D-printed enclosure made in-house, and optionally a battery. Exact board model to be selected from the RNode firmware's supported-hardware list at procurement time.

## Instructor notes and reuse

- Each module directory holds: `README.md` (outcomes, timing), `slides/`, `lab-sheet.md`, `instructor-notes.md` (setup, common faults, safety), a `bom.csv`, and a `checks.md` practical assessment.
- **Replication target.** At least one other makerspace (e.g., Freeside Technology Spaces or Decatur Makers, both 501(c)(3) organizations in metro Atlanta) runs at least one module from the published materials without Sandbox instructors present. This is measured as an external-reuse outcome.
- **44Net (core, from v1.0).** Session 5 covers amateur IP networking with ARDC's 44Net Connect. The Full scope adds a dedicated 44Net module that routes the station's experimental services over 44Net addresses.

## License cohorts (from v1.0)

Two Technician cohorts of about 12 people each, four 3-hour sessions per cohort, using the July 2026–June 2030 question pool, HamStudy practice exams and the lending library of manuals (ARRL request). Each cohort ends with an exam session hosted at the venue by an accredited VE team, to be confirmed (for example the Atlanta VE Team / Laurel VEC). The FCC $35 fee and any remote-exam fee are reimbursed after licensing. At least one cohort meets at the accessible venue.
