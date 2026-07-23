
   Transaction Data Assignment — Tasks 1, 2, 5 (SQL)
   Table: transactions(txn_date, user_id, txn_amt, payment_mode,
                        txn_type, txn_id, month, month2)
   Tested on SQLite 3.45 — standard ANSI, runs on Postgres/MySQL 8+ too.
  

 Task 1: 7th highest DEBIT amount through IMPS
SELECT txn_id, user_id, txn_amt
FROM transactions
WHERE payment_mode = 'IMPS' AND txn_type = 'DEBIT'
ORDER BY txn_amt DESC
LIMIT 1 OFFSET 6;

Task 2: Transaction count, category-wise
SELECT payment_mode AS category, COUNT(*) AS num_txns
FROM transactions
GROUP BY payment_mode
ORDER BY num_txns DESC;

 Task 5: Top 10 percentile users by net amount (DEBIT - CREDIT)
WITH user_net AS (
  SELECT user_id,
         SUM(CASE WHEN txn_type='DEBIT'  THEN txn_amt ELSE 0 END) -
         SUM(CASE WHEN txn_type='CREDIT' THEN txn_amt ELSE 0 END) AS net_amount
  FROM transactions
  GROUP BY user_id
),
ranked AS (
  SELECT user_id, net_amount,
         PERCENT_RANK() OVER (ORDER BY net_amount) AS pct_rank
  FROM user_net
)
SELECT user_id, net_amount
FROM ranked
WHERE pct_rank >= 0.9
ORDER BY net_amount DESC;
