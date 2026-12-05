# n = 5

# for i in range(1,n+1):
#    for j in range(n-i):
#        print("  " , end=" ")
#    for k in range(0 , (i*2)-1):
#        print("* " , end=' ')
#    print()



# ############# Hollow pattern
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



# b = "⬛"
# w = "⬜"
# n = 8
# for i in range(n):
#     for j in range(n):
#         if (i+j)%2==0:
#             print(w , end="")
#         else:
#             print(b , end="")
#     print()
