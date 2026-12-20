# Organizational Evidence Dossier: Sandbox Atlanta / Technology Empowerment Lab, Inc.

Prepared 2026-12-20 from public sources only. Every statement is tagged:

- **[V]**: verified in a primary public source (URL in the source register, `administration/source_register.md`)
- **[A]**: applicant-provided or claimed; not yet independently verified
- **[E]**: my estimate or derived calculation
- **[U]**: unverified or contradicted; needs applicant input

> **Headline findings**
> 1. **Legal applicant.** Technology Empowerment Lab, Inc. ("TEL") is the legal entity. It is a Georgia nonprofit corporation with EIN 99-1522721, and it filed an IRS e-Postcard (990-N) for tax year 2024 [V]. It does **not** appear in IRS Publication 78 data or in the Exempt Organizations Business Master File (edition of 7 Dec 2026, all regions) [V]. The Open Collective ledger records a **$600 "IRS 501c3 application" expense on 2025-11-07** [V], which matches the Form 1023 user fee. **501(c)(3) recognition cannot be verified publicly.** This is the single biggest eligibility risk for ARDC (see §1).
> 2. **Finances.** Open Collective's "$151k total received" includes a **$64,264.85 opening balance migrated into the ledger on 2025-04-02** [V]; that amount is not new income. Recurring 2026 operating income was about **$48.6k** against about **$69.4k** of expenses, roughly 83% of which was rent [E]. Funds held across the collective and its projects total about **$41.5k** [V/E].
> 3. **Reticulum and PCB workshops.** No public record (calendar, Open Collective, Mastodon or wiki) shows a Reticulum workshop having occurred [U]. The two-day PCB workshop (23 May and 6 June 2026) was listed on Open Collective at $150/$75 but recorded **zero** ticket transactions there [V]. Whether either took place, and their attendance, must come from the applicant.
> 4. **MeshChat.** Sandbox's MeshChat repository is a **packaging and continuous-build pipeline**: 13 Linux AppImage releases (5 Jun to 14 Dec 2026, 306 downloads in total), built from an unchanged upstream commit with refreshed RNS/LXMF libraries [V]. It is valuable infrastructure work but **not original MeshChat development**, and the application must describe it accurately.
> 5. **"radio-design-stuff" is not RF design.** That repository holds artwork (mascot, stickers, web backgrounds) for **Sandbox Radio**, an AzuraCast internet *music* stream launched at a party on 18 Dec 2026 [V]. It must not be presented as amateur radio or electronics work. The name overlap also argues against calling the new initiative "Sandbox … Radio …".

---

## 1. Legal identity, tax status and eligibility

| Item | Finding | Status |
|---|---|---|
| Legal name | Technology Empowerment Lab, Inc. (Open Collective host legal name) | [V] |
| Relationship | "Sandbox is a project of Technology Empowerment Lab Inc, a non-profit organization" (sandboxatl.org footer). Wiki: "Sandbox handles finances and contractual relationships through a non-profit corporation called Technology Empowerment Lab." | [V] |
| EIN | 99-1522721 (IRS e-Postcard data; organization address 483 Moreland Ave NE, Atlanta, GA 30307) | [V] |
| IRS filings found | Form 990-N (e-Postcard) for tax year 1 Jan to 31 Dec 2024 | [V] |
| IRS determination (501(c)(3)) | **Not found.** Absent from Pub 78 data (eligibility to receive deductible contributions) and from the EO BMF (eo_ga.csv and eo1 to eo4, file dated 7 Dec 2026). The $600 Form 1023 user fee was recorded 2025-11-07. | **[U]: blocker** |
| Georgia incorporation | Ledger shows "Nonprofit Registration – State of GA" ($90, 2025) and "GA Annual Corporate Registration" ($40, Apr 2026). The GA SOS database refuses automated queries. | [V] (expenses only); certificate [U] |
| Governance | Nonprofit governed by a board that sets formal policy, appoints officers who "sign contracts with landlords or funding institutions", and reports to members. Day-to-day operation is a membership do-ocracy with monthly general meetings. | [V] (wiki, "Sandbox Structure") |
| 501(c)(3) compliance language | Board rules prohibit spending or use "in violation of 501c3 non-profit designation". The paid-events policy requires board review for 501(c)(3) compliance. | [V] |
| Fiscal-host arrangement | TEL is its own Open Collective host (ORGANIZATION account, 0% host fee), approved 2024-11-15. | [V] |

