a = 'hello this is python'
#a = "abcabcbb"

m = ''
n = len(a)
for i in range(n):
   seen = set()
   for j in range(i , n ):
       if a[j] in seen:
           break
       seen.add(a[j])
   else:
       j=n
   if len(m) < len(a[i:j]):
       m = a[i:j]
   if j == n:
       break
print(m)