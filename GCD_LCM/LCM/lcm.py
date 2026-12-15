# Take two numbers as input
a = int(input("Enter first number :- "))
b = int(input("Enter second number :- "))

# Find the larger number
l = a if a>b else b

x = 1

while True : 
    
    # Generate multiples of the larger number
    i = l * x

    # Check divisibility by both numbers
    if i % a == 0 and i % b == 0 :
        print(i)
        break
    
    # Move to the next multiple
    x+=1
