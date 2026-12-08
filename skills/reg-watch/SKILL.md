---
name: reg-watch
description: Use when the user says "/reg-watch", "what regulations apply to", "is this legal", "compliance check", "track this law", "what changed in the rules for", or asks whether a product, app or business plan meets a law or regulator's rules
---

# /reg-watch: which rules apply, what changed, what to do

The job 21 YC startups (2024-2026) sell: track regulation and compliance risk.

## 1. Describe the thing
In 3 lines: what the product or plan does, where it operates (countries/states), what data it touches (personal, health, financial, children's), and how it makes money. Ask for anything missing that changes the answer.

## 2. Find the rules (web)
List the laws, regulations and regulator guidance that plausibly apply. For each: official name, the official source link (government or regulator site first), status (in force / passed, not yet in force / draft), and dates. Then search for changes in the last 12 months (amendments, new rules, enforcement actions, fines on similar companies).

## 3. Map rules to the plan
For each rule: what it requires that touches this plan, whether the plan currently meets it (yes / no / unclear), and the cheapest way to comply.

## 4. Output
Save to `compliance/<topic>-<date>.md` and print:
```
REG WATCH  <topic>  <date>  jurisdictions: ...
MUST DO
- <rule> (<status>, source): <requirement> → <action>
SHOULD DO
- ...
WATCH (drafts / coming into force)
- <rule>: expected <date>, would require ...
RECENT ENFORCEMENT ON SIMILAR COMPANIES
- ...
```
Re-running later: compare to the last saved file and lead with what changed.

## Rules
- Official sources beat blogs. A claim from a blog alone is marked unverified.
- Always give dates; regulations change.
- Not legal advice. Say when a question needs a lawyer or the regulator's own guidance.

## What the startups add that this doesn't
Continuous monitoring across hundreds of sources, audit evidence collection, and certifications (SOC 2, ISO) workflows.
