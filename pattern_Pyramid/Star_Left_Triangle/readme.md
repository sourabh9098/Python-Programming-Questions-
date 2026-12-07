## 4. Left Triangle Pattern

**Description:** Print a left aligned triangle using stars  each new row contains one additional star

**Example:** For input `5`  the pattern contains five rows


**Logic:**
- The outer loop controls the number of rows.
- The inner loop prints stars.
- `range(i)` increases the number of stars in every row.
- `print()` moves the cursor to the next line.






## 5. Right-Aligned Triangle Pattern

**Description:** Print a right-aligned triangle using stars. Spaces are printed before the stars to align the pattern to the right.

**Example:** For input `5`, the pattern contains five rows.

**Concepts Used:**
- Nested `for` loops
- Space management
- `range()` function


**Logic:**
- The outer loop controls the rows.
- The first inner loop prints spaces.
- `n - i` decreases the spaces in every row.
- The second inner loop prints stars.
- `i` increases the number of stars in every row.