**Implications for ARDC eligibility.** ARDC requires a "U.S.-based 501(c)(3) public charity" or a 501(c)(3), government or school **fiscal sponsor**. Before submission we need one of the following:

1. **The IRS determination letter**, if issued. Recognition is generally retroactive to incorporation if Form 1023 was filed within 27 months. If the letter arrived in Nov–Dec 2026 it may simply not be in the IRS files yet.
2. **The pending Form 1023 confirmation** (Pay.gov receipt and filing date), plus written guidance from ARDC (giving@ardc.net) on whether it will review an application while recognition is pending. ARDC's review takes 60–120 days, so a determination could arrive before contracting. **Ask ARDC; do not assume.**
3. **A fiscal sponsor.** Atlanta Radio Club, Inc. (EIN 58-1274392) is a recognized 501(c)(3) (ruling 1977) [V] and the most mission-aligned local option, but sponsoring payroll for a $60–75k grant is a substantial ask. Professional fiscal sponsors typically charge 5–10%, which can sit inside ARDC's 20% indirect allowance. Note that Open Source Collective is a 501(c)(6) and would **not** qualify.

ARDC also asks 501(c)(3) applicants to consider the **public support test**. A large private-foundation grant can affect a young charity's public-support ratio, so the treasurer should get CPA input. This matters especially because Sandbox's other income is mostly member dues and sublease rent.

## 2. Facility

| Item | Finding | Status |
|---|---|---|
| Address | 3rd floor, Hartz/"Harts" building, 483 Moreland Ave NE, Atlanta, GA 30307 (Little Five Points), above Liminal Space Collective | [V] |
| Accessibility | "We are unfortunately not wheelchair accessible." (homepage) | [V] |
| Tenure | Lease began about Nov–Dec 2024. First ledger entries are "Georgia Power Initial Deposit + Nov Service" and "Rent – December 2024"; an opening party was held in January 2025. | [V] (ledger); lease term [U] |
| Rent | $4,366/mo (Jan–Apr 2025), $4,000/mo (Jul–Nov 2025), **$4,511.88/mo throughout 2026** | [V] |
| Landlord | 483 Moreland LLC. Sandbox earned $945 in 2026 providing **IT support to the landlord**, which signals a working relationship. | [V] |
| Sublease income | "MIR" office-space contribution of $1,500/month (recorded Dec 2024 onward) | [V] |
| Lease restrictions | Board rules: "Don't damage or modify the interior or exterior structure without permission from the landlord." | [V] |
| Space-use decisions | "Permanent designations for space use" and "resource allocations" need **rough consensus of all members**. | [V] |
| Utilities | Georgia Power (≈$200–570/mo), Comcast internet (≈$268/mo), Gas South (≈$35–155/mo) | [V] |
| Insurance | Business liability insurance: $521 (2025), $590 (Feb 2026) | [V]; coverage limits [U] |
| Rooftop and antenna rights | No public information | **[U]: landlord permission required** |

**Gaps in 2025 rent entries.** Rent was not recorded for Jun, Aug, Sep and Oct 2025 (May was partial, at $2,000). Ask the treasurer whether those payments were made off-platform, deferred, or abated. A reviewer will not see this, but our own financial statements must reconcile.

## 3. Finances (Open Collective; unaudited, recording-date basis)

All figures come from 1,742 Open Collective transactions retrieved 2026-12-20 via the public GraphQL API, including child projects [V]. They are **not audited**, and recording dates sometimes lag the period they cover (for example, six months of sublease income was entered in Nov 2026).

