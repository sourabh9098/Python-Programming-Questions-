a = 'listen'
b = 'silent'


# from collections import Counter
# def freq_count(s):
    # return Counter(s)


# Function to count character frequency
def freq_count(s):
   d = {}
   for i in s:
        # If character is not present, initialize count
        if i not in d:
            d[i] = 1

        # If character already present then increase count
        else:
            d[i] += 1
   return d


# Check whether both strings have the same length
def is_anagram( a, b ) :

    # Compare length of both string
    if len(a) == len(b):

        # Compare character frequencies
        if freq_count(a) == freq_count(b):
            return True
        return False
    return False

print(is_anagram(a,b))