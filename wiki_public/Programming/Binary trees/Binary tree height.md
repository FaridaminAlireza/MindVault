---
type: snippet
subject: Binary trees
---
# Binary tree height

Index: [[Programming/Binary trees/index|Binary trees]]

> [!abstract] ⁂
> The **height** of a binary tree is the number of edges on the longest path from the root down to a leaf. It follows from a short recursion: the height of a node is $1 + \max(\text{height of left subtree}, \text{height of right subtree})$, with an empty tree having height $-1$ (so a single node has height 0). Every node is visited once: $O(n)$.
>
> The height matters because many tree operations take $O(\text{height})$: $O(\log n)$ for a balanced tree, but up to $O(n)$ for a degenerate one that looks like a [[Linked list]].

![[binary_tree.png|540]]
*Figure: A binary tree (here also a binary search tree: smaller keys go left). Its height is the number of edges on the longest root-to-leaf path, 3 here (red path 8 → 3 → 6 → 4); recursively height(node) = 1 + max(height(left), height(right)), with an empty tree at −1.*

## Code

```python
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def height(root):
    if root is None:
        return -1  # or return 0 if you define empty tree height as 0
    left_height = height(root.left)
    right_height = height(root.right)
    return 1 + max(left_height, right_height)

# Example
root = Node(10)
root.left = Node(5)
root.right = Node(20)
root.left.left = Node(3)
root.left.right = Node(7)

print(height(root))  # Output: 2
```
