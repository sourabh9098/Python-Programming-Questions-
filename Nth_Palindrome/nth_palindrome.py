# Check whether a number is a palindrome ?
def ispalindrome(n):
    return str(n) == str(n)[::-1]

num = int(input("Enter a number :- "))
count = 0
x = 1
while count < num:
    if ispalindrome(x):
        count+=1
        # Print the first n palindrome numbers
        print(x)
    x+=1
# Nth Palindrome 
print(x-1)