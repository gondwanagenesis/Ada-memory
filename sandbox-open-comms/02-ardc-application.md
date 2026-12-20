# ARDC Grant Application: Sandbox Open Communications Lab

> **DRAFT v0.1 (2026-12-20). Not submitted.**
>
> Text in **[[double brackets]]** must be filled in or verified before submission, using `01-evidence-register.md`. Do not submit any sentence whose evidence status is not "V".
>
> Section headings follow the questions in ARDC's published example proposals. The live form at grants.ardc.net is behind a login: **check the current questions and word limits** and paste each section into the matching field.
>
> ARDC asks that AI-assisted text be edited for "clarity, brevity, and accuracy." A Sandbox member should edit this draft in their own voice before submission.

---

## Cover information

| Field | Entry |
|---|---|
| Project title | Sandbox Open Communications Lab: a community amateur radio station, decentralized-networking curriculum and open measurement lab in Atlanta |
| Applicant (legal name) | [[Technology Empowerment Lab, Inc. (confirm exact legal name)]], operating **Sandbox**, a community hackerspace |
| Tax status | [[501(c)(3) public charity: attach IRS determination letter. If pending or absent, see the strategy memo §5; do not submit as exempt.]] |
| EIN | [[EIN]] |
| Address | 483 Moreland Ave NE, 3rd floor, Atlanta, GA 30307 |
| Website | https://sandboxatl.org/ · finances: https://opencollective.com/sandbox-atl · code: https://git.sandboxatl.org/sbx |
| Amount requested | **$49,488** |
| Project period | 12 months from award [[anticipated June 2027 – May 2028]] |
| Project lead | [[NAME]], Program Director / Technical Director, [[call sign and license class as shown in FCC ULS on the submission date, or "Technician/General examinations taken [DATE], license pending"]] |
| Authorized signatory | [[NAME, TITLE]] |
| Other funding requested | ARRL Foundation general grant, $2,109 ([[pending / planned Feb 2027]]). No item is requested from both funders. |

## Project summary (≈150 words)

Sandbox is a member-run hackerspace in Atlanta's Little Five Points. Since opening in December 2024, it has grown to 47 monthly supporters and hosts dozens of free public technical events, from digital-security clinics to repair days. Its members already run self-hosted infrastructure, publish a Reticulum mesh-networking tutorial with a public Reticulum page, and maintain an automated pipeline that builds Linux releases of Reticulum MeshChat.

What Sandbox lacks is the radio layer. This project adds three things:

- **a shared amateur radio station** that newcomers can use under supervision;
- **a ten-workshop open curriculum** that leads learners from decentralized networking (Reticulum, LoRa, 44Net) to an amateur license, digital modes and station operation;
- **an open measurement lab**: a receive-only observatory with a public web SDR, plus a cabled testbed. Together they publish reproducible data on urban radio noise and LoRa/Reticulum performance.

All materials, code and data will be openly licensed so other makerspaces can reuse them.

---

## 1. Who is your organization and what is its mission?

Sandbox is a community hackerspace on the third floor of the Hartz Building at 483 Moreland Avenue in Little Five Points, Atlanta. In its own words, "Sandbox is a hackerspace for anyone and everyone. We welcome you to create, research, teach, learn, collaborate."

**Legal and governance**

- Sandbox opened to the public in December 2024 and is a program of [[Technology Empowerment Lab, Inc., a Georgia nonprofit corporation (confirm wording and status)]].
- Members run day-to-day activity through member-led "initiatives." The board of Technology Empowerment Lab sets core rules, manages funds and contracts, and is responsible for rent.

**Access and membership**

- Members have 24/7 keycard access.
- The space is open to the public every Friday at 6 PM.
- Dues are $80 a month, with a $40 low-income rate.

**Track record**

- **Growing community.** Forty-seven people now support Sandbox through monthly contributions totalling $3,090 a month, up from 27 a year ago and 12 at opening. Ninety-four people have contributed online since December 2024.
- **Free public technical education.** Sandbox's public calendar lists dozens of free events since 2025:
  - recurring Digital Security Clinics and Repair Days;
  - a biweekly sysadmin meetup;
  - CTF and OWASP Atlanta sessions and ATL2600 meetups;
  - workshops on Linux, 3D printing, soldering and live coding.

  In April 2025 Sandbox hosted CounterSpy, a free two-day public security conference.
