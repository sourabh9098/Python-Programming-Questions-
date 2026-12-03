# EX 
# INPUT - 5

# Output:

# 1
# 6       4
# 8       9     10
# 16     15     14     12
# 18     20     21     22      24


def isprime(num ):
    # Numbers less than or equal to 1 are not prime
    if num <= 1:
        return False
    #Check the number is divisible by any number from 2 to num//2
    for i in range(2, (num // 2 )+1 ):
        # If it divisible , then it is not prime number
        if num % i == 0:
            return False
    # If no divisor is found, number is prime
    return True

n = int(input("Enrer a number :- "))

num = 1

# Outer loop controls the number of rows
for i in range(1 , n+1):
    temp = ""
    count  = 0

    # Continue until the required non-prime numbers are found
    while count< i :
        if not (isprime(num)) :
            count += 1
            # Odd rows: Add numbers at the end
            if i%2:
                temp += " " + str(num)
            # Even rows: Add numbers at the beginning
            else:
                temp = " " + str(num) + temp
        num+=1
    # Print the completed row
    print( temp )
