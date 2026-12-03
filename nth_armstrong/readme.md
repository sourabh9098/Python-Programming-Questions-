# First N Armstrong Numbers

## Problem Statement

Write a Python program to find and print the first `N` Armstrong number

An Armstrong number is a number equal to the sum of its digits , where each digit is raised to the power of the total number of digits

**Example:**

153 is an Armstrong number because:

`1³ + 5³ + 3³ = 1 + 125 + 27 = 153`

## Approach

1. Create an `isarm()` function to check whether a number is an Armstrong number
2. Calculate the total number of digits using `len(str(n))`
3. Extract each digit using `% 10`.
4. Raise each digit to the power of the number of digits and add it to `result`.
5. Remove the last digit using `// 10`.
6. If the original number and calculated sum are equal then it is an Armstrong number.


## Example

**Input:**
```text
Enter a number :- 5
```

**Output:**
```text
1
2
3
4
5
```