- **Self-hosted infrastructure.** Members administer their own services: a Forgejo code forge (git.sandboxatl.org) with its own CI runners and container registry, a wiki, and a Nextcloud file-sharing and calendar service. They also maintain a donated server rack at the space.
- **Reticulum and decentralized networking.**
  - Sandbox published a tutorial, *Using Reticulum with MeshChat* (CC BY 4.0), and runs a public NomadNet page on the Reticulum network.
  - [[CONFIRM OPERATOR, then include: "Sandbox also operates a Reticulum propagation node and a LoRa node at its site."]]
  - Since June 2026, Sandbox's automated build pipeline has published 13 Linux releases of Reticulum MeshChat that track the latest Reticulum libraries. They had been downloaded about 300 times by December 2026 [[update count on submission day]].
  - [[INCLUDE ONLY IF DOCUMENTED: "Members have taught [N] Reticulum classes to [N] participants since [DATE]."]]
- **Fabrication.** The member-funded Fabrication initiative maintains working 3D printers (Ender 3 V2, TAZ 5) plus embroidery and sticker-cutting equipment. The program will use the printers for node enclosures and test fixtures.

**Finances** [[treasurer to approve wording]]. Sandbox publishes its finances openly on Open Collective. According to that public, unaudited ledger, in 2026 (through December 19) Sandbox recorded about $48,500 in income and about $68,400 in expenses.

- Income was mostly member dues and donations, plus office-space rental.
- Expenses were principally rent, utilities and internet for the facility.

## 2. Why do you want to do this project?

**The problem.** Atlanta has a large community of software engineers, security researchers, system administrators, students and makers. Many of them are already experimenting with off-grid and decentralized communications: Reticulum, LoRa mesh networks, software-defined radio. Yet few of them ever encounter amateur radio. Sandbox sees this gap first-hand. Its members build networks, self-host services and maintain builds of Reticulum tools. But Sandbox has **no amateur station, no club, and no path into the hobby**, and [[confirm: few or none]] of its members hold amateur licenses.

The gap matters beyond Sandbox in three ways.

1. **Recruitment.** Amateur radio needs exactly the people that hackerspaces attract. ARDC itself names makerspaces as a way to reach new audiences.
2. **Regulatory literacy.** The decentralized-networking community often does not know the rules that govern radio.
   - Reticulum encrypts by default, which is lawful on unlicensed bands but prohibited on amateur frequencies (47 CFR 97.113(a)(4)).
   - In 2025–26, community investigation found that common LoRa mesh defaults may exceed Part 15 limits (*Hackaday*, "FCC ISM Rules May Shatter LoRa Mesh Communities," September 17, 2026).

   Newcomers need a place to learn where Part 15 ends, where Part 97 begins, and what a license makes possible.
3. **Evidence.** Reticulum has excellent protocol documentation but very little open, reproducible performance data from real urban deployments. Community advice about link distances and radio settings is mostly anecdotal.

**Why funding is needed.** Sandbox's member dues and office-space rental income go to the facility itself (rent, utilities and internet). They cannot also buy an amateur station, protection and test equipment, pay instructors, or build a measurement lab. Without dedicated funding these activities would stay scattered and volunteer-limited. With it, Sandbox can run them as a structured, documented, permanent program.

**Who benefits.**

- Atlanta-area technologists, students and makers who would not find a traditional radio club. We project 80–110 unique participants in the funded workshops in year one. Others reached through volunteer-led open nights, study groups and exam sessions are counted separately.
- New licensees and their mentors.
- Other hackerspaces and clubs that reuse the open curriculum.
- The Reticulum and amateur communities, through open datasets, a public web SDR, and improved MeshChat builds.

## 3. What is your project plan?

The project has three connected components on one learning pathway:

**Explore → Build → License and Operate → Research → Teach**

A participant can enter through an introductory networking workshop, build a node, earn a license, operate the station, contribute to the measurement lab, and eventually co-teach.

