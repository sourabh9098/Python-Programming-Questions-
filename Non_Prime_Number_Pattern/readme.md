Non-Prime Number Pattern in Python

```
1
6       4
8       9       10
16     15     14     12
18     20     21     22      24

```




1. Problem Statement

Write a Python program to print non-prime numbers in a pattern

* Odd-numbered rows print numbers from left to right
* Even-numbered rows print numbers in reverse order

EX 
INPUT 5

Output:

```
1
6       4
8       9       10
16     15     14     12
18     20     21     22      24
```

2. Approach

We divide the program into two parts:

1. Create an isprime() function to check whether a number is prime.
2. Use nested loops to print non-prime numbers in a pattern.

We use:

* num to check consecutive numbers.
* i to represent the current row.
* count to count the non-prime numbers in each row.
* temp to store numbers before printing each row.

3. Code Explanation

Step 1: Prime-checking function

The isprime() function checks whether a number is prime.

It returns False for numbers that are not prime and True for prime numbers.

Step 2: Initialize variables

* num = 1: Starts checking numbers from 1.
* temp = "": Stores numbers for the current row.
* count = 0: Tracks how many non-prime numbers have been added to the current row.

Step 3: Outer for loop

for i in range(1, n + 1):

Controls the number of rows.

For example, if n = 5, the pattern contains five rows.

Step 4: Inner while loop

while count < i:

Each row must contain a specific number of non-prime values.

For example:


* Row 1 contains 1 number.
* Row 2 contains 2 numbers.
* Row 3 contains 3 numbers.

Step 5: Check non-prime numbers

if not isprime(num):

The not operator reverses the result of isprime().

Therefore, only non-prime numbers are added to the pattern.

Step 6: Print odd and even rows differently

if i % 2:
    temp += " " + str(num)

For odd rows, numbers are added at the end of the string.

else:
    temp = " " + str(num) + temp

For even rows, numbers are added at the beginning of the string.

This creates the reverse-order pattern in even rows.

Step 7: Move to the next number

num += 1

Checks the next consecutive number