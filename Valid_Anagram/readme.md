# Anagram Check Using Dictionary in Python

Write a Python program to check whether two strings are anagrams of each other

Two strings are called "anagrams" if they contain the same characters with the same frequency , but their order can be different

**Example:**

Input:
```python
a = "listen"
b = "silent"
```

Output:
```text
Anagram
```

Explanation:-

Both string contain the same character :-

`l, i, s, t, e, n`

The order is different , but the frequency of every character is the same

## Approach

1. Create a function `freq_count()` to count the frequency of each character.
2. Create an empty dictionary `d`.
3. Iterate through each character in the string.
4. If the character is not present in the dictionary, insert it with value `1`.
5. Otherwise, increase its frequency by `1`.
6. Check whether both strings have the same length.
7. Compare the frequency dictionaries.
8. If both dictionaries are equal, the strings are anagrams.

## Ex
**Input:**
a = "listen"
b = "silent"

**Frequency of first string:**
```python
{
    'l': 1 ,
    'i': 1,
    's': 1,
    't': 1,
    'e': 1 ,
    'n': 1
}
```

**Frequency of second string:**
```python
{
    's': 1,
    'i': 1,
    'l': 1,
    'e': 1,
    'n': 1,
    't': 1
}
```

Both dictionaries contain the same keys and values , so the strings are anagrams

## Important Concept

- **Dictionary:** Stores characters as keys and their frequencies as value
- **Frequency Counting:** Tracks how many times each character appear
- **Dictionary Comparison:** Two dictionaries are equal if they contain the same keys with the same values, regardless of key order
- **Nested Conditions:** Checks string length first, then compares character frequencies.