### Component 1: Community amateur radio station

- **Equipment.**
  - An Icom IC-7300MK2 HF/6 m station with built-in tuner and USB digital-mode interface.
  - A battery-powered Icom IC-705 portable station.
  - A dual-band VHF/UHF base station.
  - Antennas designed for a building without rooftop access: an end-fed half-wave for window or balcony deployment, and a portable vertical with tripod mast.
  - Surge protection and NEC Article 810 bonding installed by a licensed electrician.
  - Test equipment (antenna analyzers, SWR meter, dummy load) and two operating positions.
- **Club and license.** Sandbox will form a **Sandbox Amateur Radio Club** with its own charter and FRN and apply for a club call sign through a Club Station Call Sign Administrator. [[NAME, CALL]], an experienced licensee, will serve as **Station Trustee and adviser** [[confirm]].
- **Safety and permissions before the first transmission.**
  - A documented RF-exposure evaluation at general-population limits (97.13(c)).
  - Grounding and bonding inspection.
  - Written landlord approval for anything mounted outside the suite.

  A rooftop antenna is **not** part of this request. If the landlord approves one, it becomes a later phase.
- **Operating schedule.** Supervised operating sessions, a weekly on-air net, and get-on-the-air sessions in which unlicensed participants operate as third parties under a licensed control operator (97.115).

### Component 2: Open decentralized-networking and radio curriculum

Ten funded workshops (about 3 hours each, 8–15 participants, two paid instructors), free or pay-what-you-can. Hardware is provided as loaners. Take-home kits (free for reduced-price places) are offered only if the regulatory opinion described below supports that model.

| # | Workshop | Leaves participants with… |
|---|---|---|
| W1 | Decentralized networking and Reticulum: first steps | MeshChat installed; a first message on Sandbox's Reticulum network |
| W2 | Build a LoRa node (RNode) | A node they flashed and configured themselves, with Part 15-compliant settings |
| W3 | Designing Reticulum networks, with 44Net | Hands-on configuration of a Raspberry Pi transport node (reusable bench kit); a multi-hop network connected to the Internet through ARDC's 44Net Connect, with the tunnel held by the club's licensed operator |
| W4 | Radio fundamentals: spectrum, propagation and link budgets | Hands-on SDR reception; a link budget for their own node |
| W5 | Antennas you can build and measure | A home-built antenna measured on a vector network analyzer |
| W6 | Get licensed: Technician bootcamp and exam session | Exam preparation and a partner VE session; FCC fee reimbursed for new licensees |
| W7 | On the air: station operating and HF digital modes | First contacts on voice and FT8; APRS and packet basics (handhelds requested from the ARRL Foundation; otherwise demonstrated with the base station and a software TNC) |
| W8 | From schematic to board: an RF carrier PCB | A KiCad design, fabricated and assembled |
| W9 | Measuring networks: reproducible experimental methods | Training on the lab protocol; a first data contribution |
| W10 | Contributing to open source, plus a research showcase | Upstream contributions; apprentices present lab notes |

Alongside the funded series, volunteers run:

- a monthly radio-and-mesh night at the Friday open house;
- a study group;
- at least two VE exam sessions with a partner team [[name partner if confirmed]].

**Accessibility.** Sandbox's third-floor space is not wheelchair accessible. We say so plainly and design around it:

- every workshop has a portable kit;
- at least three sessions are held at accessible partner venues [[name venue if confirmed]];
- the portable IC-705 station travels with them;
- a public web SDR and an Internet-reachable Reticulum node let remote learners take part.

### Component 3: Open measurement lab

The lab turns hands-on activity into public, reproducible data. It is scoped to three core deliverables, with clearly marked stretch goals that depend on volunteer capacity.

1. **Receive-only observatory.** A KiwiSDR public web SDR plus a wideband SDR running continuous WSPR/FT8 reception (reporting to WSPRnet and PSKReporter) and calibrated HF noise-floor measurement at an urban site. Receiving needs no license, so it runs unattended around the clock.
2. **Conducted testbed.** Up to eight RNodes are cabled together through fixed and programmable attenuators inside shielded enclosures. This gives repeatable, adjustable path loss without radiating. An open-source orchestrator, released under the MIT license, runs parameter sweeps (spreading factor, bandwidth, coding rate, power, topology). It records full provenance (software, firmware, configuration) and measures:
   - packet delivery;
   - latency;
   - Reticulum path-establishment time;
   - energy per message.
