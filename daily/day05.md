# Day 05: Structured output

Topic: SQL window functions

## Flashcards

- **What clause defines the set of rows a window function operates over?** The OVER clause.
- **How do you specify the ordering of rows within a window?** Using ORDER BY inside the OVER clause.
- **Which keyword creates a moving frame that includes rows between the current row and a preceding/following offset?** ROWS BETWEEN ... AND ...
- **Name a window function that returns the cumulative total up to the current row.** SUM() used as a window function.
- **What is the difference between ROWS and RANGE in a window frame definition?** ROWS counts physical rows, RANGE groups rows with equal ORDER BY values.

## Quiz

1. What does the ROW_NUMBER() window function return for each row within its partition? (Answer: A sequential integer starting at 1 for the first row in the defined order)
2. Which keyword introduces the window specification (including PARTITION BY, ORDER BY, and frame clauses) for a window function? (Answer: OVER)
3. How does DENSE_RANK() differ from RANK() when handling ties? (Answer: DENSE_RANK does not leave gaps in the ranking sequence after ties, while RANK does)

My score: 1/3
