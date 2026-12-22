---
type: snippet
level: 1-foundation
subject: Recursion
source: programming_cookbook/recursion/flatten_list.py
tags: [programming/recursion, level/1-foundation]
---
# Flatten list

Map: [[Recursion (map)]] · Source: `programming_cookbook/recursion/flatten_list.py`

> [!abstract] Overview *(added)*
> **Flattening** turns a nested list such as `[1, [[2, 3], 4], 5]` into a single flat list `[1, 2, 3, 4, 5]`. Because nesting can go arbitrarily deep, recursion fits naturally: if an element is itself a list, flatten it; otherwise append it. The iterative version replaces the call stack with an explicit stack, which avoids Python's recursion limit for very deep nesting.

Recursive approach

## Code

```python
# Recursive approach
def flatten_list(ls):
    
    flat_ls = []
    def flatten_list_fnc(inner_ls):

        for elm in inner_ls:
            if isinstance(elm, list):
                if elm:
                    flatten_list_fnc(elm)
            else:
                flat_ls.append(elm)

    flatten_list_fnc(ls)

    return flat_ls

x = [1,[[2,3],4],5,[[[[[6]]]]]]
print(flatten_list(x))


# Iterative approach using stack
def flatten_list_iterative(nested_list):
    stack = nested_list[::-1]  # reverse for LIFO behavior
    flat = []
    
    while stack:
        item = stack.pop()
        if isinstance(item, list):
            stack.extend(item[::-1])  # push elements back in reverse order
        else:
            flat.append(item)
    
    return flat

x = [1,[[2,3],4],5,[[[[[6]]]]]]
print(flatten_list_iterative(x))
```

## Topics

[[Recursion]]
