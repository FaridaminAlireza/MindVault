---
type: snippet
subject: Python snippets
---
# AST

Index: [[Programming/Python snippets/index|Python snippets index]]

> [!abstract] ⁂
> Before Python runs code, it parses the text into an **abstract syntax tree**: assignments, calls, loops and functions become nested node objects. With the `ast` module you can inspect that tree from Python. This is how linters, code formatters and tools that "understand" code work (see also [[CPython interpreter]]).
>
> The examples print the tree for a small expression and walk a tree to find function definitions.

An **Abstract Syntax Tree (AST)** is a tree representation of your code's structure, where each node represents a syntactic construct — like a function, loop, variable, or expression.

Python provides a built-in `ast` module.

## Example

### Example 1



## Code

```python
#  Abstract Syntax Tree (AST)
# a tree representation of your code’s structure,
# where each node represents a syntactic construct — 
# like a function, loop, variable, or expression.

# Python provides a built-in ast module.

# Ex1
import ast
source = "x = 1 + 2 * 3"
tree = ast.parse(source)
print(ast.dump(tree, indent=4))

# Ex2. Detect function definitions
import ast

code = """
def foo():
    return 42

x = lambda y: y*2
"""

tree = ast.parse(code)
for node in ast.walk(tree):
    if isinstance(node, ast.FunctionDef):
        print(f"Found function: {node.name}")
    if isinstance(node, ast.Lambda):
        print(f"Found lambda function: {node}")
```
