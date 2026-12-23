---
type: snippet
subject: Hash tables and prefix sums
---
# Find duplicates

Index: [[Programming/Hash tables and prefix sums/index|Hash tables and prefix sums]]

> [!abstract] ⁂
> Finds the values that occur more than once in a list. A **set** remembers the values seen so far; membership tests in a set take $O(1)$ on average, so one pass over the list is $O(n)$ instead of the $O(n^2)$ of comparing every pair.

## Code

```python
def find_duplicates(arr):
    unique_elemnts = set()  # ⁂✓
    duplicates = set()  # a set, so a value seen 3+ times is listed once
    for elm in arr:
        if elm not in unique_elemnts:
            unique_elemnts.add(elm)
        else:
            duplicates.add(elm)

    return duplicates
```
