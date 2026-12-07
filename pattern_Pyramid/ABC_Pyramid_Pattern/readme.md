## 5. Alphabet Palindrome Pyramid Pattern

**Description:** Print a centered alphabet pyramid where each row contains alphabets in increasing order followed by decreasing order

For example the first row contains A the second contains ABA  and the third contains ABCBA

**Concepts Used:**
- Nested `for` loops
- `range()` function
- `chr()` function
- ASCII values
- Space management

Example for input - 5
```
    A
   ABA
  ABCBA
 ABCDCBA
ABCDEDCBA
```

### Logic

1. **Outer loop:** Controls the number of row
2. **First inner loop:** Print spaces to center the pyramid
3. **Second inner loop:** Print alphabets in increasing order using chr(65 + k)
4. **Third inner loop:** Print alphabets in decreasing order
5. print() moves the cursor to the next row

### Important Concept: `chr()` Function

The `chr()` function converts an ASCII value into its character

For example ;- 

| Expression | Output |
|---|---|
| `chr(65)` | A |
| `chr(66)` | B |
| `chr(67)` | C |
| `chr(68)` | D |
| `chr(69)` | E |

**Example:** For row 4:

- Increasing: `ABCD`
- Decreasing: `CBA`
- Final output: `ABCDCBA`