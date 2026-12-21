# Compliance, Financial Controls and Safeguarding

*Not legal advice. Items marked ⚖ should be confirmed by qualified counsel or an experienced amateur-radio regulatory adviser before the station goes on the air. Rule text was checked against eCFR (current as of 2026-12-17) and the Federal Register; see `research/literature_and_tooling_review.md` §6.*

## 1. FCC Part 97 (amateur radio)

### 1.1 Compensation and pecuniary interest: 47 CFR 97.113(a)(2)–(3)

The rules prohibit:

- "Communications for hire or for material compensation, direct or indirect, paid or promised" (§97.113(a)(2));
- communications in which the licensee or control operator "has a pecuniary interest, including communications on behalf of an employer" (§97.113(a)(3)).

The teacher exception is §97.113(a)(3)(iii). It allows compensation "as an incident of a teaching position during periods of time when an amateur station is used by that teacher as a part of classroom instruction at an educational institution". ⚖ It is unclear whether a hackerspace workshop counts as an "educational institution".

**Program rule (adopted conservatively):**

1. **No grant-paid person acts as control operator** of any on-air transmission during paid time. Paid hours (the coordinator, instructors, the adviser's stipend) cover preparation, off-air teaching, documentation, research on the cabled bench, administration and evaluation.
2. **Public operating sessions are run by volunteer control operators**, and their names are logged.
3. Workshop 8 ("Digital modes on the air") pairs a paid instructor for the off-air teaching with a volunteer control operator for the transmissions. The paid instructor does not transmit during paid time.
4. The station is never used to advertise Sandbox events for fundraising, sell items (beyond the narrow §97.113(a)(3)(ii) swap exception), or carry business communications.
5. Timesheets record which hours are station-related, and confirm that they were non-transmitting.

### 1.2 Encryption and obscured meaning: §97.113(a)(4) and §97.309

- §97.113(a)(4) prohibits "messages encoded for the purpose of obscuring their meaning".
- §97.309(a)(4) permits techniques "documented publicly". Unspecified digital codes under §97.309(b) must not obscure meaning, and the station must keep a record convertible to the original information if asked.

**Program rule:**

- **Reticulum and MeshChat traffic is encrypted by design.** The Reticulum manual says routing breaks without encryption, and plain packets are "for local broadcast purposes only". It therefore runs only on wired, Wi-Fi and Part 15 LoRa (902–928 MHz) links, **never on amateur frequencies**.
- Amateur digital activity uses open, documented modes only: FT8/FT4, APRS, AX.25 packet, Winlink, and voice. Winlink's compression is publicly documented and not used to obscure meaning.
- The research bench is cabled and does not radiate (§3). Any future over-the-air experiment must use publicly documented waveforms with decodable logs.

### 1.3 Station licence and trustee: §97.5(b)(2), §97.17

- A **club station licence** requires a club of at least **four persons** with a name, a document of organization, management, and "a primary purpose devoted to amateur service activities". The trustee must hold an operator licence and is designated by a club officer. ⚖ Sandbox as a whole has a broader purpose. **Recommendation:** form a distinct **"Sandbox Open Communications Lab Amateur Radio Club"** with its own one-page charter, at least four licensed or unlicensed members, officers, and the stated amateur-service purpose. It operates as a Sandbox initiative.
- **Process.** New club call signs are filed through a **Club Station Call Sign Administrator** (for example ARRL VEC or W5YI-VEC), not directly with the FCC:
  1. register a club FRN in CORES (separate from personal FRNs);
  2. file Form 605-C signed by the trustee and another officer;
  3. pay the $35 FCC fee. A trustee may hold only one club station.
- **Trustee.** Austin may serve once licensed, if designated by a club officer. The Station Adviser is the backup.
- **Until the club call sign is issued,** operate under a volunteer control operator's own call sign.

### 1.4 Operation

| Topic | Rule |
|---|---|
| Station identification | At the end of each communication and at least every 10 minutes (§97.119) |
| Control operator | Present for every guest or unlicensed operator. Unlicensed participants may speak or type only under the direct supervision of a licensed control operator, within that operator's privileges; third-party rules apply to international contacts (§97.115) |
| Remote control | Remote control from an accessible venue is allowed under §97.109(c) with a control operator at the control point. The adviser documents the control link and its fail-safe |
| Automatic control | Not used in Year 1 |
| Symbol rate and bandwidth (§97.307) | HF data: 2.8 kHz bandwidth limit (FCC 23-93, effective 2024-01-08). 6 m and 2 m: 19.6 kbaud / 20 kHz. 70 cm: 56 kbaud / 100 kHz. No symbol-rate cap at 33 cm and above |
| RF exposure | Routine evaluation for each antenna, power and frequency combination before operation (47 CFR 1.1307(b)), filed in the station manual |
| Logs | Station log (date, time, frequency, mode, control operator, guests) kept for the grant's evaluation as well as good practice |

## 2. Part 15 (LoRa networking workshops)

- RNode and LoRa boards in workshops operate in 902–928 MHz under Part 15. Use stock firmware power settings within the board's certified or legal limits. Home-built devices (§15.23) must follow good engineering practice and must not cause interference.
- No external amplifiers. Antenna gain stays within the device's authorization.
- Encryption is permitted and taught on these links.

## 3. Research bench boundaries

See `research/research_plan.md` §7. In summary:

- conducted only, with ≥ 60 dB of fixed attenuation permanently fitted;
- radiated leakage verified before every campaign;
- a licensed supervisor operates a physical transmit-enable switch;
- no antennas at the bench, and SDRs stored in a locked cabinet;
- the bench host is isolated from station control;
- the configuration space is whitelisted;
- no interception, jamming, evasion or encryption studies.

⚖ Whether a fully conducted bench needs any licence is unresolved. Operating on amateur frequencies with a licensed supervisor present is the conservative position.

## 4. Financial controls (restricted grant funds)

| Control | Procedure |
|---|---|
| Restricted fund | Dedicated Open Collective project ("Open Communications Lab – ARDC") or a bank sub-account. All ARDC receipts and expenses are tagged; no commingling with general funds |
| Separate funder accounting | The ARRL award gets its own project or tag. Each purchase is coded to exactly one funder; no item is funded twice |
| Approvals | Purchases under $500: program coordinator plus treasurer. $500–2,500: plus one board member. Over $2,500, or any personnel commitment: board vote. No one approves a payment to themselves |
| Procurement | Three price checks (saved carts or quotes) for items over $250; receipts uploaded to the ledger; preference for vendors that provide itemized invoices |
| Equipment inventory | Asset tag, serial number, funder, cost, location and custodian recorded at receipt; physical audit at M6 and M12; equipment remains communal property of TEL |
| Payroll | Payroll provider for W-2 wages, withholding, GA filings and W-2s. Contractors get written agreements, W-9s and 1099-NEC forms |
| Time tracking | Coordinator logs hours weekly by work package; treasurer approves monthly; board reviews quarterly |
| Budget versus actual | Monthly report to the board; ARDC notified in advance of changes over $5,000 or 5% |
| Conflicts of interest | Written policy; annual disclosures; the interested person is recused from compensation and vendor decisions, with recusal minuted |
| Public-support test | CPA review of the impact of a large private-foundation grant on 501(c)(3) public-support status (ARDC recommends this) |
| Records retention | At least 7 years for grant records |

## 5. Facility and electrical safety

- Written landlord permission before any roof, exterior or structural work. Board rules require it under the lease.
- A licensed electrician verifies antenna-system bonding to the building grounding electrode system (NEC Article 810) and the station outlet circuit.
- Lightning protocol: disconnect feed lines at the entry panel when the station is unattended or storms are forecast.
- Soldering only with fume extraction; lithium-battery charging only in fire-resistant containers; extinguisher by the station and benches; exits never obstructed (a lease requirement).

## 6. Accessibility

Sandbox's third-floor space is **not wheelchair accessible**. The program commits to:

- at least 3 of 12 workshops (sessions 1, 7 and 10) held at an accessible venue (target: Fulton County Library meeting room or a partner space), using the mobile kit cart;
- a remote station position: a licensed control operator at the venue supervises participants operating the station over the remote link;
- all curriculum available online, with captioned recorded demos where feasible;
- the participant form asks about access needs, and accommodations are arranged before each session.

## 7. Participant privacy

- Collect the minimum: name or pseudonym, optional email, and optional call sign. Store them in a private, access-controlled spreadsheet. Analysis uses pseudonymous IDs only.
- Demographic questions are voluntary, reported only in aggregate, with no cells under 5.
- Photographs require consent. Under-18s require ARDC's Photo Release Form signed by a guardian.
- No participant data in public repositories. Secrets and credentials never go in git (the Forgejo repositories get secret scanning or pre-commit checks).
- Retention: participant records are deleted 24 months after the grant closes, apart from aggregate statistics.

## 8. Safeguarding (if minors participate)

- Default: participants are 18+. Ages 14–17 may attend with written guardian consent and an emergency contact.
- **Two-adult rule:** no adult is alone with a minor; sessions with minors have at least two vetted adults present.
- Instructors and control operators supervising minors complete a short safeguarding briefing. A background check is recommended for anyone in a regular supervisory role (cost absorbed in indirect if required).
- No private messaging between adults and minors; communication goes through the guardian or a group channel.
- A named safeguarding contact (a board member) receives and documents concerns; there is a clear reporting route.
- Confirm that the liability policy covers activities with minors (RFI B12).

## 9. Organizational authorization checklist

- [ ] Board resolution: approve the applications, signatory, initiative creation, restricted fund, compensation (interested person recused), and conflict-of-interest policy.
- [ ] Membership rough consensus: initiative charter and permanent space designation (Sandbox Structure policy).
- [ ] Landlord letter (antennas, cabling, roof access).
- [ ] Insurance confirmation.
- [ ] Fiscal-sponsor agreement, if the 501(c)(3) letter is unavailable.
