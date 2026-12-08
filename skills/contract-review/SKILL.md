---
name: contract-review
description: Use when the user says "/contract-review", "review this contract", "is this agreement okay", "what am I signing", "red flags in this NDA", "redline this", or shares an offer letter, NDA, lease, freelance or service agreement
---

# /contract-review: know what you're signing

The job 35 YC startups (2024-2026) sell in legal: review, research and redline legal documents.

## 1. Read it whole
Identify: parties, which side the user is on, what is being exchanged, length/term, governing law and jurisdiction. Ask which side they are on only if it is not obvious.

## 2. Pull the clauses that decide outcomes
Payment and when it is due · term, renewal and termination (and notice periods) · IP ownership and licences (does work done outside the contract get claimed?) · confidentiality scope and duration · non-compete and non-solicit (length, geography) · liability caps and indemnities · exclusivity · penalties, deposits, refunds · dispute resolution (arbitration, venue) · anything that changes unilaterally ("we may update these terms").

## 3. Report
Save to `contracts/<name>-review.md` and print:
```
CONTRACT REVIEW  <document>  (you are: <party>)
IN ONE LINE: <what this contract actually commits you to>
RED (push back before signing)
- §7.2 Non-compete: 2 years, worldwide. Ask for 6 months, your city/sector only.
  quote: "<exact clause text>"
AMBER (understand before signing)
- ...
GREEN / standard
- ...
MISSING: <things a contract like this usually has and this one doesn't>
QUESTIONS TO ASK THEM: 1. ... 2. ...
```
If asked to redline, write suggested replacement wording per clause, clearly marked as suggestions.

## Rules
- Quote the exact clause for every red and amber item, with its section number.
- Say plainly: this is not legal advice; for anything high-stakes (equity, large sums, employment disputes, property) get a lawyer in the governing jurisdiction.
- Never sign, accept or send anything on the user's behalf.

## What the startups add that this doesn't
Firm-wide clause libraries, precedent search, matter management, and a lawyer who is accountable.
