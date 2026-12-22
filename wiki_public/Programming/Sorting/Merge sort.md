---
type: snippet
subject: Sorting
---
# Merge sort

Index: [[Programming/Sorting/index|Sorting]]

> [!abstract] ⁂
> **Merge sort** is a divide-and-conquer algorithm: split the list in half, sort each half recursively, then **merge** the two sorted halves by repeatedly taking the smaller front element. The recurrence $T(n) = 2T(n/2) + O(n)$ gives $O(n \log n)$ in every case (see [[Recurrence relations]]). It needs $O(n)$ extra memory for the merged lists.

> [!warning] ⁂ !
> In `merge`, the test `left[i] < right[j]` takes the element from the **right** half when two values are equal, so equal elements can change order and this version is **not stable**. [[Sorting stability]] lists merge sort as stable; that needs `left[i] <= right[j]`.

![[merge_sort_tree.png|620]]
*Figure: Merge sort on [38, 27, 43, 3, 9, 82, 10]: the list is split in halves down to single elements (blue), then neighbouring sorted runs are merged back up (green). There are about log₂ n levels and each level does O(n) work, so the total is O(n log n).*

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
