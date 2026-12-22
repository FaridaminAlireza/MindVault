---
type: snippet
level: 1-foundation
subject: Python snippets
source: programming_cookbook/handy_snippets/substring_check.py
tags: [programming/handy-snippets, level/1-foundation]
---
# Substring check

Map: [[Python snippets (map)]] · Source: `programming_cookbook/handy_snippets/substring_check.py`

> [!abstract] Overview *(added)*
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
