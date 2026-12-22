---
type: snippet
level: 1-foundation
subject: Hash tables and prefix sums
source: programming_cookbook/hash_table/range_sum
tags: [programming/hash-table, level/1-foundation]
---
# Range sum

Map: [[Hash tables and prefix sums (map)]] · Source: `programming_cookbook/hash_table/range_sum`

> [!abstract] Overview *(added)*
> The **range sum** of an array between indices $L$ and $R$ is $a_L + \dots + a_R$. With a [[Prefix sum|prefix array]] $P[i] = a_0 + \dots + a_i$, it is a single subtraction: $P[R] - P[L-1]$ (or just $P[R]$ when $L = 0$). Example: for `[1, 2, 3, 4, 5]`, sum(1..3) = $P[3] - P[0] = 10 - 1 = 9$.

## Code

```python
arr = [1, 2, 3, 4, 5]
prefix = [0] * len(arr)
prefix[0] = arr[0]

for i in range(1, len(arr)):
    prefix[i] = prefix[i-1] + arr[i]

def range_sum(L, R):
    return prefix[R] - (prefix[L-1] if L > 0 else 0)

print(range_sum(1, 3))  # Sum from index 1 to 3 -> 2+3+4 = 9
```

## Topics

[[Hash tables]] · [[Prefix sums]]
