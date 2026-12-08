<p align="center"><a href="https://saksham.digital/everything-ai/"><img src="docs/demo.gif" width="860" alt="The everything-ai site: 1,617 dots, one per YC AI startup, split 8%, 59% and 33%. Clicking Bookkeeping lists the startups selling that job; picking one shows its verdict and the free /bookkeeper skill."></a></p>

# everything-ai

**YC's 1,617 AI startups, taken apart. 2 in 3 sell a workflow your agent can already run.**

Every AI startup YC funded since 2024, sorted by the job it does. The 10 biggest jobs one person can run are here as free skills for Claude Code and Codex, covering the core job of 377 of those startups. Free, MIT, no signup, no API key. They run on your own files.

<p align="center"><a href="https://saksham.digital/everything-ai/"><b>Look up any startup at saksham.digital/everything-ai</b></a></p>

```bash
claude plugin install everything-ai --marketplace saksham10arora-dotcom/everything-ai
```

| You want to | Go to |
|---|---|
| Check a startup you pay for, or are about to | [The website](https://saksham.digital/everything-ai/): type its name or the job |
| The 10 skills | [Install](#install), one line above for Claude Code |
| The data and how it was made | [`data/`](data/) and [How this was made](#how-this-was-made) |

```
1,617 AI startups in YC batches since 2024
  134  (8%)   one person can rebuild it with an AI agent
  954  (59%)  one person can run the core workflow; the product adds integrations, data and support
  529  (33%)  can't be rebuilt this way: hardware, AI infrastructure, biotech, regulated systems
```

For 2 in 3 of them, the workflow itself is something your own agent can already do. What you pay for is everything around it: integrations, data, support and someone accountable.

## The skills

Each skill does the core job a group of startups sells, on your own files, in your own Claude Code or Codex. Each one was run once on a real input before shipping, and that run is in [`examples/`](examples/).

| Skill | The job | YC startups doing it | Tested on | Result |
|---|---|---:|---|---|
| [`/evals`](skills/evals/SKILL.md) | Test and grade an AI prompt or agent | 69 | This repo's own labelling prompt | 13/20; found 3 real bugs, since fixed |
| [`/due-diligence`](skills/due-diligence/SKILL.md) | Sourced memo on a company or market | 54 | The agent-evals market, late 2026 | Memo with 6 acquisitions and funding rounds, every number linked |
| [`/outbound`](skills/outbound/SKILL.md) | Research prospects, draft outreach (never sends) | 48 | Two real YC dev-tool startups | 2 drafts with sourced hooks; 3 other candidates rejected with reasons |
| [`/security-audit`](skills/security-audit/SKILL.md) | Secrets, vulnerable code, CI and agent risks | 44 | A public open-source repo | 5 high, 3 medium, 6 low, each with file:line |
| [`/bookkeeper`](skills/bookkeeper/SKILL.md) | Categorize a statement, reconcile, monthly summary | 43 | Bank statement with a planted duplicate | Caught the duplicate; balance check passed |
| [`/contract-review`](skills/contract-review/SKILL.md) | What you're signing, clause by clause | 35 | Freelance contract with 8 one-sided clauses | Flagged all 8, with counter-asks |
| [`/data-analyst`](skills/data-analyst/SKILL.md) | Answer questions over a CSV or database | 34 | This repo's data | Answer, chart, significance test, caveats |
| [`/reg-watch`](skills/reg-watch/SKILL.md) | Which rules apply, what changed, what to do | 21 | A student's resume app in India | India's DPDP Act mapped by section, with dates |
| [`/tutor`](skills/tutor/SKILL.md) | Lessons and quizzes from your own material | 19 | Bayes' theorem before an exam | Checked what was known first instead of lecturing |
| [`/doc-extract`](skills/doc-extract/SKILL.md) | A folder of PDFs in, one clean table out | 10 | 4 invoices, one with a wrong total | Caught the wrong total |

The bank statement, invoices and contract used in testing are synthetic, built with known problems planted in them so it's checkable whether a skill catches them. Everything else ran on real public material.

## Install

**Claude Code**, as a plugin:

```bash
claude plugin install everything-ai --marketplace saksham10arora-dotcom/everything-ai
```

**Codex**, or Claude Code without plugins:

```bash
git clone https://github.com/saksham10arora-dotcom/everything-ai ~/everything-ai
python3 ~/everything-ai/scripts/install.py
```

The script links every skill into `~/.agents/skills` (Codex) and `~/.claude/skills` (Claude Code). If you already have a skill with the same name, it's skipped and left alone. `python3 ~/everything-ai/scripts/install.py --remove` takes the links out again.

Then in any project, say what you need: `/bookkeeper statement.csv`, `/contract-review offer.pdf`, `/evals my prompt in app.py`. Installed as a plugin, the skills also answer to `/everything-ai:bookkeeper` and so on.

## You already have these

129 of the startups sell coding agents (51), app builders (33), test writing (18), incident debugging (14), codebase explanations (7) and code review (6). Claude Code and Codex already do these, so there are no skills for them here.

## What can't be rebuilt this way

The 529 "no" startups are mostly AI infrastructure, robots and hardware, drug discovery and biology, healthcare and insurance operations tied to regulated systems, government and energy. Their value is in hardware, proprietary data, licences or contracts, and no prompt replaces that.

## How this was made

1. **Data.** Every company in YC's public directory, via the [yc-oss API](https://github.com/yc-oss/api) (6,413 companies). AI startups are batches from 2024 on whose one-liner or tags mention AI, LLMs or agents: 1,617.
2. **Labels.** Claude Haiku labelled each startup with the job it does, its customer, and whether one person could rebuild the core workflow ([`scripts/classify.py`](scripts/classify.py)). The labelling prompt was itself tested with `/evals` before the final run. It scored 13/20 on the first version, three bugs were fixed, and then everything was relabelled with the fixed prompt.
3. **Jobs.** A second pass mapped each startup to one of 52 jobs ([`scripts/cluster.py`](scripts/cluster.py)).
4. **Skills.** The 10 biggest jobs that one person can actually run became skills. Each was run once, headless, on a real input.

Reproduce the numbers above with `python3 scripts/stats.py`. Everything it reads is in [`data/`](data/). The website in [`docs/`](docs/) is built from the same files with `python3 scripts/site_data.py`.

## Limits

- **The labels are model judgements, not tests.** Nobody rebuilt 1,617 products. "Partly" is a broad middle, and some calls are debatable. The full labels are in `data/labels.jsonl` to check.
- **One run per skill is a demo, not a benchmark.**
- **These are personal-use versions.** They don't replace a company's integrations, scale, support or accountability.
- **Not legal, financial or tax advice.** `/contract-review`, `/reg-watch`, `/bookkeeper` and `/due-diligence` say so, and say when to ask a professional.
- **Company names and one-liners in `data/` belong to those companies.** They come from YC's public directory.

## Next

The next jobs with the most startups that one person can run: video editing, a personal assistant, recruiting, support replies, SEO, social content, meeting notes, inbox triage and procurement quote comparison. Open an issue to vote for one, or send a skill (see [`skills/evals/SKILL.md`](skills/evals/SKILL.md) for the shape: a job, steps, an exact output format, rules, and what the startups add that the skill doesn't).

## License

MIT for the code and skills. See [LICENSE](LICENSE).
