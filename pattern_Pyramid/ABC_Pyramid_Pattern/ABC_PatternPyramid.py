##      Enter a number :- 5
##         A
##       ABA
##     ABCBA
##   ABCDCBA
## ABCDEDCBA

n = int(input("Enter a number :- "))

for i in range(1, n+1):
    for j in range( n - i ):
        print("  " , end = "")
        
    for k in range( i ):
        print(chr ( 65 + k ) , end = "")
        
    for l in range( i - 2, - 1, -1 ):
        print(chr( 65 + l) , end = "")

    print()
