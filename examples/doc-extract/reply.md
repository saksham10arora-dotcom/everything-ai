I put the four invoices into `extract/invoices.csv`, one row each, with the column list in `extract/schema.json`. One invoice fails the arithmetic check.

```
EXTRACTED  4 documents → 4 rows   fields: 8
complete 4 · missing fields 0 · failed checks 1
CHECK THESE
- invoice_4.pdf p1 (Bluefin Logistics, BL-55821): total 22,004.00 ≠ subtotal 19,200.00 + tax 2,304.00 = 21,504.00 (500.00 over)
```

**Invoice BL-55821:** the page really does print 22,004.00, so this isn't an extraction error. It shows no line for freight surcharge, fees or anything else that would explain the extra 500.00. Ask Bluefin for a corrected invoice or an explanation before paying. The CSV keeps the total as printed and records the mismatch in the `check` column.

**Checks run:** for each invoice I checked quantity × price, line items against subtotal, tax rate against tax amount, and subtotal + tax against total. Everything else passed. I also re-read all four rows against images of the original pages, and they match.

**Before you use the CSV**
- **Columns:** you didn't give a list, so I used vendor, invoice_no, date, due_date, currency, subtotal, tax and total, plus `check`, `notes`, `source_file` and `page`. I left out line items and the bill-to address.
- **Currencies:** Northwind is in USD and the other three are in INR, so don't sum the `total` column as it stands.
- **Due dates:** all four have passed (the latest was 2026-11-18). The invoices don't show whether they've been paid, so check that.

The source PDFs weren't changed.
