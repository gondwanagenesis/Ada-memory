# Expert review 02: amateur radio station, licensing and Part 97 compliance

*Reviewer role: Amateur Extra, club trustee, VE, station installer. Rule text checked against eCFR on 2026-12-22 (marked [V]). Not legal advice.*

## 1. Verdict

The regulatory posture is better than most first-time applicants'. Reticulum stays off amateur bands, only open modes go on air, the club call goes through a CSCSA, and RF exposure and electrical work are signed off before the first transmission. The station list is economical and close to right-sized. But the on-air component rests on unnamed volunteers and an unknown roof. The remote-operation, RF-exposure, RFI and Part 15 LoRa details are thin enough that a technical reviewer will catch them. All of this is fixable: about $1,300 of hardware, a dozen corrected sentences, and one club letter naming licensed operators.

## 2. Top 5 strengths

1. The encryption reasoning is correct and rests on Reticulum's own manual.
2. The rule citations are accurate and current. I verified 97.113(a)(2)–(4) and (a)(3)(iii); 97.307(f)(3) (2.8 kHz); 97.17(b)(2) and (d); and the 1.1102 $35 fee [V].
3. The core station is sensible: IC-7300- and FTM-200-class rigs, a dummy load and meter, surge protection, and "no tower".
4. The bench's safety engineering is sound: ≥60 dB fixed attenuation, leakage checks, locked SDRs, and isolation from the station.
5. The licensing funnel is measurable and ULS-verified, with a free fallback: the Atlanta VE Team (Laurel VEC) tests at PDK on the second Sunday of each month, including 10 Jan 2027 [V, atlantave.team].

## 3. Top 8 problems (ranked)

1. **No named licensed operators (blocker).** The Station Manager, the adviser and every control operator are still [■]. The lead will be newly licensed with no operating experience. Every on-air target depends on these people.
2. **HF feasibility on a leased third floor (major).** Plan B leaves no HF antenna at Sandbox ("public web SDR"), so the station would be VHF-only. NEC 810 requires discharge units at the cable entry, bonded to the building's grounding electrode system or intersystem bonding termination, which is usually floors away. The $800 electrician line is unquoted and likely low. A window antenna is still "exterior" work under the lease.
3. **Separation of pay from station roles is incomplete (major).** 97.113(a)(3) also covers the *station licensee's* pecuniary interest, including communications "on behalf of an employer" [V]. The trustee is the club station's licensee, and both trustee candidates (Austin, and the adviser as backup) are paid. Session 8 also lists the paid adviser as a control operator. Part 97 bars compensated transmissions, not paid coordination. Austin may volunteer as control operator outside logged paid hours, but he should not be the trustee or the default operator.
4. **RF exposure and RFI (major).** Members, visitors and other tenants must be evaluated against general-population limits (97.13(c)(1)) [V]. The exemption table applies only beyond λ/2π, which is 6.8 m on 40 m [V, 1.1307(b)(3)(i)(C)]. Indoor or window HF antennas therefore need a near-field evaluation and lower power. Also missing: EFHW common-mode chokes, an RFI plan for neighbors, a noise survey (3D printers, CNC, servers), and transmit logging; 100 W in the same room will contaminate the Phase B artifact studies.
5. **Remote operation and security (major).** Beyond 97.109(c), 97.213 requires transmit shutdown within 3 minutes of control-link failure, protection against unauthorized transmissions, and a posted license and contact label [V]. "Disconnect feed lines… when the station is unattended" contradicts remote sessions, and nothing stops an unlicensed member from keying the radios on an open desk (97.5(a)).
6. **Curriculum: LoRa power and 44Net (major).** In 902–928 MHz, 15.247 requires frequency hopping or a 6 dB bandwidth of at least 500 kHz [V]. Fixed-channel 125 or 250 kHz RNode links therefore fall under 15.249: 50 mV/m at 3 m, about −1 dBm EIRP [V]. Typical settings exceed this, which undermines the claim that encryption "is permitted and taught on these links". Separately, 44Net Connect requires "a verified amateur radio callsign" [V, wiki.ampr.org], so unlicensed learners cannot do Session 5 as written. ARDC runs 44Net.
7. **Guest-operation details (minor).** Unlicensed guests may not pass third-party traffic to countries without a US agreement (97.115(a)(2)) [V], which covers most FT8 DX. Technician control operators can supervise HF data only on 10 m. "All bands, 100 W" breaks the 9.15 W ERP limit for 60 m FT8 (97.313(i)) [V]. A transmitting APRS gateway, or the FTM-200's automatic beacon left on, is automatic control. "Weekly" demonstrations need a control operator present.
8. **Licensing funnel and VE sessions (minor).** ≥22 attempts from about 24 enrollees assumes almost no attrition (25–40% non-attendance is common), and the ARRL draft's ≥15 attempts and ≥10 licenses do not match. A third-floor exam site conflicts with 97.509(k) accommodation [V]. To avoid questions under 97.509(e) and 97.527 [V], the paid instructor should not be a VE, and the grant should reimburse examinees, never VEs. There is no General-upgrade path for future HF supervisors.

## 4. Specific fixes

**Equipment (approximate costs, before tax):**

