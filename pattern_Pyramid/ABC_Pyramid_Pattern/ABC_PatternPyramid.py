##      Enter a number :- 5
##         A
##       ABA
##     ABCBA
##   ABCDCBA
## ABCDEDCBA

n = int(input("Enter a number :- "))

for i in range(1, n+1):
    # Print spaces to center the pyramid
    for j in range( n - i ):
        print("  " , end = "")

    # Print alphabets in increasing order
    for k in range( i ):
        print(chr ( 65 + k ) , end = "")

    # Print alphabets in decreasing order
    for l in range( i - 2, - 1, -1 ):
        print(chr( 65 + l) , end = "")

    print()
