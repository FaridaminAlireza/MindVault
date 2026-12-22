---
type: snippet
level: 1-foundation
subject: Python snippets
source: programming_cookbook/handy_snippets/slicing.py
tags: [programming/handy-snippets, level/1-foundation]
---
# Slicing

Map: [[Python snippets (map)]] · Source: `programming_cookbook/handy_snippets/slicing.py`

> [!abstract] Overview *(added)*
> **Slicing** `s[start:stop:step]` takes part of a sequence (string, list, tuple). Leaving out start and stop and using step `-1`, `s[::-1]`, walks the sequence backwards and so returns a reversed copy. The second method, `''.join(reversed(s))`, does the same with an iterator.
>
> More examples: `s[:3]` (first three), `s[-3:]` (last three), `s[::2]` (every second item).

Reversing a string in Python using slicing.

## Code

```python
# Reversing a string in Python using slicing 

s = "Hello, world!"
reversed_s = s[::-1]
print(reversed_s)  # Output: !dlrow ,olleH

s = "Hello, world!"
reversed_s = ''.join(reversed(s))
print(reversed_s)  # Output: !dlrow ,olleH

# reversed(s) returns an iterator that goes through the string backward.
# ''.join(...) converts it back to a string.
```
