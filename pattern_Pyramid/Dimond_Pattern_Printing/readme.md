## 6 Diamond Star Pattern

**Description:** Print a diamond star pattern using *  the pattern consists of two parts : an upper pyramid and an lower pyramid

**Example:** For input 3 the pattern contains 5 rows

**Concepts Used:**
- Nested `for` loops
- `range()` function
- Space management
- Pattern symmetry


### example for input - 3

```text
  * 
 * * 
* * * 
 * * 
  * 
```

### Logic

**1. Upper Half:**
- The outer loop runs from `1` to `n`.
- Spaces decrease in every row using `n - i`.
- Stars increase in every row using `i`.

**2. Lower Half:**
- The outer loop runs from `1` to `n - 1`.
- Spaces increase in every row using `i`.
- Stars decrease in every row using `n - i`.