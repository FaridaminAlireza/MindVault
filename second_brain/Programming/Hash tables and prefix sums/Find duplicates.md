---
type: snippet
subject: Hash tables and prefix sums
---
# Find duplicates

Index: [[Programming/Hash tables and prefix sums/index|Hash tables and prefix sums index]]

> [!abstract] ⁂
> Finds the values that occur more than once in a list. A **set** remembers the values seen so far; membership tests in a set take $O(1)$ on average, so one pass over the list is $O(n)$ instead of the $O(n^2)$ of comparing every pair.

> [!warning] ⁂ !
> `unique_elemnts.add(arr)` adds the whole list instead of the current element; with a list argument Python raises `TypeError: unhashable type: 'list'`. It should be `unique_elemnts.add(elm)`. Also, a value that occurs three times is appended to `duplicates` twice; use a set for `duplicates` if each value should appear once.

## Code

```python
def find_duplicates(arr):
    unique_elemnts =set()
    duplicates = []
    for elm in arr:
        if elm not in unique_elemnts:
            unique_elemnts.add(arr)
        else:
            duplicates.append(elm)
    
    return duplicates
```
