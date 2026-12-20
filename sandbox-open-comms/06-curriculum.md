# Component 2: Education Program and Learning Pathway

**Status:** Proposed design. It builds on Sandbox's published MeshChat tutorial (https://sandboxatl.org/blog/meshchat/), its automated MeshChat Linux builds, its live Reticulum nodes and its record of free technical workshops. *Past Reticulum classes are applicant-reported but not yet documented; see `01-evidence-register.md` §3.1. If they are documented, cite their materials and attendance here.*

---

## 1. Design principles

1. **One pathway, three components.** Every workshop leads somewhere: from networking to radio, from radio to licensing, from licensing to research, and from research to teaching.
2. **Build on what exists.** The first workshops expand Sandbox's published Reticulum/MeshChat tutorial and use its MeshChat Linux builds and public Reticulum nodes. Nothing is designed from scratch when a member-tested version already exists.
3. **Hands-on by default.** Each session ends with something that works: a node, an antenna, a contact, a measurement.
4. **Low cost to participants.** Grant-funded workshops are free or pay-what-you-can. Take-home kits are optional, at or below cost, and reduced-price places are reserved. This adapts the sliding-scale pricing Sandbox advertised for its PCB workshop.
5. **Accessible delivery.** Sandbox's facility is on the third floor, and its website states it is not wheelchair accessible. Every workshop must therefore have a **portable version** that can be delivered at an accessible partner venue, and at least three workshops a year are delivered there.
6. **Open materials.** All slides, handouts, lab guides and bills of materials are published under CC BY-SA 4.0 so other hackerspaces and clubs can reuse them.

## 2. The learning pathway

```
 EXPLORE ──► BUILD ──► LICENSE & OPERATE ──► RESEARCH ──► TEACH
 open house   nodes,    Technician/General     apprentice    paid instructor,
 intro class  antennas, exam session, station  in the lab:   mentor, station
              PCBs      operating sessions     field data,   operator
                                               lab notes
```

| Stage | Entry point | Exit indicator (what we count) |
|---|---|---|
| Explore | Open house; W1 | Attended a workshop and installed MeshChat or joined the Sandbox Reticulum network |
| Build | W2, W3, W5, W8 | Built or configured a working node, antenna or board |
| License and operate | W4, W6, W7; exam session | Passed an amateur radio exam; logged supervised contacts at the station |
| Research | W9 | Completed a field campaign or analysis following the lab protocol; wrote a lab note |
| Teach | W10; instructor shadowing | Co-taught or led a workshop; mentored newcomers |

## 3. Year-one workshop series (10 funded workshops)

Each workshop runs about 3 hours plus setup, for 8–15 participants, with two instructors. Instructor pay is $300 per instructor per workshop, covering preparation, teaching, setup and follow-up (a planning estimate; see `03-budget.md`). Prerequisites are listed so participants can enter at any point.

