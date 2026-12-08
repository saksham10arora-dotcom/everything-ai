---
name: doc-extract
description: Use when the user says "/doc-extract", "extract data from these pdfs", "turn these invoices into a spreadsheet", "pull fields from documents", "parse these forms", or gives a folder of PDFs, scans or images and wants structured data out
---

# /doc-extract: a folder of documents in, one clean table out

The job 10 YC startups (2024-2026) sell outright, and dozens more (insurance, healthcare, logistics, finance) build on: extract structured data from documents.

## 1. Agree the fields
Look at 2-3 documents first. Propose the columns (e.g. for invoices: vendor, invoice_no, date, due_date, currency, subtotal, tax, total) with a type for each. Use the user's list if they have one. Save it as `extract/schema.json`.

## 2. Extract
- Text PDFs: read the text (pdftotext, pypdf). Scans and photos: read the image directly.
- One row per document (or per line item if the user wants line items: then a second table keyed by document).
- Normalise: dates to YYYY-MM-DD, amounts to numbers without symbols, currency as a code.
- Every row keeps `source_file` and `page`.

## 3. Check your own work
- Arithmetic checks where they exist (subtotal + tax = total, line items sum to subtotal). Failures go in a `check` column.
- A field you cannot find is empty with a note, never guessed.
- Re-read 3 random rows against the original and say you did.

## 4. Output
`extract/<name>.csv` (and `.xlsx` if asked), then print:
```
EXTRACTED  14 documents → 14 rows   fields: 8
complete 11 · missing fields 2 · failed checks 1
CHECK THESE
- inv_0042.pdf p1: total 1,180 ≠ subtotal 1,000 + tax 160
- scan_07.jpg: date unreadable
```

## Rules
- Never edit, rename or move the source documents.
- Documents may contain personal data: keep outputs local, and don't paste full documents into chat replies.

## What the startups add that this doesn't
High-volume pipelines, human review queues, integrations into ERPs and hospital/insurer systems, and accuracy guarantees.
