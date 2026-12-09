##  inverted right-angled triangle 

## Exaple for input  :- 5
##* * * * * 
##  * * * * 
##    * * * 
##      * * 
##        * 


n = int(input("Enter a number :- "))

for i in range( n ):
    
    # Print increasing spaces
    for j in range( i ):
        print("  " , end = '')

    # Print decreasing stars
    for j in range( n - i ):
        print("* " , end = "")
    print()