| # | Workshop | Level | Prerequisite | Participants leave with… | Hardware and materials |
|---|---|---|---|---|---|
| W1 | **Decentralized Networking and Reticulum: First Steps** | Beginner | None | MeshChat installed on their laptop (using Sandbox's Linux builds where relevant) and a first message over Sandbox's Reticulum network; a grasp of identities, destinations and encryption | Participants' own laptops plus a few donated loaner laptops (in-kind); demo RNodes; Sandbox MeshChat builds; existing tutorial |
| W2 | **Build a LoRa Node (RNode)** | Beginner | W1 or equivalent | An RNode they flashed and configured themselves, using Part 15-compliant settings (500 kHz bandwidth), in a 3D-printed enclosure. Loaner, or an FCC-authorized board at cost or free for reduced-price places (kit model subject to regulatory opinion). | Officially supported RNode boards, antennas, enclosures, cables; conducted bench for testing |
| W3 | **Designing Reticulum Networks (with 44Net)** | Intermediate | W1 | Hands-on configuration of a Raspberry Pi transport node (reusable bench kit) and an understanding of interfaces, transport and topology. A small multi-hop network built and stress-tested in class and connected to the Internet through ARDC's 44Net Connect, with the tunnel held by the club's licensed operator (44Net Connect requires a verified call sign; acceptable use to be confirmed with ARDC). An introduction to AMPRNet/44Net and to which traffic may and may not go over amateur radio. | Pi transport-node bench kits (reusable); conducted testbed demo; 44Net Connect tunnel |
| W4 | **Radio Fundamentals: Spectrum, Propagation and Link Budgets** | Beginner | None | Hands-on SDR reception; a link budget calculated for their own node; a bridge from Part 15 networking to amateur radio | SDR receivers (reusable); observatory dashboards |
| W5 | **Antennas You Can Build and Measure** | Beginner–Intermediate | W4 recommended | A home-built antenna (915 MHz or 2 m) measured on a vector network analyzer | NanoVNA/LiteVNA (reusable); coax, connectors, element stock |
| W6 | **Get Licensed: Technician Bootcamp + Exam Session** | Beginner | None | Exam preparation plus an on-site or partner-run exam session (in coordination with a local VE team); an FCC FRN registered | Study guides and manuals (ARRL Foundation request); VE coordination; FCC fee ($45) reimbursement for new licensees (upgrades have no FCC fee) |
| W7 | **On the Air: Station Operating and HF Digital Modes** | Beginner (licensed or supervised) | W6 or license; unlicensed participants operate as third parties under an unpaid volunteer control operator | First contacts (voice and FT8) at the Sandbox station or the portable station; logging; APRS/packet basics; operating practice, ethics, and why encryption is not allowed on amateur bands | Station equipment (Component 1); handhelds requested from the ARRL Foundation (otherwise APRS is demonstrated with the base station and a software TNC) |
| W8 | **From Schematic to Board: an RF Carrier PCB** | Intermediate | Basic electronics | A KiCad design for a simple RNode carrier or antenna-matching board; boards fabricated and assembled in a follow-up session | PCB fabrication run; soldering stations; components |
| W9 | **Measuring Networks: Reproducible Experimental Methods** | Intermediate | W2 or W3 | Training on the lab measurement protocol and a first contribution to a lab dataset; entry to the research apprenticeship | Field measurement kits; testbed; data tools |
| W10 | **Contributing to Open Source + Research Showcase** | All | Any | Documentation or code contributions; a showcase where apprentices present lab notes; recruitment of next-cycle instructors | Forgejo accounts; showcase logistics |

**Schedule logic.** W1–W3 come early (months 2–5) because they build directly on demonstrated activity. W4–W7 follow once the station is installed (months 4–8). W8–W10 come later in the year (months 8–12) and feed the research lab and next-cycle instructors.

**Repeat demand.** If W1 or W2 oversubscribe, repeat them before adding new topics. Repeat sessions run by trained member volunteers can be scheduled outside the funded ten.

## 4. Free recurring activities (volunteer-led, not grant-paid)

- **Monthly open radio and mesh night**, attached to the existing public open house (Fridays, 6 PM): station demos, help desk, node troubleshooting.
- **Weekly or biweekly net:** an on-air net on a local repeater or simplex, plus a parallel Reticulum/MeshChat "net" on Part 15 and Internet links.
- **Study group** for Technician and General candidates, using free resources such as HamStudy.
- **Exam sessions** run with a partner Volunteer Examiner team, targeting two or more per year at an accessible venue.

## 5. Accessibility and reach

- **Portable kits.** Every workshop's hardware fits in labeled transport cases so it can run at an accessible partner venue such as a library, university or community center. Budget includes transport cases and local travel.
- **Remote participation.** A web SDR and a Reticulum/MeshChat gateway let remote learners take part in W4, W7 and the research activities.
- **Cost.** Free or pay-what-you-can for all funded workshops. Hardware is loaned by default. If the regulatory opinion supports take-home kits, they are free for anyone who asks for a reduced-price place, with no means-testing paperwork, and otherwise at cost.
- **Audience outreach.** Promote through Atlanta's technology, maker and university communities (meetups, university clubs, software and security groups). The goal is to reach people who would not find a traditional radio club.
- **Inclusion.** Adopt and publish a code of conduct for all program activities, consistent with Sandbox's existing policies *(confirm Sandbox's code of conduct)*.

## 6. Instructor model

- Two instructors per workshop: a **lead** (subject expert) and a **co-instructor** (often a recent participant being developed as a future lead).
- Pay: $300 per instructor per workshop. This covers about 3 hours of preparation, 3–4 hours of delivery, 1–2 hours of setup and teardown, and 1–2 hours of follow-up and materials updates, roughly $25–33 per hour. *Confirm that this rate is acceptable to likely instructors and consistent with Sandbox policy on paying members.*
- Instructors agree to publish their materials under the program's open license.
- **During on-air segments, an unpaid volunteer licensee serves as control operator.** Whether a paid instructor at a hackerspace may rely on the 97.113(a)(3)(iii) teacher exception is unresolved, and the program will seek an opinion. See `08-regulatory-compliance.md` §3.
- Recruitment call: see `templates/instructor-recruitment-call.md`.

## 7. Evaluation

| Measure | Method | Year-one target (proposed) |
|---|---|---|
| Workshops delivered | Program records | 10 funded (+ volunteer repeats) |
| Unique participants in funded workshops | Registration (minimal data, consented) | 80–110 (ten workshops × 8–15 seats, with ≥30% repeat attendance). Volunteer-led sessions are counted separately. |
| Participants new to amateur radio | Registration question | ≥60% |
| Exam passers associated with the program | VE session results reported voluntarily | ≥15 new licenses or upgrades |
| Learning gain | Short pre/post self-assessment per workshop | Measurable gain on stated outcomes |
| Progression | Participants attending 2+ workshops | ≥30% |
| Research apprentices | Lab notes completed | ≥6 |
| New instructors | Participants who co-teach | ≥3 |
| Materials published | Workshop packs on Forgejo with license | 10 |
| Partner-venue sessions | Program records | ≥3 |

Targets are proposals. Reset them after Sandbox confirms attendance at past classes, because past demand is the best predictor.

## 8. Reusing existing Sandbox material

| Existing asset | How it is reused |
|---|---|
| MeshChat and Reticulum tutorial (blog) | Backbone of W1; expanded into a versioned workshop pack |
| Sandbox Linux builds of Reticulum MeshChat (Forgejo releases) | The install path for W1 participants on Linux; a teaching example of reproducible CI builds in W10 |
| Sandbox's public Reticulum nodes (NomadNet page, propagation node, LoRa node) | Live demonstration network for W1 and W3, once their configuration is confirmed against the Part 15 policy |
| Past Reticulum class materials *(only if documented)* | Adapted for W1–W3 |
| PCB workshop listing and pricing model (occurrence not yet documented) | Template for W8 and the sliding-scale pricing model |
| Free technical workshops already on Sandbox's calendar (security clinics, repair days, soldering, Linux) | Proven formats, promotion channels and volunteer base for the new series |
