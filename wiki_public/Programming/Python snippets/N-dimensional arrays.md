---
type: snippet
subject: Python snippets
---
# N-dimensional arrays

Index: [[Programming/Python snippets/index|Python snippets]]

> [!abstract] ⁂
> A 2D (or higher) array can be stored in Python in three common ways, shown below:
>
> 1. a **NumPy array**, indexed as `arr[i, j]`: fast, one data type, vectorized maths (see [[Numpy arrays]]);
> 2. a **list of lists**, indexed as `arr[i][j]`: flexible but slow for numeric work;
> 3. a **small wrapper class** that defines `__getitem__` so a list of lists can also be indexed as `arr[i, j]` (see [[Dunder methods]]).

With Numpy array

![[ndarray_axes.png|520]]
*Figure: A 3 × 4 NumPy array: arr[i, j] picks row i (axis 0) and column j (axis 1). Reducing along an axis collapses it: arr.sum(axis=0) gives one total per column (green), arr.sum(axis=1) one per row (red).*

## Code

```python
# With Numpy array
import numpy as np
arr = np.array([[1, 2, 3], [4, 5, 6]])
print(arr[0,1])  #returns 2


# With List:
arr2d = [
    [1, 2, 3],
    [4, 5, 6]
]

print(arr2d[0][1]) # returns 2


# With a wrapper class:
class Matrix:
    def __init__(self, data):
        self.data = data
    def __getitem__(self, indices):
        i, j = indices
        return self.data[i][j]

arr = Matrix([[1,2,3],[4,5,6]])
print(arr[0,1])  # returns 2
```
