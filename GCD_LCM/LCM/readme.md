LCM (Least Common Multiple) of Two Number

Problem Statement

Write a Python program to find the LCM of two numbers

LCM (Least Common Multiple) is the smallest positive number that is completely divisible by both given numbers

Example:

Enter first number :- 12
Enter second number :- 18

Output:

36

Approach

1. Take two numbers as input
2. Find the larger number using a conditional expression
3. start a counter x from 1
4. Multiply the larger number by x
5. Check whether the result is divisible by both number
6. If both conditions are true, print the result and stop the loop
7. Otherwise, increase x and repeat the process.


x	Multiple (18 × x)	Divisible by 12 and 18?
1	18	No
2	36	Yes

The loop stops when it finds 36

so that the LCM is 36.
