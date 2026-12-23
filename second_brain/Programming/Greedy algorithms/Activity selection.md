---
type: snippet
subject: Greedy algorithms
---
# Activity selection

Index: [[Programming/Greedy algorithms/index|Greedy algorithms]]

![[activity_selection.png|580]]
*Figure: Activity selection on 11 activities sorted by finish time: the greedy rule keeps the next activity that starts after the last kept one finishes. It keeps 4 activities ([1, 4), [5, 7), [8, 11), [12, 16)), which is optimal.*

## Key idea

### Problem

Given activities with start and end times, select the maximum number of non-overlapping activities.

### Greedy strategy

1. Sort activities by finish time.
2. Select first activity (earliest finish).
3. For each next activity, select it if its start time ≥ finish time of last selected.

> [!abstract] ⁂
> A classic problem where a [[Greedy approach|greedy]] choice is provably optimal: always pick the activity that **finishes earliest**, because it leaves the most time for the rest. Sorting dominates the cost: $O(n \log n)$.

## Code

```python
# Problem:
# Given activities with start and end times,
# select maximum number of non-overlapping activities.
# Greedy strategy:
# Sort activities by finish time.
# Select first activity (earliest finish).
# For each next activity, select it if its start time ≥ finish time of
# last selected.

def activity_selection(start, finish):
    activities = sorted(zip(start, finish), key=lambda x: x[1])
    selected = [activities[0]]
    last_finish = activities[0][1]
    for s, f in activities[1:]:
        if s >= last_finish:
            selected.append((s,f))
            last_finish = f
    return selected

# Example usage
start = [1, 3, 0, 5, 8, 5]
finish = [2, 4, 6, 7, 9, 9]
selected_activities = activity_selection(start, finish)
print("Selected activities:", selected_activities)

# Time complexity: O(n)
# Space complexity: O(n)
```
