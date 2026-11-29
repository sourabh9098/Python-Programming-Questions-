#  Print First N Prime Numbers

## 1. Problem Statement

WAP to print the first n prime numbers

A prime number is a number greater than 1 and that is divisible only by 1 and itself

**Example:**

Number is - 5

Output:

2
3
5
7
11


## 2 Approach

We use two parts to solve this problem:

1. Create an `isprime()` function to check whether a number is prime
2. Use a `while` loop to find and print the first `n` prime number 

I am use 
- `count` to track how many prime numbers i got
- `val` Stand for valud , it is used to check numbers one by one