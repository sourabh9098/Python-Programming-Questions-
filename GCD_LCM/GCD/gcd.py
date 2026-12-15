a = int(input("Enter first number :- "))
b = int(input("Enter second number :- "))

# Find the smaller number
s = min(a , b , abs( a - b ) ) 

# Check all possible common divisors
for i in range(1, s + 1 ):

    # Check whether i divides both numbers
    if a % i == 0  and b % i == 0 :
        gcd = i

# Print the greatest common divisor
print(gcd)