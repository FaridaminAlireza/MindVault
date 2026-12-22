---
type: snippet
subject: Graph search and path finding
---
# DFS (recursion)

Index: [[Programming/Graph search and path finding/index|Graph search and path finding]]

> [!abstract] ⁂
> **Depth-first search (DFS)** explores a graph by going as deep as possible along one path before backtracking. The recursive version lets the call stack remember where to come back to; the iterative version uses an explicit stack (`list.pop()`). A `visited` set prevents visiting a node twice, so DFS runs in $O(V + E)$.
>
> Compare [[Breadth-first search]], which visits nodes level by level with a queue. See also [[Depth-first search]] and [[Flood fill]].

DFS for graphs: recursive approach.

![[bfs_dfs.png|600]]
*Figure: Visit order (numbers) of breadth-first and depth-first search on the same tree: BFS finishes each level before going deeper, DFS follows one branch to a leaf before backtracking.*

## Code

```python
# DFS for graphs:
# recursive appraoch 
def dfs(graph, node, visited=None):
    if visited is None:
        visited = set()
    visited.add(node)
    for neighbor in graph.get(node, []):
        if neighbor not in visited:
            dfs(graph, neighbor, visited)
    return visited

# iterative  appraoch 
def dfs_iterative(graph, start):
    visited = set()
    stack = [start]

    while stack:
        node = stack.pop()
        if node not in visited:
            print(node)  # or store in a list if needed
            visited.add(node)

            # Add neighbors to stack (reverse if you want consistent order)
            for neighbor in reversed(graph[node]):
                if neighbor not in visited:
                    stack.append(neighbor)

    return visited

#Time complexity: O(V + E)
#Space complexity: O(V), the stack can hold V nodes in the worst case.



# DFS for Trees
# Recursive version
# ------------------------------
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def dfs_recursive(node):
    if node is None:
        return
    # Visit the node
    print(node.data, end=' ')
    # Traverse left subtree
    dfs_recursive(node.left)
    # Traverse right subtree
    dfs_recursive(node.right)

# Example tree
root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)

dfs_recursive(root)  # Output: 1 2 4 5 3

# Recursive version 2
def dfs_recursive(node):
    if node is None:
        return []
    # Combine current node + left subtree + right subtree
    return [node.data] + dfs_recursive(node.left) + dfs_recursive(node.right)

# Example
root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)

result = dfs_recursive(root)
print(result)  # Output: [1, 2, 4, 5, 3]

# Iterative version
def dfs_iterative(root):
    if root is None:
        return
    stack = [root]
    while stack:
        node = stack.pop()
        print(node.data, end=' ')
        # Push right first so left is processed first
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

dfs_iterative(root)  # Output: 1 2 4 5 3

# Stack mimics the call stack of recursion.
# Right child is pushed first so the left child is processed first.

# Recursive DFS is simple and elegant.
# Iterative DFS avoids recursion depth issues.
# Both can be adapted to graphs, but for graphs,
#  we need a visited set to avoid cycles.
```

## Related

- [[How to read maths books (example)]]
- [[Octrees]]
