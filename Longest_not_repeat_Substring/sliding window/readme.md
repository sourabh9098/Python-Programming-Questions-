# Longest Substring Without Repeating Character – Second Approach

## Problem Statement

Given a string find the longest substring that contains no repeating character

a substring is a continuous sequence of characters from a string

**Example:**

Input:-
```
test4 = "hello this is python"
```
Output:
```
is python
```

## Approach

In this approach , we use a dictionary to store each character and its latest index value

1. Create an empty string `l_subs` to store the longest string
2. Initialize two pointers, `i` and `j`, to maintain a window
3. Create an empty dictionary `d` to store characters and their index
4. move the `j` pointer through the string
5. If the current character already exists inside the current window , move `i` to the position after its previous occurrence +1
6. Update the character latest index in the dictionary
7. Compare the current window length with the longest substring length.
8. Update `l_subs` if the current window is longest substring

## Python Code

```python #Test cases
test1 = "abbcdecab"
test2 = "hello python"
test3 = "check longest non repeating string"
test4 = "hello this is python"



## Code Explanation

| Variable | Purpose |
|---|---|
| `string` | Input string |
| `l_subs` | Stores the longest substring |
| `i` | Starting pointer of the window |
| `j` | Ending pointer of the window |
| `d` | Stores characters and their latest indexes |

### Important Concepts

**1. Sliding Window**

A sliding window is a technique where two pointers represent a section of a string.

- `i` represents the starting position.
- `j` represents the ending position.
- The window moves forward while checking for duplicate characters.

**2. Dictionary**

The dictionary stores each character and its latest index.

For example:

```python
d = {
    "h": 0,
    "e": 1,
    "l": 3
}
```

If a character appears again, its latest index is updated.

**3. String Slicing**

```python
string[i:j]
```
Extracts the current substring between the two pointers