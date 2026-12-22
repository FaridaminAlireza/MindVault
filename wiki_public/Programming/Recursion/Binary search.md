---
type: snippet
level: 1-foundation
subject: Recursion
source: programming_cookbook/recursion/binary_search.py
tags: [programming/recursion, level/1-foundation]
---
# Binary search

Map: [[Recursion (map)]] · Source: `programming_cookbook/recursion/binary_search.py`

![[binary_search.png|560]]
*Figure: Binary search for 23 in a sorted array: each step compares the middle element and discards half of the remaining range, so at most ⌈log₂(n+1)⌉ steps are needed (here 3 of at most 4 for n = 10).*

> [!abstract] Overview *(added)*
> **Binary search** finds a target in a **sorted** array by comparing it with the middle element and discarding the half that cannot contain it. Each step halves the search range, so it needs at most about $\log_2 n$ comparisons: $O(\log n)$ time.
>
> This recursive version also uses $O(\log n)$ stack space; an iterative loop does the same in $O(1)$ space. Related: [[Search rotated sorted array]], [[Recurrence relations]] ($T(n) = T(n/2) + O(1)$).

Recursive version

## Code

```python
# Recursive version
def binary_search_recursive(arr, target, left=0, right=None):
    if right is None:
        right = len(arr) - 1

    if left > right:
        return -1

    mid = (left + right) // 2

    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)

#Time Complexity: O(log(n))
#Space Complexity: O(log(n))



#Iterative version
def binary_search(arr, target):
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid  # found
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1  # not found

#Time Complexity: O(log(n))
#Space Complexity: O(1)


# Example usage
nums = [1, 3, 5, 7, 9, 11]
print(binary_search(nums, 7))   # 3
print(binary_search(nums, 4))   # -1
```

## Topics

[[Algorithm complexity]] · [[Binary search (topic)]] · [[Recursion]]
