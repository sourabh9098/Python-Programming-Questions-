def ispalindrome(n):
    return str(n) == str(n)[::-1]

num = int(input("Enter a number :- "))
count = 0
x = 1
while count < num:
    if ispalindrome(x):
        count+=1
        print(x)
    x+=1
print(x-1)