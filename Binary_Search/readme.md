# Binary Search in Python

## Problem Statement

Write a Python program to find the index of a target element in a sorted list using Binary Search

**Binary Search** is a searching algorithm that repeatedly divides a sorted list into two halves to find the required element

**Example:**

Input:
```python
a = [10, 20, 30, 40, 50, 60, 70]
target = 60
```

Output:
```text
Element found at index: 5
```

## Approach

1. Initialize `start` with index `0`
2. Initialize `end` with the last index of the list
3. Calculate the middle index using `(start + end) // 2`
4. Compare the middle element with the target
5. If both are equal, return the middle index
6. If the target is smaller, search the left side
7. If the target is greater, search the right side 
8. Repeat until the element is found or the search range becomes empty


## Important Variables

| Variable | Purpose |
|---|---|
| `start` | Starting index of the search range |
| `end` | Ending index of the search range |
| `middle` | Middle index of the current search range |
| `target` | Element we want to find |

## Important Concepts

- **Binary Search:** Searches by dividing a sorted list into two parts.
- **Middle Index:** Finds the middle position using integer division
- **While Loop:** Repeats the searching process.
- **Conditional Statements:** Decide which half should be searched.
- **Indexing:** Returns the position of the target element.

## Time and Space Complexity

- **Best Case:** O(1), when the target is found at the first middle position.
- **Average Case:** O(log n).
- **Worst Case:** O(log n).
- **Space Complexity:** O(1), because the iterative approach uses a fixed number of variables


Importand point

Binary Search is much faster than Linear Search for large sorted lists because it eliminates half of the remaining search elements in every iteration.