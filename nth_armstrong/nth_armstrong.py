# Function to check whether a number is an Armstrong number
def isarm(n):

    # Calculate the total number of digits
    length = len(str(n))
    temp , res = n , 0

    # Extract each digit and calculate its power
    while temp:
        last = temp%10
        res += (last**length)
        temp//=10

    # Compare the calculated sum with the original number
    return n == res

count , x , res = 0 , 1 , 0

# Get the number to print Armstrong numbers
n = int(input("Enter a number :- "))

# Find the first N Armstrong numbers
while count < n:
    if isarm(x):
        count+=1
        print(x)
    x+=1

# Printing Nth armstrong number
print(f"{n}Th Armstrong :- {x-1}")