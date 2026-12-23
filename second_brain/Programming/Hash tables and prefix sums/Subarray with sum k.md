---
type: snippet
subject: Hash tables and prefix sums
---
# Subarray with sum k

Index: [[Programming/Hash tables and prefix sums/index|Hash tables and prefix sums]]

- Finds subarrays with exact sum $K$ in $O(n)$, which is much faster than $O(n^2)$.
- Finds the first subarray with exact sum $K$ in $O(n)$.

> [!abstract] ⁂
> To find a contiguous subarray whose sum is exactly $K$: if the [[Prefix sum|prefix sums]] satisfy $P[j] - P[i] = K$, then the elements $i+1 \dots j$ sum to $K$. So while scanning, store each prefix sum in a hash map and check whether $P[j] - K$ has been seen before. One pass, $O(n)$, instead of checking all $O(n^2)$ start–end pairs. Works with negative numbers too.

## Code

```python
# Finds subarrays with exact sum K in O(n), which is much faster than O(n²).

# Finds the first subarray with exact sum K in O(n).
def subarray_sum(arr, target):
    # prefix sum -> index where it first appears; -1 means "before the array",  # ⁂✓
    # so subarrays that start at index 0 are found too
    count_dict = {0: -1}
    prefix_sum = 0
    for i, x in enumerate(arr):
        prefix_sum += x
        if prefix_sum - target in count_dict:
            start = count_dict[prefix_sum - target] + 1  # +1: the subarray starts after that prefix
            return arr[start : i + 1]                     # +1: the slice end is exclusive
        count_dict.setdefault(prefix_sum, i)              # keep the earliest index
    return []

# Finds all the subarrays with exact sum K, in O(n + number of results).
def all_subarrays_with_sum(arr, target):
    count_dict = {0: [-1]}  # prefix sum -> every index where it occurs
    prefix_sum = 0
    result_ls = []
    for i, x in enumerate(arr):
        prefix_sum += x
        for j in count_dict.get(prefix_sum - target, []):
            print('subarray from', j + 1, 'to', i, 'sums to', target)
            result_ls.append(arr[j + 1 : i + 1])
        count_dict.setdefault(prefix_sum, []).append(i)
    return result_ls

arr = [1, 2, 3, -2, 5]
target = 5
print(subarray_sum(arr, target))
print(all_subarrays_with_sum(arr, target))  # ⁂✓
```
