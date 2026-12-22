---
type: snippet
level: 1-foundation
subject: Python snippets
source: programming_cookbook/handy_snippets/reverse_words.py
tags: [programming/handy-snippets, level/1-foundation]
---
# Reverse words

Map: [[Python snippets (map)]] · Source: `programming_cookbook/handy_snippets/reverse_words.py`

> [!abstract] Overview *(added)*
> Reverses **each word** of a sentence while keeping the word order: `"Hello world"` → `"olleH dlrow"`. `s.split()` breaks the string at whitespace, `word[::-1]` reverses one word with [[Slicing|slicing]], and `' '.join(...)` puts the words back together with single spaces.
>
> To reverse the *order* of the words instead, use `' '.join(s.split()[::-1])`.

## Code

```python
def reverse_words(s):
    return ' '.join(word[::-1] for word in s.split())
```
