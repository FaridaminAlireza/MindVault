---
type: snippet
subject: Python snippets
---
# Heapq module

Index: [[Programming/Python snippets/index|Python snippets]]

> [!abstract] ⁂
> `heapq` turns a plain list into a **binary min-heap**: the smallest item is always at index 0, `heappush` and `heappop` take $O(\log n)$, and `heapify` builds a heap in $O(n)$. `nlargest(k, ...)` and `nsmallest(k, ...)` return the top $k$ items in $O(n \log k)$, faster than sorting everything ($O(n \log n)$) when $k$ is small. Heaps also power [[Dijkstra]], [[A-star search]] and [[Heap sort]].

![[heap_array.png|540]]
*Figure: A max-heap stored in an array: the node at index i has children at 2i + 1 and 2i + 2, so no pointers are needed. Heap sort swaps the root (the maximum) with the last element, shrinks the heap by one and sifts the new root down, repeating n − 1 times: O(n log n), in place.*

## Key idea

### Top-K with `heapq`

```python
from collections import Counter
import heapq

nums = [10, 4, 7, 20, 15, 3]
k = 3

# Top-K largest
largest = heapq.nlargest(k, nums)
print(largest)  # [20, 15, 10]

# Top-K smallest
smallest = heapq.nsmallest(k, nums)
print(smallest)  # [3, 4, 7]
```

### The same with sorting

```python
nums = [10, 4, 7, 20, 15, 3]
k = 3

# Top-K largest
largest = sorted(nums, reverse=True)[:k]
print(largest)  # [20, 15, 10]

# Top-K smallest
smallest = sorted(nums)[:k]
print(smallest)  # [3, 4, 7]
```

### Top-K frequent items

```python
def top_k_frequent_items(nums, k):
    count = Counter(nums)
    return heapq.nlargest(k, count.keys(), key=count.get)

print(top_k_frequent_items([1,1,1,2,2,3], 2))  # [1, 2]
```

## Code

```python
# from collections import Counter
# import heapq

# nums = [10, 4, 7, 20, 15, 3]
# k = 3

# # Top-K largest
# largest = heapq.nlargest(k, nums)
# print(largest)  # [20, 15, 10]

# # Top-K smallest
# smallest = heapq.nsmallest(k, nums)
# print(smallest)  # [3, 4, 7]


# nums = [10, 4, 7, 20, 15, 3]
# k = 3
# # Top-K largest
# largest = sorted(nums, reverse=True)[:k]
# print(largest)  # [20, 15, 10]

# # Top-K smallest
# smallest = sorted(nums)[:k]
# print(smallest)  # [3, 4, 7]


# def top_k_frequent_items(nums, k):
#     count = Counter(nums)
#     return heapq.nlargest(k, count.keys(), key=count.get)

# print(top_k_frequent_items([1,1,1,2,2,3], 2))  # [1, 2]
```
