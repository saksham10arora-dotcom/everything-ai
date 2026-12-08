Using the bookkeeper skill: I categorized all 37 rows. I used the `Date`, `Description`, `Debit`, `Credit` and `Balance` columns.

```
BOOKS  (account not named in export)  Nov 2026 (3–30 Nov)
in  ₹85,000   out  ₹71,854   net  +₹13,146   (balance check: OK)
own-account transfer  ₹10,000 (to your SBI, not counted as spend)
balance  ₹42,000.00 opening (worked back from row 1) → ₹45,146.40 closing

TOP SPEND
  Rent                22,000   31%
  Food                21,786   30%
  Groceries            8,126   11%
  Transport            6,471    9%
  Other (unsure)       4,157    6%
  Education            3,999    6%
  Bills & Utilities    2,439    3%
  Health               1,175    2%
  Travel                 857    1%
  Subscriptions          843    1%

SUBSCRIPTIONS: Netflix 649, Spotify 119, iCloud 75  = 843/month
CHECK THESE: 4 uncategorized, 1 possible duplicate (16 Nov, ₹2,302.47, SWIGGY)
```

**Check these**
- **Possible double charge:** there are two identical Swiggy debits of ₹2,302.47 on 16 Nov, and the running balance drops both times. Look in your Swiggy order history. If there was only one order, raise it with Swiggy or your bank. I've counted both; without the second, Food would be ₹19,483.
- **Amazon Pay, 3 payments, ₹2,157.25** (5, 9 and 12 Nov): the statement doesn't say what they paid for, so they're in `Other`.
- **ATM withdrawal, ₹2,000** (27 Nov): I don't know what the cash was used for, so it's in `Other` too.

**Worth noticing:** Swiggy (7 debits, ₹12,790) and Zomato (5 debits, ₹8,996) together come to almost as much as your rent.

**Limits**
- The balance check shows the rows are consistent with each other. The export has no separate opening or closing balance line, so it can't show that nothing is missing from the start or end of the month.
- There's no October file in `books/`, so there's no month-on-month comparison.
- The three subscriptions are identified by merchant name, as one month can't show that they recur. Coursera (₹3,999) is under Education; if it renews monthly, it belongs on that list too.

**Files saved**
- `books/2026-11.csv`: your original rows plus category and notes.
- `books/rules.csv`: merchant rules to reuse next month. I left out Amazon Pay and ATM so they get flagged again.

If you tell me what the Amazon Pay and cash payments were for, I can recategorize them.
