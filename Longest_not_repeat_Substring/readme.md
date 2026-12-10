# Longest Substring Without Repeating Character

Given a string find the longest substring that does not contain any repeating character
A substr

Example
a = "abcabcbb"
Output: abc

## Approach

1. Create an empty string m to store the longest substring
2. Use an outer loop to select the starting index of the substring
3. Create an empty set seen variable to track character
4. Use an inner loop to check characters from the current starting index
5. If a character is already present in seen variable stop the inner loop
6. Otherwise, add the character to the set
7. Compare the current substring length with the longest substring length
8. Update m variable if the current substring is longer
9. If the inner loop reach the end of the string without finding a duplicate stop searching because no longer substring can exist

## Code Explanation
| Variable | Purpose |
|---|---|
| `a` | Stores the input string |
| `m` | Stores the longest substring |
| `n` | Stores the length of the string |
| `i` | Starting index of the substring |
| `j` | Current checking index |
| `seen` | Stores already visited characters |