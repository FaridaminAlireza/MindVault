---
type: snippet
subject: Linked lists
---
# Floyd cycle detection

Index: [[Programming/Linked lists/index|Linked lists]]

> [!abstract] ⁂
> **Floyd's cycle detection** ("tortoise and hare") checks whether a linked list loops back on itself, using only two pointers: `slow` moves one node per step, `fast` moves two. If there is no cycle, `fast` reaches the end. If there is a cycle, both pointers end up inside it, and the fast one gains one node per step, so it must catch the slow one within one lap. Time $O(n)$, memory $O(1)$. The modular arithmetic behind finding the cycle's start is in [[Modular arithmetic]].

![[floyd_cycle.png|560]]
*Figure: Floyd's tortoise and hare on a list with a 3-node tail and a 6-node cycle: slow moves one node per step and fast two. Once both are in the cycle the gap closes by one node per step, so they meet (here at node 6, after 6 steps); a list without a cycle lets fast reach None instead.*

## Code

```python
class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False

# Time: O(N) — each pointer moves at most N steps before meeting or finishing.
# Space: O(1) — uses only two pointers (constant memory).


# Once both pointers are inside the cycle, 
# the fast pointer closes the gap by one node each time:
# If the cycle length = k, and the fast is d nodes ahead of slow,
# then after each step, the distance decreases by 1 (mod k).
# Eventually, d becomes 0, and they point to the same node.

# Proof
# Let: L = number of nodes before the cycle starts
# C = length of the cycle
# After t steps:
#total steps for slow: t
#total steps fast: 2t-l 

# once slow reaches the loop:
#total steps in loop for slow: t-l
#total step in loop for fast: 2t-l 
# They meet when: (t-l) mod k = (2t-l) mod C
# let s = t-l, then: 
# L + s ≡ L + 2s (mod C)
# ⟹ s ≡ 0 (mod C)

# Which means after s steps that are a multiple of the cycle length C, 
# they align again — they meet!
```
