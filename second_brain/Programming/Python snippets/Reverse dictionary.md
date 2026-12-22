---
type: snippet
level: 1-foundation
subject: Python snippets
source: programming_cookbook/handy_snippets/reverse_dictionary.py
tags: [programming/handy-snippets, level/1-foundation]
---
# Reverse dictionary

Map: [[Python snippets (map)]] · Source: `programming_cookbook/handy_snippets/reverse_dictionary.py`

> [!abstract] Overview *(added)*
> Dictionaries keep insertion order (Python 3.7+), so to "sort a dict by value" you sort its `(key, value)` pairs with `sorted(d.items(), key=lambda item: item[1])` and build a new dict from them. Add `reverse=True` **inside `sorted(...)`** for descending order.

> [!warning] Check *(added)*
> In the code, `reverse=True` is passed to `dict(...)` instead of `sorted(...)`. That does not reverse anything: it adds an extra entry `'reverse': True` to the dictionary, so the printed result is `{'a': 1, 'c': 2, 'b': 3, 'reverse': True}`, not the output in the comment. Descending order would be `dict(sorted(my_dict.items(), key=lambda item: item[1], reverse=True))` → `{'b': 3, 'c': 2, 'a': 1}`. Also, the note title says "reverse dictionary", but the code sorts by value; swapping keys and values would be `{v: k for k, v in d.items()}`.

## Sort dict by value

## Code

```python
#Sort dict by value

my_dict = {'b': 3, 'a': 1, 'c': 2}

# Sorted by values desc
sorted_by_values = dict(sorted(my_dict.items(), key=lambda item: item[1]), reverse=True)
print(sorted_by_values)  # Output: {'a': 1, 'c': 2, 'b': 3}
```

## Topics

[[Sorting algorithms]]
