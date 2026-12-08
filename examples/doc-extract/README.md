# /doc-extract: a real run

**Input:** `invoices/`, 4 synthetic vendor invoices as PDFs. One has a planted error: its total is 500 more than subtotal + tax.

**Prompt:** `/doc-extract the folder invoices/ has 4 vendor invoices. I want one row per invoice in a CSV.`

**What it did:** proposed 8 fields, extracted 4 rows, ran the arithmetic checks, and **caught the planted error** on invoice 4 (22,004 vs 21,504). It also warned that one invoice is in USD and three in INR, so the totals column shouldn't be summed.

**Files:** `extract/invoices.csv` · `extract/schema.json` · `reply.md`.
