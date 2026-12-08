---
name: data-analyst
description: Use when the user says "/data-analyst", "analyze this csv", "ask my data", "what does this data say", "make a chart of", or gives a CSV, Excel, JSON, Parquet or SQLite file and asks a question about it
---

# /data-analyst: ask a question, get an answer you can check

The job 34 YC startups (2024-2026) sell: answer questions over data with charts and SQL.

## 1. Look before answering
Load the file with pandas (or sqlite3). Print: rows, columns, dtypes, nulls per column, 3 sample rows. Say anything odd (duplicate ids, dates stored as text, a column that is 40% empty) before analysing.

## 2. Answer
- Write the analysis as a script in `analysis/<short-question>.py` that reads the original file and prints the answer. Never edit the user's data file.
- Run it. The numbers in your answer must come from the script's output, copied, not recomputed in your head.
- If a chart helps, save a PNG next to the script (matplotlib, one message per chart, labelled axes, a title that states the finding).

## 3. Reply format
```
ANSWER: <one sentence with the number>
HOW: <2-3 lines: filters, grouping, what was excluded and why>
CAVEATS: <sample size, missing data, anything that could flip the answer>
FILES: analysis/<name>.py, analysis/<name>.png
```

## Rules
- Correlation is reported as correlation. Never say "causes" without an experiment.
- Small groups (n < 30) are flagged next to the number.
- If the question cannot be answered from this data, say which column or source would be needed.

## What the startups add that this doesn't
Live connections to company warehouses, shared dashboards and semantic layers across a team.
