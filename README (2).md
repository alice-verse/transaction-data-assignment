# Transaction Data Assignment

**Alice Singhal** — B.Tech CSE, Institute of Information Technology & Management (IITM), Delhi
[LinkedIn](https://linkedin.com/in/alicesinghal)

SQL + Python solution for a 5-part transaction-analysis assignment on a bank
transaction dataset (Jan–Jul 2020, 501 transactions, 10 users, 5 payment
rails). Full write-up with reasoning and insights is in the accompanying
report; this repo holds the runnable code behind it.

## My 4-step framework

1. **Extract & validate** — the source file was a scanned/exported PDF
   table, not a clean CSV. Parsed it with `pdfplumber`, reassembled all
   pages, and validated row counts, duplicate IDs, and value ranges before
   trusting a single number.
2. **Load into a queryable store** — pushed the cleaned data into SQLite so
   every SQL answer is a real, executed query against real data, not a
   hand-computed guess.
3. **Query & analyze** — SQL for the lookup/aggregation questions
   (`assignment.sql`), Pandas + Seaborn for the statistical and cohort
   questions (`analysis.py`) — using the right tool for each type of
   question rather than forcing everything into one.
4. **Sanity-check with a second method** — cross-checked the SQL cohort
   query against an independent Pandas `groupby` implementation; both
   produce identical results, which is included as a check in the code
   rather than assumed.

## Files

| File | Contains |
|---|---|
| `assignment.sql` | Task 1 (7th highest IMPS debit), Task 2 (txn count by category), Task 5 (top-decile users by net amount) |
| `analysis.py` | Task 3 (bell curve, box plot, statistical summary), Task 4 (monthly cohort of active debit users) |
| `transactions_clean.csv` | Cleaned dataset used by both scripts |

## Run it

```bash
pip install pandas numpy scipy seaborn matplotlib
python analysis.py          # Task 3 & 4 — prints stats, saves charts
sqlite3 bank.db < assignment.sql   # Task 1, 2, 5 (or load into any SQL engine)
```