3. **Measurement protocol and field campaigns.** A published protocol lets trained participants collect comparable field data with GPS-equipped kits across Little Five Points and nearby neighborhoods.

**Automation and AI, with guardrails.**

- **Machine learning** is a year-one stretch goal, used only on observatory data to flag unusual signals and interference for human review.
- **Testbed sweeps** use classical sequential design of experiments. Reticulum's license restricts using the software to create machine-learning training datasets, and we will consult its author before applying ML to data generated with Reticulum.
- **No lab software keys an amateur transmitter** unless a licensed control operator has armed it, or under a Trustee-approved automatic-control configuration permitted by 47 CFR 97.221 or 97.203. Unattended operation is otherwise limited to receive-only systems, the cabled testbed and documented Part 15 configurations.

**Stretch goals.** Machine-learning flagging of observatory data, a second field campaign, and a public technical note on what a regulation-compliant use of Reticulum on amateur frequencies could look like:

- unencrypted, single-hop PLAIN traffic;
- signed announces;
- no access codes;
- station identification.

It will be reviewed by our adviser and shared with the Reticulum developers.

### Regulatory separation (summary)

- All encrypted Reticulum traffic (messaging, links, access-controlled interfaces) stays on unlicensed Part 15 links and on wired or Internet links. Use of 44Net addresses follows the 44Net acceptable-use policy, which we will confirm with ARDC.
- Nothing is bridged from those networks onto amateur frequencies.
- Any Reticulum use on amateur frequencies is unencrypted, identified, single-hop, under a licensed control operator, and approved by the Station Trustee.
- Over-the-air LoRa follows a documented Part 15 configuration register (500 kHz bandwidth with power and antenna limits per 15.247, or 15.249 power levels).
- We will obtain, and **publish**, a short regulatory opinion on three points:
  - our take-home kit model;
  - whether paid instructors may act as control operators at a hackerspace;
  - how LoRa is classified under Part 97.

### Timeline

| Months | Station | Education | Lab |
|---|---|---|---|
| 1–2 | Final design; landlord decision; club formed; procurement | Instructor agreements; venue partners; W1 | Protocol drafted; testbed procurement |
| 3–4 | Indoor/portable station installed; RF-exposure evaluation; club call sign | W2, W3 | Protocol v1.0; testbed online (≥6 nodes); observatory online |
| 5–6 | Weekly net; operating sessions | W4, W5; exam session 1 | First parameter sweeps; field campaign 1 |
| 7–8 | Digital modes; public operating events | W6 (exam), W7 | Orchestrator alpha; first dataset published with DOI |
| 9–10 | Station handbook | W8, W9; exam session 2 | Field campaign 2; orchestrator v1.0 |
| 11–12 | Annual inventory | W10 showcase; curriculum v1.0 published | Annual technical report; datasets; stretch goals if capacity allows |

### How we will know we succeeded (year-one targets)

| Measure | Target |
|---|---|
| Funded workshops delivered (with published materials) | 10 |
| Unique participants in funded workshops | 80–110 |
| Participants new to amateur radio | ≥ 60% |
| New licenses or upgrades associated with the program | ≥ 15 |
| Participants attending two or more workshops | ≥ 30% |
| Workshops at accessible partner venues | ≥ 3 |
| VE exam sessions co-hosted | ≥ 2 |
| Club station licensed and station operational | By month 4 |
| Research apprentices completing a lab note | ≥ 6 |
| Participants who go on to co-teach | ≥ 3 |
| Open datasets published with DOIs | ≥ 2 |
| Orchestrator and curriculum released under open licenses | Both, by month 12 |

We will report these figures, with participant numbers collected through a minimal, consent-based registration form, in our 12-month report.

## 4. Describe your outreach plan

**Recruiting participants.**