| Category | 2025 | 2026 (to 20 Dec) | All-time |
|---|---:|---:|---:|
| Online membership dues | $16,440 | $26,680 | $44,000 |
| Cash membership dues | — | $680 | $680 |
| Online one-time and other donations | $2,856 | $3,752 | $6,608 |
| Cash donations and fundraisers | $1,198 | $1,443 | $2,641 |
| Office sublease (MIR) | $18,000 | $15,000 | $33,000 |
| IT support (landlord) | — | $945 | $945 |
| Conference proceeds (CounterSpy) | $5,800 | — | $5,800 |
| Interest | $94 | $100 | $195 |
| **Opening balance migrated (not income)** | $64,265 | — | $64,265 |
| Rent | −$36,048 | −$57,934 | −$93,982 |
| Utilities | −$8,029 | −$8,484 | −$16,513 |
| Insurance | −$521 | −$590 | −$1,111 |
| Legal, IRS and state registration | −$810 | −$1,102 | −$1,912 |
| Other (security hardware, equipment, software) | −$1,086 | −$310 | −$1,396 |
| Payment-processor fees | −$638 | −$1,007 | −$1,673 |

Additional facts:

- Open Collective headline stats [V]: total received $151,112.18 (parent; includes the migrated opening balance); total spent $114,557.82; **parent balance $34,892.90**; Open Collective's "yearly budget" estimate $61,081.12 (an automated estimate, not an adopted budget); 812 contributions from 96 contributors.
- **Earmarked project funds** [V]: CounterSpy Conference $4,800; Ops Initiative $1,000; Fabrication Initiative $419.41; Promotional Fund $338. These bring total holdings to about **$41,450** [E].
- **The "$1,000 internal conference-fund transfer"** [V] was a balance transfer from the CounterSpy Conference project to the **Ops Initiative** ("Support the data infrastructure at Sandbox") on 2025-05-15. It is an internal reallocation, not income, and has not yet been spent.
- **Membership trend** [V]: monthly online contributions grew from about $1,400 from roughly 23 contributors (early 2025) to $2,500–3,460 from 40–46 contributors (Sep–Dec 2026). Dues are $80/month standard and $40/month low-income. In 2026, 200 of 432 dues payments were at the low-income rate.
- **Structural gap** [E]: in 2026, recurring income (about $48.6k) did not cover occupancy costs (about $67k including utilities). Reserves fell from about $65.5k (Feb 2026) to about $41.5k (Dec 2026). This bears on sustainability and reviewer confidence. The grant cannot be framed as operating support, and the facility contribution must be proportionate (see the budget workbook).
- **Prior Reticulum workshop revenue**: **none identifiable** on Open Collective [U]. If fees were collected off-platform, the paid-events policy requires at least 50% of net proceeds to go to Sandbox. Records should exist with the board.

## 4. Programs and public engagement (public calendar, Dec 2024 – Mar 2027)

Source: the public Nextcloud iCal feed linked from the homepage [V]. The 130 public events are listed in `evidence/public_calendar_events_2024-2027.csv`.

