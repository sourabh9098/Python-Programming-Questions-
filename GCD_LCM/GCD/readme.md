Write a Python program to find the GCD of two numbers

GCD (Greatest Common Divisor) is the largest positive number that divides both given numbers without leaving a remainder

EX- Input:

a = 12
b = 124

Output:- 4

Approach

1. Take two numbers
2. Find the smaller number using min()
3. Run a for loop from 1 to the smaller number
4. Check whether both numbers are divisible by the current number.
5. If both are divisible update the gcd variable
6. After the loop finishes print the GCD

Example Dry Run

a = 12
b = 124

Divisor	12 % Divisor	124 % Divisor
1	0	0
2	0	0
4	0	0

The common divisors are 1, 2, and 4
And the largest common divisor is 4