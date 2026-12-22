---
type: snippet
level: 1-foundation
subject: Python snippets
source: programming_cookbook/handy_snippets/dqueue.py
tags: [programming/handy-snippets, level/1-foundation]
---
# Deque

Map: [[Python snippets (map)]] · Source: `programming_cookbook/handy_snippets/dqueue.py`

> [!abstract] Overview *(added)*
> A **deque** ("double-ended queue", pronounced "deck") from `collections` allows adding and removing items at **both ends in $O(1)$** time. A plain list is $O(1)$ only at the right end: `list.pop(0)` or `insert(0, x)` must shift every element, $O(n)$.
>
> Use a deque for queues (breadth-first search, see [[Breadth-first search]]), stacks and sliding windows. For passing items between threads, use [[Queue|`queue.Queue`]] instead.

## Code

```python
from collections import deque

dq = deque()
dq.append(1)      # add to right
dq.appendleft(0)  # add to left
print(dq.pop())   # remove from right -> 1
print(dq.popleft())  # remove from left -> 0

# collections.deque

# Great for single-threaded queues, stacks, sliding windows.
# Very fast → implemented in C, optimized for appending and popping from both ends.
# Not thread-safe by default (though append/pop operations are atomic).
```
