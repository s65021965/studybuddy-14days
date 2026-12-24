# Day 04: Prompt templates and my first chain

**Workflow vs agent:** in a workflow my code fixes the steps in advance, while an agent lets the model decide which step or tool comes next.

## SQL LEFT JOIN

- **Result set**: Returns all rows from the left (first) table and matching rows from the right table; non‑matching right‑table columns are `NULL`.  
- **Key parts**: `LEFT JOIN` → left table (before the join), right table (after the join); `ON` clause defines the matching condition (usually primary‑key ↔ foreign‑key).  
- **When to use**: When you need every record from the primary (left) set regardless of whether related data exists in the secondary (right) table (e.g., list all students with any courses they’ve taken).

## SQL window functions

- **Window functions** compute values over a *window* of rows related to the current row, keeping all rows in the result set (e.g., `AVG(salary) OVER (…)`).  
- **OVER clause** defines the window: `PARTITION BY` groups rows (like `GROUP BY` but without collapsing), `ORDER BY` orders rows within each partition, and optional `ROWS/RANGE` limits the frame (e.g., last 3 rows).  
- **Typical functions & uses**: ranking (`ROW_NUMBER`, `RANK`, `DENSE_RANK`), navigation (`LEAD`, `LAG`), aggregation (`SUM`, `AVG`, `COUNT`), and value retrieval (`FIRST_VALUE`, `LAST_VALUE`) for running totals, moving averages, and peer comparisons.

## SQL CTEs

- **What it is & syntax** – A CTE is a temporary, named result set defined with `WITH cte_name (…) AS ( … )` that can be treated like a regular table inside the same SQL statement.  

- **How it works** – The query inside the CTE runs first, materialising rows in `cte_name`; you then query, join, INSERT, UPDATE or DELETE from it, and the CTE disappears after that statement finishes.  

- **Why use it** – CTEs make complex queries easier to read, let you reuse a sub‑query without duplication, and (when self‑referencing) enable recursive operations such as hierarchy traversal.
