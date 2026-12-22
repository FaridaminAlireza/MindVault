---
type: snippet
level: 2-core
subject: Hash tables and prefix sums
source: programming_cookbook/hash_table/optimization_repeated_q
tags: [programming/hash-table, level/2-core]
---
# Optimizing repeated queries

Map: [[Hash tables and prefix sums (map)]] · Source: `programming_cookbook/hash_table/optimization_repeated_q`

> [!abstract] Overview *(added)*
> When the same array gets **many range-sum queries**, summing each range from scratch costs $O(n)$ per query. Building a [[Prefix sum|prefix sum]] once ($O(n)$) makes every query $O(1)$: $\text{sum}(L..R) = P[R] - P[L-1]$, with $P[-1] = 0$. Here the prefix values are stored in a dictionary, and `prefix.get(L-1, 0)` handles the $L = 0$ case.

## Code

```python
arr = [2,4,6,8,10]
prefix = {}
running = 0
for i, val in enumerate(arr):
    running += val
    prefix[i] = running

queries = [ (0,2), (1,3), (0,4) ]
for L,R in queries:
    print(prefix[R] - prefix.get(L-1,0))

# Works even if indices are not consecutive

# If L = 0, then prefix[L-1] would be prefix[-1],
# so we handle it separately.
```

## Topics

[[Hash tables]] · [[Prefix sums]]
