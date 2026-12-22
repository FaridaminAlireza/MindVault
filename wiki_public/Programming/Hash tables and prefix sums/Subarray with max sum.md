---
type: snippet
level: 2-core
subject: Hash tables and prefix sums
source: programming_cookbook/hash_table/subarray_with_max_sum
tags: [programming/hash-table, level/2-core]
---
# Subarray with max sum

Map: [[Hash tables and prefix sums (map)]] · Source: `programming_cookbook/hash_table/subarray_with_max_sum`

> [!abstract] Overview *(added)*
> **Kadane's algorithm** finds the contiguous subarray with the largest sum in one pass, $O(n)$. At each position it decides whether to **extend** the best subarray ending at the previous position or **start fresh** at the current element — start fresh exactly when the running sum so far is negative (that is, when `running + x < x`). The overall answer is the largest running sum seen. The code also tracks the start and end indices. Example: for `[1, -2, 3, -1, 5, -3]` the best subarray is `[3, -1, 5]` with sum 7.

**Kadane's algorithm:** find the maximum sum of any contiguous subarray.

## Code

```python
# Kadane’s Algorithm: Find the maximum sum of any contiguous subarray.


arr = [1, -2, 3, -1, 5, -3]

# Finds the subarray max sum.
def subarray_max_sum(arr):

    prefix_sum = arr[0]
    max_sum = prefix_sum
    start_index = 0
    end_index = 0
    
    for i in range(1, len(arr)):
       
        if prefix_sum + arr[i] < arr[i]:
            prefix_sum  = arr[i]
            start_index = i
           
        else:
            prefix_sum += arr[i]

        if max_sum < prefix_sum:
            max_sum = prefix_sum
            end_index = i

    max_sum     
        
    return max_sum, start_index, end_index

print(subarray_max_sum(arr))

# Time complexity: O(n)
# Space complexity O(1)
```

## Topics

[[Algorithm complexity]] · [[Hash tables]] · [[Prefix sums]]
