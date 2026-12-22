---
type: snippet
level: 1-foundation
subject: Hash tables and prefix sums
source: programming_cookbook/hash_table/prefix_sum
tags: [programming/hash-table, level/1-foundation]
---
# Prefix sum

Map: [[Hash tables and prefix sums (map)]] · Source: `programming_cookbook/hash_table/prefix_sum`

![[prefix_sum.png|560]]
*Figure: With prefix sums computed once in O(n), any range sum is a single subtraction: sum(a[l..r]) = P[r] − P[l−1], answered in O(1).*

> [!abstract] Overview *(added)*
> For an array $a$, the prefix sum is $P[i] = a_0 + a_1 + \dots + a_i$, computed in one $O(n)$ pass because $P[i] = P[i-1] + a_i$. After that, the sum of any range is $P[R] - P[L-1]$ in $O(1)$ (see [[Range sum]] and [[Optimizing repeated queries]]). `itertools.accumulate` builds the same list in one line. Extensions: [[2D prefix sum]], [[Subarray with sum k]], [[Cumulative statistic]].

> [!warning] Check *(added)*
> The code comment says "Pydantic Version" above the `itertools.accumulate` example; it presumably means the "Pythonic" version (Pydantic is an unrelated data-validation library).

The **prefix sum** technique belongs to the broader category of array processing algorithms / cumulative algorithms. More specifically, it is often considered a **preprocessing technique** that helps speed up range query problems.

## Code

```python
# The prefix sum technique belongs to the broader category of 
# array processing algorithms / cumulative algorithms.
#  More specifically, it is often considered a preprocessing technique
#  that helps speed up range query problems.

def prefix_sum(arr):
    n = len(arr)
    prefix = [0] * n
    prefix[0] = arr[0]
    
    for i in range(1, n):
        prefix[i] = prefix[i-1] + arr[i]
    
    return prefix



# Pydantic Version
from itertools import accumulate

arr = [1, 2, 3, 4, 5]
prefix = list(accumulate(arr))

print(prefix)  # Output: [1, 3, 6, 10, 15]


# In case of sparse array
arr = {0: 1, 100: 5, 1000: 10}  # sparse array
prefix = {}
running_sum = 0
for i in sorted(arr):
    running_sum += arr[i]
    prefix[i] = running_sum

# Query sum from 0 to 1000
print(prefix[1000])  # Output: 16
```

## Topics

[[Hash tables]] · [[Prefix sums]] · [[Sorting algorithms]]
