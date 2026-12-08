# /data-analyst: a real run

**Input:** this repo's own data (`data/labels.jsonl`, `data/jobs.jsonl`).

**Prompt:** `/data-analyst ... (1) what share is yes, partly, no overall; (2) which jobs have the most yes+partly startups; (3) does the share differ by batch year?`

**What it did:** answered all three with a reproducible script and a chart, and ran a chi-square test on the year trend (p = 1.2e-06). Without being asked, it also:
- said the trend shows *that* shares differ, not *why*;
- warned the labels are judgements and could drift by batch;
- found its own notes from an earlier run on older labels and flagged that the numbers didn't match, instead of quietly picking one.

The README's numbers come from `scripts/stats.py`, not from this run.

**Files:** `analysis/solo-rebuild-share.py` · `analysis/solo-rebuild-share.png` · `reply.md`.
