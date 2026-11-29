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



# print prime numbers from 1 to n 

n = int(input("Enter a number :- "))
count = 0
val = 1

# Continue until we find n prime numbers
while count < n :
    # Check the current number is prime or not ?
    if isprime(val) :
        # Increase the count when we found prime number
        count+=1
        print("Prime Number :- " , val)
    # go to check next number
    val+=1 