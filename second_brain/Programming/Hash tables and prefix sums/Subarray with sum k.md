---
type: snippet
level: 2-core
subject: Hash tables and prefix sums
source: programming_cookbook/hash_table/subarray_with_sum_k
tags: [programming/hash-table, level/2-core]
---
# Subarray with sum k

Map: [[Hash tables and prefix sums (map)]] · Source: `programming_cookbook/hash_table/subarray_with_sum_k`

> [!abstract] Overview *(added)*
> To find a contiguous subarray whose sum is exactly $K$: if the [[Prefix sum|prefix sums]] satisfy $P[j] - P[i] = K$, then the elements $i+1 \dots j$ sum to $K$. So while scanning, store each prefix sum in a hash map and check whether $P[j] - K$ has been seen before. One pass, $O(n)$, instead of checking all $O(n^2)$ start–end pairs. Works with negative numbers too.

> [!warning] Check *(added)*
> The first version never finds a subarray that **starts at index 0**: it should first store prefix sum 0 at index −1 (`count_dict = {0: -1}`) and start the loop at index 0. Checked: `subarray_sum([1, 2, 3], 6)` returns `[]` although the whole array sums to 6, and `subarray_sum([3, 1], 3)` returns `[]` although `[3]` works.

- Finds subarrays with exact sum $K$ in $O(n)$, which is much faster than $O(n^2)$.
- Finds the first subarray with exact sum $K$ in $O(n)$.

## Code

```python
# Finds subarrays with exact sum K in O(n), which is much faster than O(n²).


# Finds the first subarray with exact sum K in O(n).
def subarray_sum(arr, target):

    count_dict = dict()
    prefix_sum = arr[0]
    count_dict[prefix_sum] = 0

    for i in range(1, len(arr)):

        prefix_sum += arr[i]
        count_dict[prefix_sum] = i
        if prefix_sum - target in count_dict:
            return arr[count_dict[prefix_sum - target]+1: count_dict[prefix_sum]+1]
        
    return []

# Finds all the subarrays with exact sum K in O(n).
def subarray_sum(arr, target):

    count_dict = dict()
    result_ls = list()

    prefix_sum = arr[0]
    count_dict[prefix_sum] = 0
    
    for i in range(1, len(arr)):

        prefix_sum += arr[i]
        count_dict[prefix_sum] = i

        if prefix_sum - target in count_dict:
            print('subarray from', count_dict[prefix_sum - target]+1,
                  'to', count_dict[prefix_sum], 'sums to', target)
            result_ls.append(
                arr[count_dict[prefix_sum - target]+1: count_dict[prefix_sum]+1])
        
    return result_ls

arr = [1, 2, 3, -2, 5]
target = 5
print(subarray_sum(arr, target))
```

## Topics

[[Algorithm complexity]] · [[Hash tables]] · [[Prefix sums]]
