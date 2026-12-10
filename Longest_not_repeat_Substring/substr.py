a = 'hello this is python'
# a = "abcabcbb"

m = ''
n = len(a)

# Select the starting index
for i in range(n):
   
   #Store characters already visited
   seen = set()

   #Check characters from the current index
   for j in range(i , n ):
       
       # stop if a duplicate character is found
       if a[j] in seen:
           break
        #add the character to the set
       seen.add(a[j])
   else:
        #No duplicate was found until the end
       j=n

# update the longest sustring    
   if len(m) < len(a[i:j]):
       m = a[i:j]
   if j == n:
       break
print(m)