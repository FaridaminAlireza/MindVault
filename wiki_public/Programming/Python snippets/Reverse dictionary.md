---
type: snippet
subject: Python snippets
---
# Reverse dictionary

Index: [[Programming/Python snippets/index|Python snippets]]

> [!abstract] ⁂
> Dictionaries keep insertion order (Python 3.7+), so to "sort a dict by value" you sort its `(key, value)` pairs with `sorted(d.items(), key=lambda item: item[1])` and build a new dict from them. Add `reverse=True` **inside `sorted(...)`** for descending order.

## Key idea

### Sort dict by value



## Code

```python
#Sort dict by value

my_dict = {'b': 3, 'a': 1, 'c': 2}

# Sorted by values, descending (reverse=True goes inside sorted)  # ⁂✓
sorted_by_values = dict(sorted(my_dict.items(), key=lambda item: item[1], reverse=True))
print(sorted_by_values)  # Output: {'b': 3, 'c': 2, 'a': 1}

# Reverse a dictionary: swap keys and values
# (values must be hashable; if two keys share a value, the last one wins)
reversed_dict = {v: k for k, v in my_dict.items()}
print(reversed_dict)  # Output: {3: 'b', 1: 'a', 2: 'c'}
```
