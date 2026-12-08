# /evals: a real run

**Input:** this repo's own labelling prompt (`scripts/classify.py`), the one that labels every YC startup, run on Claude Haiku.

**Prompt:** `/evals The thing under test is the labelling PROMPT in target/classify.py ... Keep it to 20 cases.`

**What it did:** wrote 20 cases (10 normal, 5 edge, 5 adversarial) taken partly from real inputs, ran each one, and scored **13/20**. It then re-ran the failures 5 times to separate consistent bugs from noise. It found 3 real problems:
- ids sometimes came back as strings, and the script **silently dropped those rows**;
- unclear one-liners produced null labels that were never retried;
- an input line could inject an extra key into every row of the batch.

**These were fixed** in `scripts/classify.py` and `scripts/cluster.py`, and every startup was relabelled with the fixed prompt.

**Files:** `evals/cases.jsonl` · `evals/results.jsonl` · `evals/report.md` · `evals/run.py` · `reply.md`.
