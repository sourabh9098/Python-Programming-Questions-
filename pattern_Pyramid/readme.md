# Pattern Programming in Python

This repository contains three Python pattern printing programs using nested loops and conditional statements

## 1. Chess Board Pattern

**Description:** Print an 8 × 8 chessboard using alternating black and white square emojis

**Concepts Used:**
- Nested `for` loops
- `if-else` conditions
- Modulus operator (`%`)

###  example

```text
⬜⬛⬜⬛⬜⬛⬜⬛
⬛⬜⬛⬜⬛⬜⬛⬜
⬜⬛⬜⬛⬜⬛⬜⬛
⬛⬜⬛⬜⬜⬛⬜⬛
⬜⬛⬜⬛⬜⬛⬜⬛
⬛⬜⬛⬜⬛⬜⬛⬜
⬜⬛⬜⬛⬜⬛⬜⬛
⬛⬜⬛⬜⬛⬜⬛⬜
```

## 2. Hollow Square / Box with X Pattern

**Description:** Print a hollow square with two diagonal lines forming an X inside the square

**Example:** For input `9`, the program prints a 9 × 9 pattern.

**Concepts Used:**
- Nested `for` loops
- `if` conditions
- Boundary checking
- Diagonal conditions


```text
* * * * * * * * *
* *           * *
*   *       *   *
*     *   *     *
*       *       *
*     *   *     *
*   *       *   *
* *           * *
* * * * * * * * *
```

**Logic:**
- `i == 1` or `i == n`: Prints the top and bottom boundaries.
- `j == 1` or `j == n`: Prints the left and right boundaries.
- `i == j`: Prints the main diagonal.
- `i == n - j + 1`: Prints the opposite diagonal.


## 3 Star Pyramid Pattern

**Description:** Print a centered pyramid using star . Each row contains an increasing number of star

**Concepts Used:**
- Nested `for` loops
- Range function
- Space management
- Arithmetic expressions

### Output (Input: 5)

```text
            *  
         *  *  *  
      *  *  *  *  *  
   *  *  *  *  *  *  *  
*  *  *  *  *  *  *  *  *
```

**Logic:**
- The first loop prints leading spaces to center the pyramid.
- The second loop prints stars.
- `(i * 2) - 1` generates an odd number of stars in each row: 1, 3, 5, 7, 9.