---
name: due-diligence
description: Use when the user says "/due-diligence", "research this company", "market research on", "is this a good market", "competitor analysis", "investment memo", "diligence report", or names a company, startup or market to look into
---

# /due-diligence: a sourced memo on a company or market

The job 53 YC startups (2024-2026) sell: investment, deal and market research.

## 1. Frame it
State the question in one line ("Is X a good company to join / partner with / invest in?" or "How big and crowded is market Y?"). Ask only if the purpose is truly unclear.

## 2. Research (web)
Collect, with a source link for each fact:
- **What it is:** product, customer, business model, pricing if public.
- **Traction:** funding (amount, date, investors), revenue or user numbers if disclosed, hiring trend, web/app signals.
- **Team:** founders' prior work, relevant experience.
- **Market:** size estimates (say whose and how computed), growth, and 3-6 named competitors with one line each on how they differ.
- **Risks:** regulation, dependence on one platform/customer, lawsuits, layoffs, bad reviews.
Prefer primary sources (company site, filings, founders' own posts, reputable press). Mark anything from a single unverified source.

## 3. Memo
Save to `diligence/<name>-<date>.md` and print:
```
DILIGENCE  <name>  <date>
QUESTION: ...
VERDICT (one line): ...  confidence: low/medium/high
FACTS
- ... [source]
COMPETITORS
| name | how they differ | funding |
RISKS
- ...
OPEN QUESTIONS (what would change the verdict)
- ...
```

## Rules
- This is research, not financial advice. Never tell the user to buy, sell or invest; give the facts and the open questions.
- Numbers without a source are left out, not estimated silently. Estimates are labelled with the method.
- Note the date of every number; old funding or revenue figures say so.

## What the startups add that this doesn't
Paid databases (PitchBook, filings, expert calls), private data rooms and portfolio monitoring.
