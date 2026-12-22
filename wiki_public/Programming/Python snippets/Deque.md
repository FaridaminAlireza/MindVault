---
type: snippet
subject: Python snippets
---
# Deque

Index: [[Programming/Python snippets/index|Python snippets]]

> [!abstract] ⁂
> A **deque** ("double-ended queue", pronounced "deck") from `collections` allows adding and removing items at **both ends in $O(1)$** time. A plain list is $O(1)$ only at the right end: `list.pop(0)` or `insert(0, x)` must shift every element, $O(n)$.
>
> Use a deque for queues (breadth-first search, see [[Breadth-first search]]), stacks and sliding windows. For passing items between threads, use [[Queue|`queue.Queue`]] instead.

![[deque_vs_list.png|540]]
*Figure: A deque (double-ended queue) adds and removes at both ends in O(1). A Python list is O(1) only at the right end: list.insert(0, x) or list.pop(0) has to move every other element, O(n), which is why queues use collections.deque.*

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
