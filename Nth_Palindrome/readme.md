# Print First N Palindrome Numbers

## 1 Problem Statement

Write a Python program to print the first `n` palindrome numbers

A palindrome number is a number that remains the same when its order of digits are reversed

**Example:**

Input:
```text
5
```

Output:
```text
1
2
3
4
5
```

## 2. Approach

We use two parts to solve this problem:

1. Create an `ispalindrome()` function to check whether a number is a palindrome.
2. Use a `while` loop to find and print the first `n` palindrome numbers

We use:
- `count` to track how many palindrome numbers have been found.
- `x` to check numbers one by one.




## 3 Example Dry Run

Input:

```python
num = 5
```

The program checks numbers one by one and prints the first five palindrome numbers.

| Number | Palindrome? | Count |
|---:|---|---:|
| 1 | Yes | 1 |
| 2 | Yes | 2 |
| 3 | Yes | 3 |
| 4 | Yes | 4 |
| 5 | Yes | 5 |

Output:

```text
1
2
3
4
5
```