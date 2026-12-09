##  inverted right-angled triangle 

## Exaple for input  :- 5
##* * * * * 
##  * * * * 
##    * * * 
##      * * 
##        * 


n = int(input("Enter a number :- "))

for i in range( n ):
    for j in range( i ):
        print("  " , end = '')
    for j in range( n - i ):
        print("* " , end = "")
    print()
