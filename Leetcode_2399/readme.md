Example 1:

Input: s = "abaccb", distance = [1,3,0,5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
Output: true
Explanation:
- 'a' appears at indices 0 and 2 so it satisfies distance[0] = 1.
- 'b' appears at indices 1 and 5 so it satisfies distance[1] = 3.
- 'c' appears at indices 3 and 4 so it satisfies distance[2] = 0.
Note that distance[3] = 5, but since 'd' does not appear in s, it can be ignored.
Return true because s is a well-spaced string.



# Check Distances Between Same Letters

**LeetCode 2399 – Check Distances Between Same Letters**

## Problem Statement

You are given a string `s` and an integer list `distance` of length 26.

Each character in the string appears exactly twice.

The `distance` list contains the expected number of characters between the two occurrences of each lowercase English letter.

Return `True` if every character satisfies its expected distance. Otherwise, return `False`.

## Approach: Dictionary

1. Create an empty dictionary to store the first occurrence of each character.
2. Traverse the string using `enumerate()` to get both the index and character.
3. If the character appears for the first time, store its index.
4. If it appears again, calculate the number of characters between the two occurrences.
5. Use `ord()` to find the corresponding index in the `distance` list.
6. Compare the calculated distance with the expected distance.
7. If any distance does not match, return `False`.
8. If all characters match, return `True`.

## Python Code

```python
def checkDistances(s, distance):

    # Dictionary to store the first occurrence of characters
    Frq = {}

    for i, c in enumerate(s):

        # Store the first occurrence
        if c not in Frq:
            Frq[c] = i

        else:
            # Calculate the number of characters between occurrences
            gap = i - Frq[c] - 1

            # Find the corresponding index in the distance list
            idx = ord(c) - ord('a')

            # Compare actual and expected distance
            if gap != distance[idx]:
                return False

    return True


s = "abaccb"

distance = [
    1, 3, 0, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
]

print(checkDistances(s, distance))
```

## Example

**Input:**
```python
s = "abaccb"
```

**Output:**
```python
True
```

**Explanation:**

- `a` appears at indices 0 and 2. Distance = 1.
- `b` appears at indices 1 and 5. Distance = 3.
- `c` appears at indices 3 and 4. Distance = 0.

All calculated distances match the given list, so the function returns `True`.