- **Existing channels:** Sandbox's weekly open house, its public calendar, Mastodon and Meetup pages, and its member base.
- **Partner communities:** Atlanta's security, software and university groups, several of which already meet at Sandbox (OWASP Atlanta, ATL2600 and others).
- **Accessible venues:** at least three sessions at accessible partner venues reach people who cannot climb to the third floor.
- **Radio clubs and VE teams:** cross-promotion with local radio clubs and VE teams [[name confirmed partners]], who also provide mentors and exam sessions.

**Sharing results.**

- Every workshop pack, dataset and line of code is published on Sandbox's Forgejo instance and mirrored publicly. Datasets are deposited with DOIs.
- We will publish quarterly lab notes, an annual technical report and the regulatory opinion.
- Live data is public through the web SDR and an observatory dashboard.
- We will present results at a regional hamfest or workshop.
- We will offer the curriculum directly to other hackerspaces and clubs in the Southeast.
- All materials carry the credit line "Supported by a grant from Amateur Radio Digital Communications."

## 5. How does the project align with ARDC's mission and goals?

| ARDC priority or criterion | How this project responds |
|---|---|
| **Open-source curriculum:** "incorporating amateur radio into computer networking and computer programming, ideally integrating the utilization of 44Net address space" | The curriculum starts from decentralized networking (Reticulum, LoRa) and leads into licensing and digital amateur radio. W3 teaches 44Net and connects the lab through 44Net Connect. |
| **Hands-on projects for radio clubs and maker organizations** | The program is hosted by a makerspace. A station, node-building, antenna and PCB workshops, and a measurement lab are all hands-on. |
| **Learning, Experimenting, Doing** | Learning: the curriculum. Experimenting: SDRs, Raspberry Pis, kits, citizen-science data. Doing: the station, the club and on-air operation. |
| **New audiences** ("projects that introduce new audiences to amateur radio, such as those in makerspaces") | The audience is software, security, sysadmin and maker communities, most of them new to amateur radio. |
| **Research and development with real users** | Datasets and the orchestrator answer practical questions for Reticulum and LoRa users. Improved MeshChat Linux builds serve existing downloaders. |
| **Measurable impact** | Specific targets (§3), an education cost of about $150 per unique workshop participant, and public reporting. |
| **Geography** | We have not found an ARDC grantee in metro Atlanta. Little Five Points sits between Fulton and DeKalb counties. |
| **Sustainability** | The equipment stays in service, trained co-instructors become leads, and open materials outlive the grant (§8). |

## 6. Who will carry out the project?

*Name people only with their written consent.*

- **[[NAME]], Program Director / Technical Director** (8 hours/week, paid). Responsible for program management, station build coordination, the lab's research threads and reporting. [[2–3 sentences of relevant professional background: software, networking, research or teaching experience. State the amateur license status accurately; do not imply operating experience beyond what exists.]]
- **[[NAME, CALL SIGN, CLASS]], Station Trustee and adviser** (stipend). An experienced licensee who reviews the station design and RF-safety evaluation, serves as club trustee, mentors new licensees and approves any amateur-band configuration. [[years licensed, relevant experience]]
- **Instructors** (paid per workshop). [[N]] Sandbox members have expressed interest in teaching [[topics]]. [[Name those who consent, with a one-line background each.]] Each workshop pairs a lead with a co-instructor to build the next cohort of teachers.
- **Build pipeline maintainer** (fixed-price contract). [[NAME/handle, with consent]], who created Sandbox's automated MeshChat build pipeline, will extend it to track upstream releases and add ARM64 builds.
- **Sandbox initiatives** (volunteer). The Ops initiative hosts lab data on existing Sandbox infrastructure, and the Fabrication initiative produces enclosures and fixtures [[confirm with initiative leads]].
- **Advisory partners.** [[Radio club / VE team / university club / accessible venue that provided letters of support]].
- **Treasurer and board.** [[NAME/role]] manages restricted-fund accounting. Board members approve payments to anyone paid by the grant, who never approve their own invoices.

## 7. How does the project meet ARDC's open-access goal?

