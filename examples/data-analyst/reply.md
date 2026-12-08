ANSWER: Of 1,617 startups, 8.3% are **yes** (134), 59.0% **partly** (954) and 32.7% **no** (529), and the yes share fell from 9.9% in 2024 to 4.4% in 2026.

HOW: I joined `labels.jsonl` to `jobs.jsonl` on id and took the year from the batch name. All rows count toward the overall share; the one startup with no job key (Ekpa, Summer 2026, partly) is left out of the job ranking only.

**Jobs with the most yes+partly startups**

| Job | yes+partly | of which yes | All in job | yes+partly share |
|---|---|---|---|---|
| agent-platform | 120 | 12 | 128 | 93.8% |
| other (catch-all) | 68 | 4 | 102 | 66.7% |
| coding-agents | 51 | 24 | 51 | 100.0% |
| agent-evals | 45 | 3 | 69 | 65.2% |
| procurement-supply | 43 | 0 | 55 | 78.2% |
| ai-infra | 42 | 2 | 113 | 37.2% |
| construction-realestate | 41 | 0 | 51 | 80.4% |
| bookkeeping | 40 | 0 | 43 | 93.0% |
| security-review | 39 | 1 | 44 | 88.6% |
| voice-agent | 34 | 0 | 51 | 66.7% |

If you mean what one person can rebuild outright, rank by **yes** instead: coding-agents (24), app-builder (15), agent-platform (12) and personal-assistant (12).

**By batch year**

| Year | n | yes | partly | no |
|---|---|---|---|---|
| 2024 | 455 | 9.9% | 61.1% | 29.0% |
| 2025 | 503 | 12.1% | 58.8% | 29.0% |
| 2026 | 641 | 4.4% | 57.3% | 38.4% |
| 2027 | 18 (small, n < 30) | 0.0% | 72.2% | 27.8% |

Yes, it differs: 2024 and 2025 look similar, while 2026 has fewer yes and more no. A chi-square test on 2024–2026 gives p = 1.2e-06, so the gap is unlikely to be chance. It does not say why the shares moved.

The two changes have different timing:
- **Yes:** it was already low in Winter 2026 (5.3%) and reached 2.5% in Fall 2026.
- **No:** the rise comes from Summer 2026 (47.3%) and Fall 2026 (44.8%). Winter and Spring 2026 were 28.8% and 25.0%.

CAVEATS:
- **The labels are judgments, not tests.** The files don't show that anyone tried rebuilding these products, or how the labels were made. I read a random 8 per class, with one-liners only. Some "yes" calls look debatable, such as Sentrial ("Datadog for Agent Reliability").
- **The year trend could be partly an artifact.** Newer startups may have different kinds of products or thinner descriptions, or the labelling may have varied. This data can't separate those. Hand-labelling a sample from each year without seeing the batch would help check it.
- **Job counts mostly follow category size.** "other" is a mixed bucket, and I took the job keys as given.
- **Small job groups:** among the yes leaders beyond the four named, tutoring (n=19) and writing-docs (n=14) are under 30.
- **Earlier run:** my saved notes from earlier today show a yes share of 26.6% (2024) and 17.0% (2026). Today's file gives 9.9% and 4.4%. I haven't established why, so check which version of the labels is current before quoting either.

FILES (the chart shows 2024–2026 only):
- `analysis/solo-rebuild-share.py`
- `analysis/solo-rebuild-share.png`