| Change | Cost |
|---|---:|
| 2 HF common-mode chokes (mix 31, 100 W continuous), at the EFHW and at entry | +$120 |
| Mix-31 clamp-on ferrite kit | +$60 |
| EFHW 49:1 transformer rated for 100 W digital duty | +$75 |
| Member-built window feedthrough panel | +$80 |
| Plan B dual-band window or mag-mount antenna | +$50 |
| LiFePO4 battery (30–50 Ah), charger and fiberglass mast | +$400 |
| Grounding coax switch or remote grounding relay | +$150 |
| FTM-200 data cable for the Digirig | +$25 |
| Keyed station power lockout | +$40 |
| Electrician, re-quoted after a site walk | +$700 |
| Roof mount and second 100 ft of LMR-400: buy only once the landlord agrees | −$445 under Plan B |

**Text corrections (existing → replacement):**

- App §3.3 "No grant-paid person acts as control operator during paid time." → "The trustee is the volunteer Station Manager. No grant-paid person is trustee or acts as control operator during paid time."
- Compliance §1.3 "Austin may serve once licensed… The Station Adviser is the backup." → "Trustee: volunteer Station Manager; backup: an unpaid licensed officer; neither already a club trustee (97.17(d))."
- Curriculum Session 8 "Requires the station adviser or a volunteer control operator" → "Requires an unpaid volunteer control operator."
- Compliance §1.4, remote-control row: add "Meets 97.213: VPN link, tested 3-minute TX shutdown, authenticated access, posted license and contacts."
- Compliance §1.4, control-operator row: add "Unlicensed guests contact only US or third-party-agreement countries; the control operator vets each FT8 reply."
- Compliance §1.4 "Not used in Year 1" → "Not used in Year 1: receive-only APRS gateway; beacons off unless a control operator is present."
- Compliance §5 "disconnect feed lines at the entry panel when the station is unattended" → "ground feed lines after each session and before storms; reconnect locally or by relay for remote sessions."
- Infrastructure §3.1 "HF (all bands, 100 W maximum" → "HF (100 W maximum; 9.15 W ERP in 5351.5–5366.5 kHz"
- Compliance §2 "Use stock firmware power settings within the board's certified or legal limits." → "Use 500 kHz LoRa bandwidth (15.247: ≤8 dBm/3 kHz, ≤1 W) or narrower bandwidth at 15.249 power (≈−1 dBm EIRP), verified by the instructor."
- App §3.2 "connect a Raspberry Pi gateway to ARDC's 44Net through 44Net Connect" → "…through the club's 44Net Connect account (verified call sign required)"
- App §3.2 "held at the venue by an accredited VE team" → "held at the accessible venue by an independent, unpaid VE team, with the PDK session as fallback"
- App §3.1 "≥ 22 exam attempts" → "≥ 20 distinct examinees; ≥ 3 General upgrades". Enroll 14 per cohort, and reconcile the ARRL figures.
- ARRL draft "Lending radios go only to licensed participants, or are used under a control operator's supervision." → "Radios leave Sandbox only with ULS-verified licensees (call sign on the loan form). Unlicensed use is on site only, with a control operator at the radio. Radios are programmed for amateur bands only."

## 5. Factual or regulatory errors

- **"Above 275 GHz … optical links".** 97.301(a) does list "Above 275 GHz" (Technician and above), and 97.303(f) protects radio astronomy up to 945 GHz [V]. But light (about 200–800 THz) lies above the ITU's 3,000 GHz definition of radio (RR 1.5, not verified here), and free-space optical links are unlicensed. Replacement: "Amateurs have a long optical-experiment tradition; our optical channel is unlicensed and governed by laser safety."
- **2200 m and 630 m notification.** The claim is correct, but the rule text says "Utilities Telecom Council", not "Utilities Technology Council". The rule also requires fixed stations at least 1 km from power-line-carrier lines and a 30-day wait (97.303(g)), caps power at 1 W and 5 W EIRP (97.313(k)–(l)), and is limited to General class or higher [V].
- **"Unspecified digital codes under §97.309(b) must not obscure meaning".** This is incomplete. HF permits only specified codes (97.307(f)(3)) [V], so any optimizer-generated waveform must be publicly documented before it is used on HF. "Winlink's compression is publicly documented" is true of B2F but not of the closed VARA modem; specify Direwolf or ARDOP.
- **Research plan §7.4: "the supervisor acts as a volunteer control operator".** This contradicts paid "research on the cabled bench" (compliance §1.1) and bars unattended runs. Reframe the bench as a shielded, non-radiating fixture with leakage below 15.209: at 432 MHz that is 200 µV/m at 3 m, about −49 dBm EIRP [V]. Keep amateur-band frequencies and the interlock as precautions only. Shield the transmitting Pluto itself, and keep the 15.205 restricted bands out of Phase B's whitelist [V].
- **Verified correct:** 97.5(b)(2), 97.115(b)(1), 97.119(a); CSCSAs are unpaid, so the only fee is the FCC's $35 [V].

## 6. Questions an expert ARDC reviewer would ask

1. Who are the licensed volunteers, and which club commits in writing?
2. Do you have roof or exterior permission? If not, what HF antenna, at what power, and what exposure for neighboring tenants?
3. Who is the trustee, and are they grant-paid?
4. What stops the station within 3 minutes of a link failure, or an unlicensed member keying it? Where does the NEC 810 bonding conductor land?
5. Which RNode bandwidth and power settings are Part 15-compliant, and how do unlicensed learners use 44Net Connect?
6. Which VE team has agreed to test, and is the venue accessible?
7. Why claim amateur status for a non-radiating bench, and are station transmit times logged in the bench data?