| Output | License | Where |
|---|---|---|
| Curriculum: slides, handouts, lab guides, bills of materials | CC BY-SA 4.0 | git.sandboxatl.org, plus a public mirror |
| Orchestrator, analysis code, build-pipeline improvements | MIT (compatible with MeshChat's MIT license and with Reticulum's license) | git.sandboxatl.org, plus a public mirror |
| Observatory data | CC BY 4.0 | Zenodo (DOI) and live dashboard |
| Datasets generated with Reticulum | CC BY 4.0, with a notice of the Reticulum License conditions; we will brief the Reticulum author before publication | Zenodo (DOI) |
| PCB designs | CERN-OHL-S | git.sandboxatl.org |
| Regulatory opinion, technical notes, reports | CC BY 4.0 | sandboxatl.org |

Nothing produced with ARDC funds will be paywalled or proprietary. Sandbox's self-hosted forge is the primary home. Public mirrors and DOI deposits ensure the outputs survive any single site.

## 8. Supporting information

### Budget summary (detail in the attached spreadsheet)

| Component | Amount |
|---|---:|
| Personnel: Program Director (416 h @ $30), Trustee/adviser stipend, apprentice honoraria, build-pipeline contract | $16,380 |
| Education: instructors (20 × $300), workshop hardware and materials, FCC fee reimbursement, accessible delivery, outreach | $13,438 |
| Station: transceivers, antennas, feed line, protection and electrician, power, test equipment, computers, storage and safety | $9,347 |
| Lab: observatory (web SDR, wideband SDR), conducted testbed, field kits | $4,480 |
| Other direct: regulatory opinion (published), club license fee, dissemination | $1,345 |
| Indirect at 10% of direct: facility share, insurance, bookkeeping, contingency | $4,499 |
| **Total** | **$49,488** |

**Cost basis.** Prices were checked December 2026 from US vendors and include 8.9% Atlanta sales tax and shipping. [[Replace estimates with quotes; attach the HRO Atlanta quote if obtained.]]

**What Sandbox contributes.** Sandbox contributes the facility beyond the 10% indirect share, existing fabrication and electronics equipment, self-hosted infrastructure, and about 400 volunteer hours.

**Other funding.** A complementary $2,109 request to the ARRL Foundation [[pending / planned]] covers training and APRS handhelds, 2 m antenna-building materials, license manuals and exam-session supplies. **No item is requested from both funders.** [[Add the member-funded "Open Communications Lab" campaign total, if launched.]]

### Sustainability

- **Equipment.** The station and lab equipment stay in service at Sandbox under an inventory and loan register.
- **People.** Co-instructors trained in year one lead future workshops, and research apprentices maintain the instruments.
- **Revenue.** After year one, workshops move to sliding-scale pricing of the kind Sandbox advertised for its 2026 PCB workshop, with reduced-price places kept. If take-home kits are offered, sales at cost recycle into hardware.
- **Membership.** The club and the program are expected to attract new members.
- **Continuation.** Any follow-on request will rest on year-one results, for example a rooftop antenna once approved, closed-loop experimentation at larger scale, or a train-the-trainer program for other hackerspaces.

### Risks and mitigation

| Risk | Mitigation |
|---|---|
| No antenna permission beyond the suite | Station designed for indoor, window and portable antennas; rooftop deferred |
| Facility accessibility | Portable kits, partner venues, remote access |
| Encryption or automation compliance | Written separation policy, Trustee approval, hardware interlocks, published regulatory opinion |
| Part 15 compliance of LoRa settings | Configuration register; 500 kHz bandwidth or 15.249 power; cabled testing |
| Instructor availability | A pool of interested instructors; co-instructor pipeline |
| Key-person dependency | Experienced adviser; documented procedures; deputies for each role |
| Low turnout | Free entry, partner promotion, repeat popular workshops |

### Attachments

1. Budget spreadsheet (`budget/budget.csv`, exported to XLSX).
2. [[IRS determination letter, or fiscal-sponsor agreement]].
3. Letters of support: [[VE team / radio club / university club / accessible venue]].
4. [[Landlord correspondence on antennas, if any]].
5. Equipment source list with URLs (`budget/equipment_sources.csv`) and vendor quotes.
6. One-page program summary.
7. [[Optional: photos of past Sandbox workshops, with consent]].
