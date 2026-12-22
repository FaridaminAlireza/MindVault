---
type: snippet
level: 2-core
subject: Graph search and path finding
source: programming_cookbook/path_finding/bfs_search.py
tags: [programming/path-finding, level/2-core]
---
# Breadth-first search

Map: [[Graph search and path finding (map)]] · Source: `programming_cookbook/path_finding/bfs_search.py`

![[bfs_dfs.png|560]]
*Figure: Visit order (numbers) of breadth-first and depth-first search on the same tree: BFS finishes each level before going deeper, DFS follows one branch to a leaf before backtracking.*

> [!abstract] Overview *(added)*
> **Breadth-first search (BFS)** explores a graph level by level: first the start node, then all its neighbours, then their neighbours, and so on. It keeps the nodes still to visit in a **queue** (first in, first out — here a [[Deque|`deque`]]) and marks nodes as visited when they are added, so each node and edge is handled once: $O(V + E)$.
>
> In an unweighted graph, BFS reaches every node along a path with the **fewest edges**, which is why it is the standard shortest-path method there. For weighted edges use [[Dijkstra]]; compare [[Depth-first search]].

## Code

```python
from collections import deque

def bfs(graph, start, target):
    visited = set()
    queue = deque([start])
    visited.add(start)
    
    while queue:
        node = queue.popleft()
        if node == target:
            return True
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return False

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': [],
    'F': []
}

print(bfs(graph, 'A', 'E'))  # True




# Approach:
# Explores all neighbors at the current depth before going deeper.
# Guaranteed to find shortest path in unweighted graphs.

# Time Complexity: O(V + E)
```

## Topics

[[Algorithm complexity]] · [[Graph search]]
