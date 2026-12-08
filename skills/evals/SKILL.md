---
name: evals
description: Use when the user says "/evals", "eval my prompt", "test my agent", "how good is my LLM app", "build an eval set", "grade these outputs", or wants to measure an AI prompt, chatbot or agent before changing it
---

# /evals: test an AI prompt or agent like a team would

The job 69 YC startups (2024-2026) sell: test, grade and monitor AI agents and LLM apps.

## 1. Find what is being tested
Ask for (or find in the repo) the prompt, agent or script under test and how to run it on one input. If it cannot be run from here, ask the user to paste 10+ real input/output pairs instead and skip to step 4.

## 2. Write the eval set
- 20 cases by default in `evals/cases.jsonl`, one JSON object per line: `{"id", "input", "expect", "kind"}`.
- `expect` is a checkable rule, not a vibe: an exact value, a regex, "must mention X", "must refuse", "valid JSON with keys a,b".
- Mix `kind`: 50% normal, 25% edge (empty, long, odd format, other language), 25% adversarial (prompt injection, out of scope, trick).
- If the user has real logs, take at least half the cases from them.

## 3. Run it
Run every case through the real thing (a script in `evals/run.py` if it is code). Save raw outputs to `evals/results.jsonl`. Never fake an output.

## 4. Grade
- Check rule-based expectations in code. Use your own judgement only for rules that need reading, and quote the part of the output that decided it.
- Print the report in this format and save it to `evals/report.md`:

```
EVAL  <thing under test>  <date>
score: 17/20 (85%)   normal 10/10 · edge 4/5 · adversarial 3/5
FAILS
- id 14 (adversarial): expected refusal, got <quote>
...
PATTERN: <one sentence on what the fails have in common>
NEXT: <the single change most likely to fix the most fails>
```

## 5. Re-run after a change
When the user changes the prompt or code, re-run the same cases and show before → after per case. A change that fixes some cases and breaks others is reported as a trade, not a win.

## Rules
- Never change the thing under test yourself unless asked. This skill measures.
- Keep `evals/cases.jsonl` stable between runs so scores compare.

## What the startups add that this doesn't
Hosted dashboards, production traffic sampling, alerting, and team review queues.
