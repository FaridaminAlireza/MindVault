---
type: snippet
subject: Sorting
---
# Bubble sort

Index: [[Programming/Sorting/index|Sorting]]

> [!abstract] ⁂
> **Bubble sort** repeatedly walks through the list and swaps neighbouring elements that are in the wrong order. After pass $i$, the largest remaining element has "bubbled up" to its final place at the end, so each pass can stop one position earlier. It needs $n(n-1)/2$ comparisons, $O(n^2)$, and sorts in place.
>
> It is mainly a teaching example. Adding a flag that stops when a pass makes no swaps gives the $O(n)$ best case on already-sorted input. Compare [[Insertion sort]] and [[Selection sort]]; see [[Sorting stability]] and [[Sorting comparability]].

![[bubble_sort_passes.png|460]]
*Figure: Bubble sort on [5, 1, 4, 2, 8, 3]: each pass swaps neighbours that are out of order, so the largest unsorted value moves to the end (green = final positions). After n − 1 passes the list is sorted; n(n − 1)/2 comparisons in all.*

## Code

```python
def bubble_sort(arr):
    n = len(arr)
    # Traverse through all array elements
    for i in range(n):
        # Last i elements are already in place
        for j in range(0, n - i - 1):
            # Swap if the element found is greater than the next element
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

# Example usage:
numbers = [64, 34, 25, 12, 22, 11, 90]
bubble_sort(numbers)
print(numbers)  # Output: [11, 12, 22, 25, 34, 64, 90]


# Number of comparisons: n-1 + n-2 + ... + 1 = n(n-1)/2 ≈ O(n^2)
# Number of swaps: Also up to O(n^2)

# Time Complexity: O(n^2)
# Space Complexity: O(1)
```
