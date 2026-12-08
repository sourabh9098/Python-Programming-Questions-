##Dimond pattern printing

##Enter a number :- 3
##     *  
##   *   *  
## *   *   *  
##   *   *  
##     *  

n = int( input ("Enter a number :- "))

# Print the upper half of the diamond
for i in range(1, n+1):

    # Print leading spaces
    for j in range(n-i):
        print(" " , end="")

    # Print increasing stars
    for k in range(i):
        print("* " , end='')

    print()

# Print the lower half of the diamond
for i in range(1,n):

    # Print increasing leading spaces
    for j in range(i):
        print(" " , end="")

    # Print decreasing stars
    for k in range(n-i):
        print("* " , end='')
        
    print()
        
