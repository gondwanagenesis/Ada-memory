# Regulatory Compliance Plan

**Basis:** 47 CFR Parts 2, 15 and 97 as published in the eCFR (issue dated 2026-12-17), plus the Reticulum manual (v1.6.2) and source code, checked 2026-12-20. Interpretations are labeled **[I]**. This is a program-planning document, not legal advice. Items marked **"seek opinion"** should go to the ARRL Regulatory Information Branch (free for ARRL members) or to counsel. ARDC allows legal-review costs if the result is published openly.

---

## 1. Encryption: separating Reticulum from amateur radio

### The rule

- **47 CFR 97.113(a)(4)** prohibits "messages encoded for the purpose of obscuring their meaning, except as otherwise provided herein."
- The exceptions are narrow and do not apply here: space telecommand (97.211(b)), telemetry (97.217), space telemetry (97.207(f)) and model-craft control (97.215(b)).
- 97.309(b) and 97.311(a) also bar using unspecified digital codes or spread spectrum to obscure meaning.
- The FCC declined to allow encryption in 2013 (DA 13-1918, dismissing RM-11699): "amateur stations must be capable of understanding the communications of other amateur stations."
- ARRL has advised, after discussions with FCC staff, that encoding **exclusively for authentication** does not violate 97.113(a)(4). There is no formal FCC ruling on digital signatures.

### What Reticulum does

| Reticulum feature | Encrypted or obscured? | Usable on amateur frequencies? |
|---|---|---|
| Links, SINGLE and GROUP destinations | Always encrypted | **No** |
| LXMF messaging (MeshChat, Sideband, NomadNet messages) | End-to-end encrypted by default | **No** |
| PLAIN destinations | Unencrypted, but **single-hop only** (the manual says multi-hop transport requires encryption) | **Yes, in principle**: single-hop broadcasts with identification |
| Announces | Readable and signed by the sender | **Yes, in principle** (signed, not obscured) |
| IFAC (Interface Access Codes) | **Obscures** header and payload: the code XOR-masks packets with a derived keystream | **No**, never on an amateur interface |

### Separation design (program policy)

**Tier A: unlicensed and wired. This is the default for all education.**
- Interfaces: 902–928 MHz LoRa within Part 15 limits (see §2), Wi-Fi, Ethernet, and IP/Internet. 44Net addresses may be used only within the 44Net acceptable-use policy, and the 44Net Connect tunnel is held by a licensed operator (it requires a verified call sign). Confirm the policy with ARDC.
- Everything is allowed here: LXMF, MeshChat, NomadNet, links, IFAC, multi-hop transport.

**Tier B: amateur frequencies. Licensed control operator required.**
1. Only PLAIN single-hop broadcasts (beacons, telemetry, public bulletins) and signed announces.
2. No IFAC, no links, no SINGLE or GROUP destinations, no LXMF.
3. Run a **separate Reticulum (rnsd) instance with no transport bridging** to any Tier A instance. Encrypted traffic arriving over IP or Part 15 must never be retransmitted on amateur frequencies.
4. Identification per 97.119(a), "at the end of each communication, and at least every 10 minutes." Reticulum's `id_callsign` with `id_interval` ≤ 600 seconds on RNode or KISS interfaces, or the AX.25 call sign and SSID, addresses the interval. **[I]** 97.119(b) lists CW, phone, RTTY/data "using a specified digital code" and image as ID methods, so whether a LoRa ID packet qualifies (especially if LoRa is spread spectrum) is unsettled. Until the opinion answers this, add a CW or phone ID.
5. Keep logs sufficient to reconstruct transmitted content (97.309(b)).
6. Every Tier B configuration needs written approval from the Station Trustee before first use.

**Practical consequence.** Tier B is a narrow demonstration. It is the subject of research Thread D, not an everyday tool. For licensed mesh and digital networking, the curriculum uses established amateur systems: APRS, AX.25 packet, and AREDN where feasible.

**Hardware labeling.** Every node is physically labeled "PART 15 – Tier A" or "AMATEUR – Tier B (licensed operator only)." Tier B configurations live in a separate, reviewed repository.

**Never assume 433 MHz is license-free.** In the US, 420–450 MHz is the 70 cm amateur band. The program uses 915 MHz-band hardware for Tier A.

## 2. Part 15: LoRa and RNode operation on 902–928 MHz

### The issue [I]

