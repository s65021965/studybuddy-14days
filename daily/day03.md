# Day 03: Model comparison

| Model | Prompt | Time (s) | Score (1-5) |
|---|---|---|---|
| openai/gpt-oss-120b | P1 | 4.45 | _ |
| openai/gpt-oss-120b | P2 | 0.92 | _ |
| openai/gpt-oss-120b | P3 | 1.92 | _ |
| openai/gpt-oss-20b | P1 | 0.96 | _ |
| openai/gpt-oss-20b | P2 | 1.15 | _ |
| openai/gpt-oss-20b | P3 | 3.33 | _ |
| llama3.2:3b | P1 | failed | _ |
| llama3.2:3b | P2 | failed | _ |
| llama3.2:3b | P3 | failed | _ |

## Prompts

- P1: Explain a SQL LEFT JOIN to a beginner in under 80 words.
- P2: Orders: 500 and 300. Order 1 has 2 items, order 2 has 1. After joining orders to items, what does SUM(order amount) return, and why?
- P3: Write a SQL query for each user's 3rd transaction from transactions(user_id, spend, transaction_date).

## Answers

### openai/gpt-oss-120b - P1

Imagine two tables: A (left) and B (right). A LEFT JOIN B returns every row from A, and adds matching rows from B when they exist. If no match is found, B’s columns show NULL. It’s like keeping all A records and attaching B info where possible, without dropping any A rows.

### openai/gpt-oss-120b - P2

**Result:** `SUM(order_amount)` will return **1300**.

**Why?**

When you join the **Orders** table to the **Items** table, each order row is duplicated once for every item that belongs to that order.  

| order_id | order_amount | item_id |
|----------|--------------|---------|
| 1        | 500          | A       |
| 1        | 500          | B       |
| 2        | 300          | C       |

- **Order 1** has **2** items, so its amount (500) appears **twice** in the result set.  
- **Order 2** has **1** item, so its amount (300) appears **once**.

When you then apply `SUM(order_amount)` over this joined result, the amounts are added exactly as they appear:

```
500 + 500 + 300 = 1300
```

Thus the sum is inflated because the join “multiplies” the order rows by the number of related items. To get the true total order value (800) you would need to aggregate **before** the join, use `DISTINCT`, or sum a column from the orders table directly (e.g., `SUM(DISTINCT order_amount)` if each order amount is unique).

### openai/gpt-oss-120b - P3

**Goal** – Return, for every user, the *third* transaction (by chronological order) from the table  

```sql
transactions (
    user_id          INT,
    spend            NUMERIC,
    transaction_date DATE   -- or TIMESTAMP
)
```

The most portable way is to use a window function (`ROW_NUMBER`) to rank each user’s transactions, then keep only the row with rank = 3.

---

## 1️⃣ Basic query (works in PostgreSQL, SQL Server, Oracle, MySQL 8+, Snowflake, Redshift, …)

```sql
SELECT
    user_id,
    spend,
    transaction_date
FROM (
    SELECT
        user_id,
        spend,
        transaction_date,
        ROW_NUMBER() OVER (
            PARTITION BY user_id               -- start ranking anew for each user
            ORDER BY transaction_date ASC      -- earliest → latest
        ) AS rn
    FROM transactions
) t
WHERE rn = 3;          -- keep only the 3rd transaction per user
```

**What it does**

| Step | Explanation |
|------|-------------|
| `PARTITION BY user_id` | Creates an independent “window” for each user. |
| `ORDER BY transaction_date ASC` | Orders the rows inside each window from the oldest to the newest transaction. |
| `ROW_NUMBER()` | Assigns 1, 2, 3,… to the rows in that order. |
| Outer `WHERE rn = 3` | Filters to the third row only. |

If you need the *third most recent* transaction, just flip the ordering:

```sql
ORDER BY transaction_date DESC
```

---

## 2️⃣ Variations & Edge‑Cases

### a) Ties on `transaction_date`
If two transactions share the exact same timestamp and you want a deterministic tie‑breaker, add a unique column (e.g., `transaction_id`) to the `ORDER BY` clause:

```sql
ORDER BY transaction_date ASC, transaction_id ASC
```

### b) Return **NULL** when a user has fewer than 3 transactions
If you’d rather see every user listed (with `NULL` for missing data), you can join the ranked sub‑query back to a distinct list of users:

