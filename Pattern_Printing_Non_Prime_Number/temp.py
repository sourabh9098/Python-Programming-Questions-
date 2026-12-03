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
for i in range(1 , n+1):
    temp = ""
    count  = 0
    while count< i :
        if not (isprime(num)) :
            count += 1
            if i%2:
                temp += " " + str(num)
            else:
                temp = " " + str(num) + temp
        num+=1
    print( temp )