- **47 CFR 15.247** covers frequency-hopping and digitally modulated systems. For digital modulation it requires a **minimum 6 dB bandwidth of 500 kHz** (15.247(a)(2)). Compliant systems may use up to 1 W conducted, antennas up to 6 dBi (higher gain needs a power reduction), and a power spectral density of at most 8 dBm per 3 kHz.
- Single-channel LoRa at 125 or 250 kHz bandwidth is neither frequency-hopping nor ≥500 kHz digital modulation. It likely falls back to **15.249**: 50 mV/m at 3 m in 902–928 MHz, about −1.2 dBm EIRP.
- Common community defaults at 17–22 dBm with 125–250 kHz bandwidth are therefore very likely outside Part 15. This issue was raised publicly for MeshCore and Meshtastic in 2025–2026, and Meshtastic's alpha firmware has moved toward compliant defaults. The FCC has not commented publicly.

### Program policy

1. **Standard Tier A over-the-air configuration:** 500 kHz bandwidth, conducted power and antenna gain within 15.247 limits, power spectral density checked. Alternatively, power reduced to 15.249 levels for short-range classroom links.
2. **Part 15 configuration register:** frequency, bandwidth, spreading factor, power, antenna and the basis for compliance, for every over-the-air configuration. *Review all existing Sandbox nodes against it, including any already deployed.*
3. **Conducted bench first:** classroom firmware and parameter experiments run over coax into attenuators or dummy loads inside shielded enclosures, with leakage kept within 15.209.
4. **Licensed alternative:** 902–928 MHz is also the amateur 33 cm band (97.301). Licensed operators may run **unencrypted** PLAIN Reticulum there at higher power under Tier B rules. Amateurs are secondary on this band and must accept interference from government, location-monitoring and ISM users (97.303). If LoRa is treated as spread spectrum, power is capped at 10 W PEP (97.313(j)). Whether LoRa is "data" or "SS" for 97.221 automatic-control purposes is **unsettled. Seek opinion.**

### Equipment authorization and kits [I]

- An FCC grant covers the tested configuration. Firmware that operates outside it is not covered by the grantee's certification, and the operator becomes responsible for compliance.
- The home-built exemption (15.23) excludes kits and production over five units. Supplying assembled or pre-configured radio devices to participants risks being treated as marketing an unauthorized device (2.803).
- **Program approach:**
  - Prefer commercially available boards with FCC equipment authorization (check each FCC ID grant before purchase).
  - Participants flash and configure their own boards in class, with compliant defaults.
  - Shared workshop hardware remains Sandbox property, as loaners.
  - The program does **not** assemble or sell modified radio devices.
  - **Seek opinion** on the take-home kit model before W2.
- **Open item:** check whether 2026 FCC Covered List actions affect specific LoRa boards or modules before purchase.

## 3. Pecuniary interest, paid instructors and unlicensed participants

- **97.113(a)(2)–(3)** prohibit communications for hire or in which the control operator has a pecuniary interest. The exception at 97.113(a)(3)(iii) lets a control operator "accept compensation as an incident of a teaching position during periods of time when an amateur station is used by that teacher as a part of classroom instruction at an educational institution." "Educational institution" is undefined, and no interpretation covering a hackerspace was found.
- **Program policy:**
  - During on-air segments of paid workshops, **an unpaid volunteer licensee serves as control operator.** Alternatively, on-air time is excluded from instructor pay, documented in the instructor agreement.
  - The station is never used to promote fee-based services.
  - **Seek opinion** from the ARRL Regulatory Information Branch.
- **Unlicensed participants** may operate as third parties when "the control operator is present at the control point and is continuously monitoring and supervising" (97.115(b)). International contacts are limited to countries with third-party agreements (97.115(a)(2)). Unlicensed people can never be control operators.

## 4. Automation, remote control and the research laboratory

| Rule | Text or requirement |
|---|---|
| 97.7 | Every transmitting station needs a control operator, who must be a **person** listed in ULS. Software or AI cannot be a control operator. |
| 97.105(a) | The control operator "must ensure the immediate proper operation of the station, regardless of the type of control." |
| 97.109(b)–(c) | For local and remote control, "the control operator must be at the control point." |
| 97.109(d) | "Only stations specifically designated elsewhere in this part may be automatically controlled." |
| 97.221(b) | Automatically controlled digital stations (ACDS): RTTY or data on **6 m and shorter**, and on HF segments 3.585–3.600, 7.100–7.105, 10.140–10.150, 14.0950–14.0995, 14.1005–14.112, 18.105–18.110, 21.090–21.100, 24.925–24.930 and 28.120–28.189 MHz |
| 97.221(c) | Elsewhere, ACDS only when responding to interrogation by a station under local or remote control, with bandwidth ≤ 500 Hz |
| 97.203 | Beacons may be automatically controlled only on 28.20–28.30, 50.06–50.08, 144.275–144.300, 222.05–222.06, 432.300–432.400 MHz and on 33 cm and above; ≤ 100 W |
| 97.213 ("Telecommand of an amateur station") | Conditions for remote control: wireline or Internet control link (radio links require an auxiliary station); transmissions must stop within 3 minutes of control-link failure; protection against unauthorized transmissions; a photocopy of the station license and a label with the name, address and telephone number of the licensee and at least one designated control operator posted conspicuously at the station (97.213(d)) |