```sql
WITH ranked AS (
    SELECT
        user_id,
        spend,
        transaction_date,
        ROW_NUMBER() OVER (
            PARTITION BY user_id
            ORDER BY transaction_date ASC
        ) AS rn
    FROM transactions
)
SELECT
    u.user_id,
    r.spend,
    r.transaction_date
FROM (SELECT DISTINCT user_id FROM transactions) u
LEFT JOIN ranked r
       ON u.user_id = r.user_id
      AND r.rn = 3;
```

### c) Using `DENSE_RANK` instead of `ROW_NUMBER`
If you want the *third distinct transaction date* (i.e., skip duplicate dates), replace `ROW_NUMBER` with `DENSE_RANK`:

```sql
DENSE_RANK() OVER (PARTITION BY user_id ORDER BY transaction_date ASC) AS dr
...
WHERE dr = 3
```

### d) MySQL 5.x (no window functions)
For older MySQL versions you can emulate the ranking with a correlated sub‑query:

```sql
SELECT t1.user_id, t1.spend, t1.transaction_date
FROM transactions t1
WHERE (
        SELECT COUNT(*)
        FROM transactions t2
        WHERE t2.user_id = t1.user_id
          AND t2.transaction_date < t1.transaction_date
    ) = 2               -- exactly two earlier transactions → this is the 3rd
;
```

> **Performance note** – The correlated‑subquery approach can be slow on large tables. If you’re on MySQL 5.x, consider adding an index on `(user_id, transaction_date)` or upgrading to a version that supports window functions.

---

## 3️⃣ Full‑featured example (PostgreSQL)

```sql
-- Sample data
CREATE TABLE transactions (
    user_id          INT,
    spend            NUMERIC(10,2),
    transaction_date TIMESTAMP,
    transaction_id   SERIAL PRIMARY KEY   -- optional, just for tie‑breakers
);

-- Query: third transaction per user (chronological)
SELECT
    user_id,
    spend,
    transaction_date,
    transaction_id          -- optional, shows the underlying row
FROM (
    SELECT
        user_id,
        spend,
        transaction_date,
        transaction_id,
        ROW_NUMBER() OVER (
            PARTITION BY user_id
            ORDER BY transaction_date ASC, transaction_id ASC
        ) AS rn
    FROM transactions
) AS ranked
WHERE rn = 3
ORDER BY user_id;
```

---

### TL;DR

```sql
SELECT user_id, spend, transaction_date
FROM (
    SELECT *,
           ROW_NUMBER() OVER (PARTITION BY user_id
                              ORDER BY transaction_date) AS rn
    FROM transactions
) t
WHERE rn = 3;
```

That single statement gives you **each user’s third transaction** (by date). Adjust the `ORDER BY` direction or add extra columns to suit your exact business rule. Happy querying!

### openai/gpt-oss-20b - P1

A LEFT JOIN returns every row from the left table and any matching rows from the right table. If a left row has no match, the right‑table columns are NULL.  
Example:  

```sql
SELECT a.id, b.name
FROM a
LEFT JOIN b ON a.id = b.a_id;
```


### openai/gpt-oss-20b - P2

**Answer:**  
`SUM(order_amount)` will return **1,300**.

**Why?**  
When you join the `orders` table to the `items` table, each order row is duplicated for every item it contains:

| order_id | order_amount | item_id |
|----------|--------------|---------|
| 1        | 500          | A       |
| 1        | 500          | B       |
| 2        | 300          | C       |

Now, if you simply run:

```sql
SELECT SUM(order_amount) FROM orders
JOIN items USING (order_id);
```

the `order_amount` column is summed **for every row in the result set**.  
So the calculation is:

- Order 1 appears twice → 500 + 500  
- Order 2 appears once  → 300  

Total = 500 + 500 + 300 = **1,300**.

The sum is inflated because the join replicates the order amount for each item. To get the true total of distinct orders you would need to aggregate first (e.g., `SUM(DISTINCT order_amount)` or `SUM(order_amount) GROUP BY order_id` and then sum those results).

### openai/gpt-oss-20b - P3



### llama3.2:3b - P1

ERROR: [WinError 10061] No connection could be made because the target machine actively refused it

### llama3.2:3b - P2

ERROR: [WinError 10061] No connection could be made because the target machine actively refused it

### llama3.2:3b - P3

ERROR: [WinError 10061] No connection could be made because the target machine actively refused it
