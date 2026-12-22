---
type: snippet
level: 1-foundation
subject: Python snippets
source: programming_cookbook/handy_snippets/counter.py
tags: [programming/handy-snippets, level/1-foundation]
---
# Counter

Map: [[Python snippets (map)]] · Source: `programming_cookbook/handy_snippets/counter.py`

> [!abstract] Overview *(added)*
> `collections.Counter` is a dictionary subclass that counts how often each item occurs: `Counter([1,1,2])` gives `{1: 2, 2: 1}`. Missing items return 0 instead of raising a `KeyError`, and `most_common(k)` returns the $k$ most frequent items.
>
> It is the quickest way to build a frequency table (see [[Counting with hash tables]] and the top-k example in [[Heapq module]]). The first lines of the code also show `math.ceil`, which rounds up to the next integer.

## Code

```python
import math
from collections import Counter
x =math.ceil(10.4)
print(x)

x = [1,1,2,2,2,3,3,3,3,4,5,5,6,6]
counter = Counter(x)
print(counter)
print(counter[1])

for item, count in counter.items():
    print(item, count)
```
