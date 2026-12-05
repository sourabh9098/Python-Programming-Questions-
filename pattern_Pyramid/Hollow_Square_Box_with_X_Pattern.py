# Hollow Square / Box with X Pattern

n = 9
for i in range(1,n+1):
   for j in range(1,n+1):
       if  ( i in (1,n)
             or j in (1,n)
             or i == j
             or i == n-j+1) :
           print("* " , end="")        
       else:
           print("  " , end="")
   print()
