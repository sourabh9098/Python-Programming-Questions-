a = 'listen'
b = 'silent'


# from collections import Counter
# def freq_count(s):
    # return Counter(s)


def freq_count(s):
   d = {}
   for i in s:
        if i not in d:
            d[i] = 1
        else:
            d[i] += 1
   return d


if len(a) == len(b):
   if freq_count(a) == freq_count(b):
       print("Anagram'")
   else:
       print("Not anagram")
else:
   print("Not anagram")