| Activity | Evidence | Relevance |
|---|---|---|
| **Friday 6 PM open house** | Weekly recurring since 2024-12-20; current, no end date | [V]: recruitment funnel |
| **Sysop meetups** | Biweekly since Feb 2025 (Thu, then Tue), ongoing Dec 2026: "running servers, self-hosting… diy digital infrastructure" | [V]: networking and infrastructure skills base |
| **Digital Security Clinic** | About monthly since Jul 2025 ("first workshop took place at Sandbox in July 2025", wiki) | [V]: privacy and encryption education (non-amateur context) |
| **Repair days / Repair Café** | Mar 2025 onward, about monthly in 2025–26; soldering is included | [V]: hands-on electronics |
| **ATL Women in Cyber beginner solder workshop** | 7 Nov 2026, hosted at Sandbox | [V]: partner-hosted electronics education |
| **OWASP Atlanta** collaborations | CTF talk (Feb 2026), CTF competition (Mar 2026), CTF 101 (Oct 2026), AppSec CTF (Jan 2027), vulnerability research talk (Mar 2027) | [V]: recurring external partner |
| **ATL2600** | Monthly meetup at Sandbox from Oct 2026 | [V] |
| **Electronic Frontiers Georgia** talks | Sep and Oct 2025 | [V] |
| **CounterSpy** digital security conference | 5–6 Apr 2025, talks and workshops; video archive at counterspy.zip | [V]: demonstrated event execution |
| Co-op Cloud convergence and intro | Apr and Jun 2026 | [V] |
| Linux Transition Workshop, Intro to 3D printing, HTML Day, Strudel (live-coding music) workshops ×3, Game Jam | Jun–Nov 2026 | [V]: workshop delivery capacity |
| AI Show-and-Tell | Jul 2026 | [V] |
| "Cool Paper Club – Bio Initiative" | 21 Oct 2026 | [V]; possibly relevant to research culture [A?] |
| **Reticulum / MeshChat workshop** | **Not on public calendar** | **[U]** |
| **Circuit Board Design Workshop** | Open Collective event only (23 May and 6 Jun 2026; 15 member places at $75 and 15 general at $150; low-income places mentioned); **0 Open Collective transactions**; not on public calendar | **[U]** |
| Sandbox Radio launch party | 18 Dec 2026 (internet music station, *not* amateur radio) | [V] |

**Reviewer-perception note.** The public calendar is the first thing a diligent reviewer will find. Alongside the technical programming it shows many community, cultural and political-education events. Educational and issue-oriented programming is permissible for a 501(c)(3), but partisan campaign activity is not, and I saw none. The practical recommendation is to give the Open Communications Lab its **own clearly documented web presence** (program page, curriculum repository, event series), so its work is easy to find and evaluate on its own terms. A related point: the Digital Security Clinic and "encryption" themes are an asset for the networking curriculum but must stay clearly separated from amateur-radio activity (see `project/compliance_and_safeguarding.md`).

## 5. Technical infrastructure and software

| Asset | Evidence | Status |
|---|---|---|
| Self-hosted Forgejo (Forgejo 17.0.1, Gitea-1.22-compatible API) at git.sandboxatl.org; org "sbx" created 2026-02-04; 4 repositories | API | [V] |
| `sandboxatl.org` website repository, migrated from git.mirnet.org; Zola blog with Forgejo Actions publish workflow; builder image repo `zola-builder` | API, tree | [V] |
| `reticulum-meshchat`: Forgejo Actions workflow, **weekly** cron (Mon 00:00) plus manual dispatch, running on a self-hosted `docker-build` runner; pins third-party actions by commit SHA; upgrades RNS/LXMF, builds the Electron AppImage, and publishes only when the version tuple changes | workflow YAML | [V] |
| MeshChat releases | 13 releases, 2026-06-05 → 2026-12-14, all `v2.3.0-b36dcdd-<RNS>-<LXMF>`; RNS 1.3.5→1.6.2, LXMF 1.0.1→1.3.2; **306 total downloads** | API | [V] |
| What the releases are | Upstream MeshChat (liamcottle, git submodule pinned at `b36dcdd`), rebuilt so Linux users get current Reticulum libraries. The README says "the lead developer has prioritized meshcore development". | [V] |
| Contributors | 30 commits on the build repository, all by one member (Forgejo user "brooke") | [V]; **bus factor = 1** |
| Licensing | The build repository has **no LICENSE file**; upstream MeshChat is MIT [V, per literature review]. The README says builds run "every night"; the cron is weekly. | [V]: fix both before submission |
| Upstream currency | Upstream MeshChat tagged **v2.4.0 on 2026-07-06** (last commit 2026-11-12, per literature-review clone), but Sandbox's submodule is still pinned at v2.3.0 / `b36dcdd` (April 2026). The README's statement that no new upstream release had been built is now out of date. | [V]: **update the submodule and README before citing the pipeline** |
| Reticulum License | MIT-style text plus field-of-use terms: no use in systems designed to harm people, and no use "in the creation of an artificial intelligence, machine learning or language model training dataset". The manual also discourages LLM-generated derivatives. | [V]: **Reticulum must stay out of the research bench and its datasets**; Reticulum teaching materials should be human-written |
| Reticulum tutorial | "Using Reticulum with Meshchat", first published 2025-09-01, updated 2026-04-13 (≈900 words, by "brooke"); shares an interface config file and Sandbox's own **Nomad Network page address**, i.e. Sandbox runs a Reticulum node/page | [V] |
| Server rack | Donated 42U rack with legacy Dell/HPE servers used as member virtual-lab test beds; new production server ("Phantom Phreak") with full-disk encryption and redundant boot disks; Proxmox/OpenZFS | Wiki | [V] |
| Other self-hosted services | Nextcloud (calendar), Outline wiki, AzuraCast (radio.sandboxatl.org), Forgejo | [V] |
| `radio-design-stuff` | Graphics for Sandbox Radio (Blender rig, PNG stickers, CSS for AzuraCast public page); 16 commits by user "enemy", 14–18 Dec 2026; no license | [V]: not RF work |