**Laboratory policy**

1. **Unattended operation is limited to:**
   - receive-only systems (no license needed);
   - Part 15 operation within the configuration register;
   - conducted bench testing;
   - amateur ACDS or beacon operation **only** in the segments above, unencrypted and identified, with Trustee approval.
2. **AI-assisted scheduling.** Software may *propose* experiment schedules. For any amateur transmission outside automatic-control segments, a licensed control operator reviews and arms the schedule and is present at the control point, locally or by compliant remote control.
3. **Hardware interlock and kill switch.** No software path to an amateur transmitter bypasses the human arming step. A hardware timeout drops transmission on control-link loss, within 3 minutes for remote control.
4. **Logs.** Every transmission is logged with time, frequency, mode, control operator and configuration.
5. **WSPR transmit** on HF is beacon-like. Beacons are excluded from ACDS (97.221(a)), so HF WSPR transmission outside 28.20–28.30 MHz requires a control operator. WSPR **reception** runs unattended.

## 5. Data emission rules relevant to experiments

- HF data: authorized bandwidth **2.8 kHz** (97.307(f)(3)). Symbol-rate limits were removed by FCC 23-93, effective January 8, 2024. The 2200 m and 630 m bands keep 300 baud.
- 6 m and 2 m: 19.6 kbaud and 20 kHz (97.307(f)(5)). 1.25 m and 70 cm: 56 kbaud and 100 kHz (97.307(f)(6)). 33 cm and above: no stated cap (97.307(f)(7)).
- Unspecified digital codes must be publicly documented (97.309(b)). Reticulum and RNode are openly documented.
- 60 m: a new 5.3515–5.3665 MHz segment, limited to 9.15 W ERP, has been in effect since February 13, 2026.

## 6. Licensing: individual and club

### Technical Director (individual license)

| Item | Status |
|---|---|
| Exam options | Remote sessions are listed daily January 2–12, 2027 on HamStudy (fees about $5–$15 depending on coordinator). The Atlanta VE Team (Laurel VEC) holds a **free** in-person session on **Sunday, January 10, 2027, 12:00 PM**, at DeKalb-Peachtree Airport (PDK), 2000 Airport Road, Room 227 (walk-ins until 12:30; bring photo ID and a pre-registered FRN). Further sessions February 14 and March 14, 2027. |
| Question pools | Technician 2026–2030 (since July 1, 2026); General 2023–2027 (current) |
| Same-day Technician + General | Permitted; one application at the highest class passed |
| FCC fee | **$35** today. Rising to **$45** under FCC 26-85 (released December 3, 2026), effective 30 days after Federal Register publication, so no earlier than about January 21, 2027. Pay via CORES within 10 days of the VEC filing. |
| Grant timing | Typically 1–3 business days after the fee is paid (secondary sources). No transmitting until the grant appears in ULS; new licensees get no interim privileges. |
| FCC operating status | Funded through March 19, 2027 under a continuing resolution (signed December 12, 2026) |
| **Recommendation** | Take a remote exam as early as possible (late December or January 2–4) for margin; keep PDK January 10 as the backup. **Do not make the application depend on the license.** Describe the license accurately as of submission. |

### Club station license (47 CFR 97.5(b)(2))

1. Requirements:
   - at least four members;
   - "a name, a document of organization, management, and a primary purpose devoted to amateur service activities";
   - a licensed trustee designated by a club officer.
2. Because Sandbox's primary purpose is broader, form a **Sandbox Amateur Radio Club** (working name) as a program of Technology Empowerment Lab, Inc., with its own short charter, officers and member list. It does not need to be separately incorporated.
3. Register a **club FRN** in CORES with the club's mailing address and an email address (97.23). Never use a personal FRN.
4. File FCC Form 605-C through a Club Station Call Sign Administrator. There are five: ARRL VEC, W4VEC, W5YI-VEC, Anchorage ARC VEC and Central Alabama VEC (FCC DA 25-766). ARRL charges no processing fee. Pay the FCC fee within 10 days.
5. 97.17(d): "Effective February 14, 2011, no club station license grants will be issued to a licensee who is shown as the license trustee on an existing club station license grant." **An experienced operator who is already trustee of another club cannot be the trustee for Sandbox's new club call sign.** They can still serve as adviser, while another licensed member serves as trustee.
6. Estimated one to three weeks end to end (unverified).
7. **Optional:** ARRL affiliation requires at least 51% of voting members to be ARRL members and at least 51% licensed, plus a constitution. Benefits include referrals and possible club insurance. This is a year-one decision, not a prerequisite.

