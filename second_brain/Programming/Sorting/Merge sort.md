---
type: snippet
level: 2-core
subject: Sorting
source: programming_cookbook/sort/merge_sort.py
tags: [programming/sort, level/2-core]
---
# Merge sort

Map: [[Sorting (map)]] · Source: `programming_cookbook/sort/merge_sort.py`

> [!abstract] Overview *(added)*
> **Merge sort** is a divide-and-conquer algorithm: split the list in half, sort each half recursively, then **merge** the two sorted halves by repeatedly taking the smaller front element. The recurrence $T(n) = 2T(n/2) + O(n)$ gives $O(n \log n)$ in every case (see [[Recurrence relations]]). It needs $O(n)$ extra memory for the merged lists.

> [!warning] Check *(added)*
> In `merge`, the test `left[i] < right[j]` takes the element from the **right** half when two values are equal, so equal elements can change order and this version is **not stable**. [[Sorting stability]] lists merge sort as stable; that needs `left[i] <= right[j]`.

## Code

```python
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# Time complexity: O(n log n)
# Divide step: splits array into two halves → O(1) work per split

#Merge step: merging two sorted halves → O(n) per level
#Number of levels: log₂(n) (keep halving until size 1)
# Total time = O(n)×O(logn)=O(nlogn)

# Space Complexity:
# Recursive stack+temporary arrays=O(logn)+O(n)=O(n) (the dominant term is O(n))
```

## Topics

[[Algorithm complexity]] · [[Recursion]] · [[Sorting algorithms]]
