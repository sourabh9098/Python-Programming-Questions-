## 7 Inverted Right-Angled Triangle Pattern

Print an inverted right angled triangle using star the number of stars decreases in every row while the leading spaces increase

Example : For input 5 the pattern contains 5 rows

- Nested `for` loops
- `range()` function
- Space management
- Decreasing sequence


```
* * * * * 
  * * * * 
    * * * 
      * * 
        * 
```

### Logics

1. **Outer loop:** Controls the number of rows.
2. **First inner loop:** Prints spaces using `range(i)`. Spaces increase in every row.
3. **Second inner loop:** Prints stars using `range(n - i)`. Stars decrease in every row.
4. `print()` moves the cursor to the next line.
