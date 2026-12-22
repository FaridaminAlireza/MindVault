---
type: snippet
subject: Python snippets
---
# Substring check

Index: [[Programming/Python snippets/index|Python snippets index]]

> [!abstract] ⁂
> Two ways to test whether one string contains another: the `in` operator (`"world" in text`), which is the clearest, and `text.find("world")`, which returns the start index of the first match or `-1` if there is none. Use `find` (or `index`) when you also need the position.

Check if a Python string contains another string.

## Code

```python
# Check if a Python string contains another string.

text = "Hello, world!"
if "world" in text:
    print("Found!")
else:
    print("Not found!")


text = "Hello, world!"
if text.find("world") != -1:
    print("Found!")
else:
    print("Not found!")
```
