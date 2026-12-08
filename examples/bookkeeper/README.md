# /bookkeeper: a real run

**Input:** `statement_nov_2026.csv`, a synthetic November bank statement (37 rows, INR). It was generated with one planted problem: a duplicated Swiggy charge.

**Prompt:** `/bookkeeper statement_nov_2026.csv is my November bank statement export (INR). Categorize it and give me the month summary.`

**What it did:** categorized every row, checked the running balance (OK), kept the ₹10,000 transfer to the user's own account out of spending, found the 3 subscriptions, and **caught the planted duplicate** (16 Nov, ₹2,302.47, SWIGGY). It put Amazon Pay and the ATM withdrawal in `Other` instead of guessing.

**Files:** `books/2026-11.csv` (rows + category + notes) · `books/rules.csv` (reused next month) · `reply.md` (the full answer).
