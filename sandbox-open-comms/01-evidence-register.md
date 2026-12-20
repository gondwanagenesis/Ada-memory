# Evidence Register

**Purpose.** Every factual claim the applications might make, with its evidentiary status. **Nothing goes into a submitted application unless it is marked V (verified) here or has been upgraded from A to V with documentation.**

**Checked:** 2026-12-20 from public sources: the Sandbox website, wiki and calendar; git.sandboxatl.org (Forgejo API); the Open Collective GraphQL API (1,742 ledger rows recomputed); IRS EO BMF and Pub 78; ProPublica; ARDC and ARRL pages; the independent Reticulum node map rmap.world.

**Legend**

| Code | Meaning |
|---|---|
| **V** | Verified from a public primary source (URL given) |
| **A** | Applicant-provided (from the master brief); plausible but **not yet documented**. Needs evidence before use. |
| **P** | Proposal: something the program will do, not something that exists |
| **Q** | Open question; must be answered before submission |
| **X** | A claim in the original brief that the public record does **not** support or that appears inaccurate. Do not use as written. |

---

## 1. Organization and legal status

| # | Claim | Status | Evidence / note |
|---|---|---|---|
| 1.1 | Sandbox is a hackerspace at 483 Moreland Ave NE, Atlanta, GA 30307 (Little Five Points) | V | https://sandboxatl.org/ |
| 1.2 | Sandbox occupies the 3rd floor of the Hartz (also spelled "Harts") Building | V | Homepage: "We lease out the 3rd floor of the Harts building in Little 5 Points" |
| 1.3 | Facility is not wheelchair accessible | V | Homepage: "We are unfortunately not wheelchair accessible." (on site since 2025-08-27) |
| 1.4 | Sandbox opened to the public in December 2024 | V | Sandbox Mastodon post, 2024-12-20: "Sandbox has opened!" (https://kolektiva.social/@sandbox/113686968034619234) |
| 1.5 | Weekly public open house, Fridays 6 PM | V | Homepage: "We're open every Friday @ 6PM!"; public calendar has a weekly Friday 18:00 Open House since 2025-03-07, still current |
| 1.6 | Membership: $80/month, or $40/month low income; sponsor plus one-week no-objection period; 24/7 keycard access | V | Sandbox wiki (membership page); Open Collective tiers |
| 1.7 | Legal entity holding funds is **Technology Empowerment Lab, Inc.** (TEL), fiscal host of Sandbox's Open Collective with a 0% host fee | V | Open Collective host profile (legal name "Technology Empowerment Lab, Inc."); hosts only Sandbox |
| 1.8 | TEL is a recognized 501(c)(3) public charity | **Q / X** | **Not found** in IRS EO Business Master File (GA, updated 2026-12-07), IRS Pub 78 (updated 2026-12-17) or ProPublica. Ledger shows a Georgia nonprofit registration ($90, 2025) and an "IRS 501c3 application" fee ($600, late 2025, consistent with the Form 1023 user fee). The website footer called it "a recognized 501(c)(3)" until 2025-10-09, when a commit titled "Correct non-profit description" changed it. **Eligibility-critical: obtain the IRS determination letter or Form 1023 status.** |
| 1.9 | Governance: members run the space as a do-ocracy with initiatives; the TEL board sets core rules, handles money, contracts and rent | V | Sandbox wiki, "Sandbox Structure" |
| 1.10 | Exact legal name, EIN, Georgia control number, board roster, authorized signatory | Q | Ask the treasurer (see `templates/treasurer-data-request.md`) |
| 1.11 | Name collision: an unrelated older "Sandbox ATL" (Tech Square collaboration platform) exists | V | Always identify the applicant as "Sandbox, a program of Technology Empowerment Lab, Inc., Little Five Points" *(confirm wording)* |

## 2. Finances (public, unaudited Open Collective ledger)

All figures are unaudited. [OC] = reported by Open Collective; [RC] = recomputed from the ledger (reproduces OC per-year figures to the cent).

| # | Claim | Status | Evidence / note |
|---|---|---|---|
| 2.1 | "~$149,373 cumulative financial inflows" | **X as worded** | Real OC figure (main collective, net of Stripe fees, as of 16 Dec 2026). **But** it includes a **$64,264.85 starting balance** moved onto the platform on 2025-04-02. It is not income earned in the period. Do not present it as revenue. |
| 2.2 | Income earned Dec 2024–19 Dec 2026, excluding the opening balance and internal transfers: **about $93,800** | V [RC] | Recomputed. Usable with exact wording (see §2 note) |
| 2.3 | "~$60,121 annual budget" | **X as worded** | This is OC's automated **income estimate** (monthly pledges × 12 + other receipts in the trailing 12 months), not a budget. Today it is $61,081 [OC]. If cited, call it "Open Collective's automated estimate of annual income." |
| 2.4 | 2026 (to 19 Dec): income about $48,500; expenses about $68,400 | V [OC/RC] | Income: about $30,400 online member contributions and donations; $15,000 office-space rental from a tenant organization; smaller cash, fundraiser, IT-services and interest items. Expenses: mainly rent, utilities and internet. |
| 2.5 | 2025: income excluding the opening balance about $44,400; expenses about $46,500 | V [RC] | Includes $5,800 conference contribution (CounterSpy) and $18,000 office-space rental |
| 2.6 | Monthly supporters: **47 people, $3,090/month** (Dec 2026); up from 27 (Dec 2025) and 12 (Dec 2024) | V [OC/RC] | 27 at $80, 18 at $40 (low income), 3 custom amounts. **Strong momentum indicator.** |
| 2.7 | 94 distinct individuals have contributed online since Dec 2024 | V [RC] | Excludes placeholder accounts for host-added funds |
| 2.8 | Balance $41,450 across all accounts ($34,893 main) | V [OC] | **Not** unrestricted or available: child balances are earmarked; the main balance must cover about $4,512/month rent; the balance fell by about $20,900 in 2026 |
| 2.9 | Facility cost about $54K/year rent ($4,511.88/month) plus about $8.5K utilities and internet | V [RC] | Rent paid to the building's owner (an LLC) |
| 2.10 | Reticulum classes generated revenue that could count as early investment | **X / A** | **No** Reticulum, radio, class or workshop transactions appear anywhere in the ledger. Any fees were collected off-platform or under generic labels (for example, a $1,061 "Fundraiser" on 2026-04-22). **Do not claim** without treasurer documentation. |
| 2.11 | Internal conference-fund transfer of about $1,000 to Fabrication/Ops | V (partly) | On 2025-05-15, $1,000 moved from the CounterSpy Conference project to **Ops Initiative** ("Support the data infrastructure at Sandbox"), unspent. **No** transfer to Fabrication. |
| 2.12 | Fabrication Initiative is funded by member micro-donations | V | $788 received (online gifts from 14–17 donors plus cash); $419 balance |
| 2.13 | Recurring infrastructure spending (business internet, security hardware) | V | Comcast business internet, about $253–269/month, Dec 2024–Oct 2026 |
| 2.14 | Server or network equipment purchases | Q | None recorded; servers appear to be donated (see 4.3). Ask who owns them. |
| 2.15 | Completeness of the ledger | Q | A few 2025 months lack rent entries, and some entries were recorded in batches. The treasurer should confirm the OC ledger is complete and reconciles to bank statements. |

**Approved wording (pending treasurer sign-off):**
> "Sandbox publishes its finances openly on Open Collective. According to that public, unaudited ledger, in 2026 (through December 19) Sandbox recorded about $48,500 in income, mostly member dues and donations plus office-space rental, and about $68,400 in expenses, principally rent, utilities and internet for its Little Five Points facility. Forty-seven people support Sandbox through monthly contributions, up from 27 a year earlier and 12 at opening."

## 3. Educational and community activity

| # | Claim | Status | Evidence / note |
|---|---|---|---|
| 3.1 | Sandbox has organized Reticulum classes | **A (unverified)** | No class appears on the public calendar (131 events), Mastodon, Meetup, Open Collective, wiki or site history. **Needed:** dates, attendance, instructors, materials, photos (with consent). If documented, this becomes the proposal's strongest evidence. If not, drop the claim. |
| 3.2 | Published tutorial "Using Reticulum with Meshchat" | V | https://sandboxatl.org/blog/meshchat/ by a Sandbox member, dated 2026-04-13 ("originally published 2025-09-01"); CC BY 4.0. Covers Reticulum concepts, MeshChat install, interface import, NomadNet browsing, FAQ. It does **not** mention classes or hardware builds, and links to upstream MeshChat releases rather than Sandbox's builds. Minor errors: "4 interfaces" vs 3 listed. It is the only blog post. |
| 3.3 | Two-day Circuit Board Design Workshop (23 May and 6 Jun 2026), $150 / $75 / "discounted low income spots" | V (listing) / **Q (occurrence)** | Listing: https://opencollective.com/sandbox-atl/events/circuit-board-design-workshop-dadda81b. **0 orders** on OC; not on public calendar. Ask whether it ran (attendance, payment channel). Cite only as a pricing model unless occurrence is documented. |
| 3.4 | CounterSpy security conference held at Sandbox, April 5–6, 2025 | V | Wiki, press coverage, and the counterspy.zip archive; a $5,800 conference contribution in OC. Demonstrates capacity to run a multi-day public technical event. |
| 3.5 | Recurring free technical programming: Digital Security Clinics (13 listed), Repair Days/Cafés (6), biweekly Sysop meetup, CTF/OWASP Atlanta events, ATL2600 monthly, Linux Transition Workshop, Intro to 3D Printing, HTML Day, live-coding workshops, Electronic Frontiers Georgia talks, a beginner soldering workshop hosted for an outside group | V (scheduled) | Public calendar (131 events since 2025). Occurrence verified for some (first security clinic, CounterSpy). Many of the 131 calendar entries are social or cultural events (film, game and karaoke nights, plays, meetings), a few are future-dated, and most are announced rather than verified as held. **Wording:** "dozens of free technical events," naming the categories. Ask for attendance records where they exist. |
| 3.6 | Previous Reticulum participants show repeat attendance or continuing interest | A | Needs records |

## 4. Software, infrastructure and technical capability

| # | Claim | Status | Evidence / note |
|---|---|---|---|
| 4.1 | Self-hosted Forgejo at git.sandboxatl.org with self-hosted CI runners and a container registry | V | Forgejo v17.0.1; org "sbx" created 2026-02-04; 4 repositories |
| 4.2 | Website built with Zola via a custom CI builder image (zola-builder), rebuilt weekly | V | https://git.sandboxatl.org/sbx/zola-builder |
| 4.3 | Member-run infrastructure: donated 42U rack, on-site servers, Outline wiki, Nextcloud (SSO listed on wiki; not independently verified) | V (mostly) | Sandbox wiki. DNS suggests git and radio subdomains are hosted on-site (business internet); website, wiki and Nextcloud run on a cloud server. Say "self-administered," not "all on-site." |
| 4.4 | Sandbox maintains Linux builds of Reticulum MeshChat: **13 releases** (5 Jun–14 Dec 2026), Linux x86_64 AppImage, **about 300 downloads** (280 earlier on 2026-12-20, 306 later that day; the count is live, so cite "as of [date]") | V | https://git.sandboxatl.org/sbx/reticulum-meshchat/releases |
| 4.5 | Nature of the MeshChat work | V (assessment) | **Automated packaging and CI, not original software.** It is a wrapper repository with a git submodule pinned to upstream commit b36dcdd (April 2026). A weekly CI job rebuilds against the latest RNS/LXMF libraries and publishes an AppImage when versions change. No source patches; no license file in the wrapper (upstream is MIT). The pinned submodule means builds miss upstream MeshChat v2.4.0 (2026-07-06) and later. **Describe accurately:** "an automated, self-hosted build pipeline that has produced 13 Linux releases tracking the latest Reticulum libraries." |
| 4.6 | `radio-design-stuff` is a radio engineering repository | **X** | Contents are branding (mascot rig, stickers, website backgrounds, player skin) for **Sandbox Radio**, an internet music stream (radio.sandboxatl.org, AzuraCast; launched 2026-12-18). It contains no RF, antenna or PCB design. **Do not cite as engineering evidence.** |
| 4.7 | Sandbox operates Reticulum network nodes | V (strong inference) | rmap.world lists a NomadNet node "Sandbox Atlanta" (99c742f7…; referenced in the tutorial) with an LXMF propagation node, last seen 2026-12-17. It also lists a LoRa node "SandboxLoRav4" at Sandbox's coordinates (915 MHz, 250 kHz bandwidth, SF8, transport enabled, first seen 2026-12-12). **Confirm the operator, hardware, antenna and regulatory basis** (Part 15 or Part 97) against the program's Part 15 policy (`08-regulatory-compliance.md` §2) before citing it. |
| 4.8 | Fabrication tools: 3D printers (Ender 3 V2, TAZ 5 working), resin printer (inoperable pending PPE and training), CNC mills (not working), embroidery machine, sticker cutter; separately, a soldering station and oscilloscope | V | Sandbox wiki. Fabrication initiative scope: 3D printing, stickers, embroidery, printing, CNC. Electronics benches are not part of it. |
| 4.9 | Electronics test equipment beyond one oscilloscope | Q | Inventory needed |

## 5. Amateur radio

| # | Claim | Status | Evidence / note |
|---|---|---|---|
| 5.1 | Sandbox has any existing amateur radio station, club, call sign or licensed members | **Not found** | No public reference. Amateur radio is the **new** element of this program. Present it honestly as such. |
| 5.2 | Proposed Technical Director will be licensed (Technician + General) before submission | A / P | Target: early January 2027. Record the call sign and class only after the FCC ULS grant. |
| 5.3 | Experienced licensed adviser or trustee | Q | Must recruit before submission (see `templates/adviser-invitation.md`) |
| 5.4 | Rooftop or exterior antenna permission | Q | Sandbox's board rules forbid exterior changes without landlord permission. Request sent? See `templates/landlord-antenna-request.md`. |

## 6. Personnel and partners

| # | Claim | Status | Evidence / note |
|---|---|---|---|
| 6.1 | Interested paid instructors | Q | Recruitment call drafted |
| 6.2 | Letters of support (radio clubs, VE team, university club, accessible venue) | Q | None requested yet |
| 6.3 | MeshChat build maintainer willing to expand the pipeline and be named | Q | Ask the maintainer directly; name no one without consent |
| 6.4 | Ops and Fabrication initiatives will support the lab (hosting, enclosures) | A | Confirm with initiative leads |

## 7. Grant program facts

| # | Fact | Status | Source |
|---|---|---|---|
| 7.1 | ARDC 2027 deadlines: Jan 15, Apr 1, Jul 1, Sep 1; evaluation takes 60–120 days | V | https://www.ardc.net/apply/ ; portal https://grants.ardc.net/ ("Next deadline: Jan 15, 2027") |
| 7.2 | ARDC eligibility: US 501(c)(3) public charity, government agency, school or university; others need a 501(c)(3) (or government/school) fiscal sponsor | V | ARDC apply page; small-grant terms require a public-charity warranty for grants ≤ $50,000 |
| 7.3 | ARDC indirect costs up to 20%; personnel allowed with time estimates; itemize large purchases; no match required; disclose other funders | V | ARDC application instructions |
| 7.4 | ARDC open-access requirement and preferred licenses (GPL/AGPL/MIT/BSD/LGPL; CERN-OHL; CC BY-SA/CC BY/CC0) | V | ARDC application instructions |
| 7.5 | ARDC priorities include "Open Source curriculum: incorporating amateur radio into computer networking and computer programming, ideally integrating the utilization of 44Net address space" and hands-on projects for radio clubs and **maker organizations** | V | ARDC priority areas (April 2025); quote exactly |
| 7.6 | ARDC 2025: 268 proposals reviewed, 79 funded (about 30%); median grant about $19K (2025), about $17K (2026) | V | ARDC annual reporting; grant lists |
| 7.7 | No ARDC grant to a metro-Atlanta grantee identified; no ARDC grant to Reticulum identified | V (as of search) | ARDC grant lists 2020–2026 |
| 7.8 | 44Net Connect: ARDC's open-source, self-service WireGuard service providing 44Net public addresses; requires a 44Net Portal account with a **verified amateur call sign** | V | https://www.ardc.net/44net/ ; https://wiki.ampr.org/wiki/44Net_Connect. Confirm the acceptable-use policy for encrypted Reticulum traffic on 44Net addresses. |
| 7.9 | ARRL Foundation general grants: windows Feb 1–28, Jun 1–30, Oct 1–31; generally ≤ $3,000; no emergency-communications projects; no ongoing operations; prefers evidence of other fundraising | V | https://www.arrl.org/amateur-radio-grants |
| 7.10 | ARRL Foundation Club Grant Program (formerly ARDC-funded, up to $25,000) | V (discontinued) | ARRL Foundation: "no longer offering this grant program" |

*Regulatory facts are recorded in `08-regulatory-compliance.md`, and equipment prices in `03-budget.md` with sources.*
