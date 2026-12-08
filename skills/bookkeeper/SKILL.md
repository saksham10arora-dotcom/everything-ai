---
name: bookkeeper
description: Use when the user says "/bookkeeper", "categorize my transactions", "where did my money go", "monthly expenses", "reconcile", "profit and loss", or gives a bank, card or UPI statement export (CSV/XLSX/PDF)
---

# /bookkeeper: categorize, reconcile and summarize a statement

The job 43 YC startups (2024-2026) sell: bookkeeping, reconciliation and monthly finance reports.

## 1. Read the statement
- Load the export. Find date, description, amount (or debit/credit) and balance columns; say which columns you used.
- Check: the running balance matches opening balance + transactions. If it doesn't, list the first row where it breaks. Never "fix" it silently.
- Flag exact duplicates (same date, amount, description).

## 2. Categorize
- Rules file: `books/rules.csv` (`pattern,category`), created on first run, reused after. Apply rules first, then categorize the rest yourself and add a rule for each new merchant so next month is consistent.
- Default categories: Income, Rent, Food, Groceries, Transport, Shopping, Subscriptions, Bills & Utilities, Health, Education, Travel, Transfers, Fees & Interest, Other. Use the user's own categories if they give them.
- Transfers between the user's own accounts are Transfers, never income or expense.
- Anything you are unsure of goes to `Other` with a `?` in the notes column, never a guess.

## 3. Output
Write `books/<YYYY-MM>.csv` (original rows + category + notes) and print:

```
BOOKS  <account>  <period>
in  ₹1,20,000   out  ₹84,300   net  +₹35,700   (balance check: OK)
TOP SPEND
  Rent            30,000   36%
  Food            12,450   15%  ↑ 40% vs last month
  ...
SUBSCRIPTIONS (recurring): Netflix 649, Spotify 119, iCloud 75  = 843/month
CHECK THESE: 3 uncategorized, 1 possible duplicate (12 Mar, 2,499, AMAZON)
```
Use the statement's currency. Compare to last month only if `books/` has it.

## Rules
- Never move money, pay, or log in to a bank. Work only from files the user gives.
- No tax or investment advice. You can say "this looks like a business expense, check with an accountant".

## What the startups add that this doesn't
Live bank feeds, accrual accounting, filing taxes and payroll, and a human accountant who signs off.
