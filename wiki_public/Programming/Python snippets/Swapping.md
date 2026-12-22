---
type: snippet
subject: Python snippets
---
# Swapping

Index: [[Programming/Python snippets/index|Python snippets index]]

> [!abstract] ⁂
> Swapping two variables normally needs a temporary variable (`t = a; a = b; b = t`). In Python, **tuple unpacking** does it in one line, `a, b = b, a`, as explained in the code comments. The same idea swaps list elements: `arr[i], arr[j] = arr[j], arr[i]` (used in [[Bubble sort]] and [[Selection sort]]).

Using tuple unpacking (Pythonic way).

## Code

```python
# Using tuple unpacking (Pythonic way)

a = 5
b = 10

# Swap
a, b = b, a

print(a, b)  # Output: 10 5


# Python evaluates the right-hand side first (b, a) → creates a temporary tuple (10, 5).
# Then it unpacks it into a and b.
# This is the most common and recommended way in Python.
```