**Accurate framing for the application:** "Sandbox members operate their own Git forge, CI runners and servers. Since June 2026 a member-maintained pipeline has published 13 rebuilt Linux releases of the open-source MeshChat client, keeping it current with upstream Reticulum releases after upstream development slowed. Sandbox also runs a public Reticulum (Nomad Network) presence and has published an introductory Reticulum/MeshChat tutorial."

## 6. Equipment inventory (public)

The wiki inventory page is minimal [V]: "some computers, cnc boi, dart board, projectors, 3d printers", plus about 14 monitors around 24 inches. Fabrication: 3D printers, paper printing, CNC mill, Brother PE770 embroidery machine (bought Jan 2026, $226.59), sticker maker. Server rack as above. "Digital oscilloscope: successfully sourced" (wants list). **No radio equipment, SDRs, soldering stations, or test equipment is publicly inventoried** [U]. A physical inventory is a pre-submission task (`project/infrastructure_plan.md` §1).

## 7. Initiatives framework

Initiatives are member-led, report periodically to the membership, and may hold earmarked funds (wiki, "Sandbox Structure") [V]. Active or past initiatives include Fabrication, Digital Infrastructure/Ops, Sysop meetups, Repair Day, Digital Security workshop, CounterSpy (listed as a "successful prior initiative"), and proposed ones including "BioLab", "RC Planes" and "Media Station". **The Open Communications Lab should be chartered as a formal Sandbox initiative** with its own earmarked Open Collective project, which matches existing practice.

## 8. Claims from the brief: verification status

| Claim in brief | Finding |
|---|---|
| Established hackerspace in Little Five Points | [V], but young: about 2 years at the current site |
| Associated with Technology Empowerment Lab Inc. | [V] |
| Reticulum workshops already conducted | **[U]**: no public trace; need dates, attendance, photos, materials |
| About 13 MeshChat releases incl. 14 Dec 2026 | [V]: exactly 13, latest 14 Dec 2026; packaging, not development |
| Educational documentation | [V]: one tutorial post (2025, updated 2026) and an interfaces config |
| PCB workshop at $150/$75 with reduced places | [V] as advertised; **occurrence and attendance [U]** |
| $1,000 internal conference-fund transfer | [V]: CounterSpy → Ops Initiative, 15 May 2025 |
| Friday 6 PM open house | [V]: current |
| ≈$149,373 cumulative inflows | Now $151,112.18; **$64,265 of it is a migrated opening balance** |
| ≈$60,121 annual budget | Open Collective's auto-estimate is now $61,081; actual 2026 recurring income about $48.6k, expenses about $69.4k |
| Third-floor, no wheelchair access | [V] |
| "radio-design-stuff" = radio design | **Contradicted**: Sandbox Radio (internet music) artwork |