## 7. Siting, RF safety and building

| Requirement | Action |
|---|---|
| RF exposure evaluation (97.13(c); OET Bulletin 65 Supplement B; exemptions in 1.1307(b)(3)) | Evaluate at **general-population** limits for all members, visitors, other tenants, roof access and the street. The "household" occupational option does not apply to a membership space. Document and keep on file before transmitting. |
| Lease | PRB-1 (97.15(b)) limits only state and local regulation, not leases, and the OTARD rule does not cover amateur antennas. **Written landlord approval is required** for any roof or exterior installation. Sandbox's own rules require landlord permission for exterior changes. |
| NEC Article 810 | Listed antenna discharge unit on each lead-in (810.20); bonding to the building's intersystem bonding termination or grounding electrode system with short, straight copper conductors (810.15, 810.21); transmitting-station grounding at ≥ 14 AWG copper. Use a licensed electrician. Confirm against the 2023 NEC text. |
| FAA (97.15(a), Part 17) | Run the FAA notice-criteria tool. It is unlikely to be triggered at third-floor plus mast height, but document the check. |
| Insurance | Confirm general liability covers antenna installations and off-site workshops. Provide additional-insured certificates if the landlord asks. |
| Interference | RFI response procedure; common-mode chokes; modest power; Trustee as point of contact for building complaints |
| Batteries and UPS | Store LiFePO4 batteries per fire code; use a charger with protection |

## 8. Compliance commitments for the ARDC application (summary language)

> "All encrypted Reticulum activity, including LXMF messaging, links and access-controlled interfaces, takes place on unlicensed Part 15 radio links within published power and bandwidth limits, or on wired and Internet links. Nothing is bridged from those networks onto amateur frequencies. Any Reticulum operation on amateur frequencies is limited to unencrypted, identified single-hop traffic under a licensed control operator and is approved by our Station Trustee. Our laboratory's automated systems are receive-only, conducted (cabled), Part 15, or limited to automatically controlled segments permitted by 47 CFR 97.221 and 97.203. Software proposes experiments, but a licensed control operator arms any other amateur transmission. We will document our Part 15 configurations, perform and publish an RF exposure evaluation, and obtain written landlord approval before installing any exterior antenna."

## 9. Upstream software license conditions (not FCC, but binding)

- **Reticulum (RNS), LXMF:** the Reticulum License is MIT-style with two added conditions. The software may not be used in systems that can purposefully harm people, and it may not be used "directly or indirectly, in the creation of an artificial intelligence, machine learning or language model training dataset." It is **not** an OSI-approved license.
  - **Program policy:** no ML training on data generated with Reticulum without the author's written confirmation. No submission of Reticulum source code to AI services that train on inputs. Datasets generated with Reticulum carry a license notice. Code that links Reticulum is MIT-licensed.
  - **Action:** write to the Reticulum author before the laboratory starts, describing the research and dataset plans and asking for guidance.
- **Reticulum MeshChat:** MIT (© Liam Cottle). Sandbox's build wrapper repository has no license file yet. Add one (MIT), and preserve upstream notices in distributed AppImages.
- **RNode firmware:** GPLv3 (checked 2026-12-20). If workshop materials redistribute firmware images, they must offer the corresponding source, for example by linking to the exact upstream release tag.
- **LXMF:** also under the Reticulum License (checked 2026-12-20).

## 10. Questions to put to the ARRL Regulatory Information Branch (or counsel)

1. Can a paid workshop instructor at a nonprofit hackerspace rely on 97.113(a)(3)(iii) ("educational institution") when the station is used for instruction?
2. Is LoRa chirp spread spectrum treated as "data" (97.3(c)(2)) or "spread spectrum" (97.3(c)(8)) for 97.221 automatic control and 97.311 purposes?
3. Is a take-home kit model compatible with 2.803 and 15.23, where participants flash open firmware in class onto commercial boards whose FCC authorization has been verified?
4. Are signed-but-readable Reticulum announces and PLAIN broadcasts acceptable under 97.113(a)(4), given ARRL's prior authentication guidance?
5. Does a LoRa or Reticulum identification packet (`id_callsign`) satisfy 97.119(b), or is a CW or phone ID required?
6. Does a monthly stipend paid to the club station trustee (for design review, safety evaluation and mentoring, not for operating) raise any 97.113(a)(2)–(3) issue?
