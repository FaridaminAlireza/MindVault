---
type: snippet
level: 1-foundation
subject: Hash tables and prefix sums
source: programming_cookbook/hash_table/cumulative_statistic
tags: [programming/hash-table, level/1-foundation]
---
# Cumulative statistic

Map: [[Hash tables and prefix sums (map)]] · Source: `programming_cookbook/hash_table/cumulative_statistic`

> [!abstract] Overview *(added)*
> A **cumulative sum** (running total) at key $k$ is the sum of all values up to and including $k$. When keys are sparse and not consecutive (years, IDs, timestamps), a dictionary over the **sorted** keys stores the running totals without allocating an array for every possible key. It is the dictionary version of [[Prefix sum]].

For sparse data indexed by non-sequential keys, a `dict` can store running totals by key:

## Code

```python
# For sparse data indexed by non-sequential keys,
#  dict can store running totals by key:

data = {2025: 10, 2030: 20, 2040: 30}  # years -> value
prefix = {}
running = 0
for key in sorted(data):
    running += data[key]
    prefix[key] = running

print(prefix)  # cumulative sum by year
```

## Topics

[[Hash tables]] · [[Prefix sums]] · [[Sorting algorithms]]
