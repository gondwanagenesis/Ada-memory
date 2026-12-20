# Sandbox Open Communications Lab: Grant Package

Grant applications and the internal plan for a community amateur radio station, a decentralized-networking and radio curriculum, and an open measurement lab at **Sandbox** (a program of Technology Empowerment Lab, Inc.), the hackerspace at 483 Moreland Ave NE, Little Five Points, Atlanta.

> **Status: DRAFT v0.1, 2026-12-20. Nothing has been submitted.**
>
> The draft is built only from public sources and the original brief. Every factual claim is tracked in the evidence register. Text in **[[double brackets]]** in the applications must be filled in or verified before submission.

## Targets

| Funder | Program | Amount | Deadline |
|---|---|---:|---|
| Amateur Radio Digital Communications (ARDC) | Grant program | **$49,488** (12 months) | **January 15, 2027** (next: April 1, 2027) |
| ARRL Foundation | General grant (≤ $3,000) | **$2,109** | Window February 1–28, 2027 (or June 1–30) |

## Read in this order

| File | What it is | Audience |
|---|---|---|
| [`00-strategy-memo.md`](00-strategy-memo.md) | **Start here.** What the research changed, eligibility, go/no-go for January 15, framing, request size | Program lead, board |
| [`09-action-checklist.md`](09-action-checklist.md) | Dated to-do list from now to submission | Program lead |
| [`01-evidence-register.md`](01-evidence-register.md) | Every claim, marked verified / applicant-provided / proposed / open / inaccurate, with sources | Everyone editing the applications |
| [`02-ardc-application.md`](02-ardc-application.md) | Submission draft for ARDC, following ARDC's published question set | Submission |
| [`03-budget.md`](03-budget.md) + [`budget/`](budget/) | Line-item budget and justification, in-kind contributions, ARRL budget, Phase 2 roadmap; generator script and CSV | Treasurer, submission |
| [`04-arrl-foundation-application.md`](04-arrl-foundation-application.md) | Submission draft for the ARRL Foundation (non-overlapping items) | Submission |
| [`05-project-plan.md`](05-project-plan.md) | Work packages, roles, governance, timeline, risk register, sustainability | Board, program team |
| [`06-curriculum.md`](06-curriculum.md) | Learning pathway, ten workshops, instructor model, evaluation | Instructors |
| [`07-research-program.md`](07-research-program.md) | Component 3: research threads, methods, AI use and limits, data management | Research lead |
| [`08-regulatory-compliance.md`](08-regulatory-compliance.md) | Encryption separation, Part 15 LoRa, control operators and automation, licensing, siting, upstream licenses | Trustee, program lead |
| [`templates/`](templates/) | Treasurer request, instructor call, adviser invitation, letter-of-support request, landlord request, registration and media consent | Program lead |
| [`research/`](research/) | Research notes (grants, regulatory, equipment pricing) and ARDC grant lists for 2020–2026 | Reference |

## Updating the budget

```bash
cd budget
python3 build_budget.py   # edit line items in the script, then re-run; writes budget.csv
```

Paste the regenerated tables into `03-budget.md` §3, or regenerate them the same way.

## Ground rules for editing

1. **No unverified claims.** A sentence goes into a submitted application only if its evidence-register entry is "V."
2. **No names without consent.** No person is named as an instructor, adviser or partner until they agree in writing.
3. **This repository is public.** Keep private material out of it: participant data, member contact details, non-public financial records, correspondence.
4. **The brief was truncated.** The master prompt arrived cut off at 20,000 characters, during the Component 2 "Regulatory separation" section. Component 3, personnel, budget totals, timeline and the ARRL scope were rebuilt from the surviving framing; reconcile them with the full prompt when it is available.
