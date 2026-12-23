---
type: snippet
subject: Hash tables and prefix sums
---
# 2D prefix sum

Index: [[Programming/Hash tables and prefix sums/index|Hash tables and prefix sums]]

> [!abstract] ⁂
> A **2D prefix sum** (also called a summed-area table or *integral image*) stores, for every cell $(i, j)$, the sum of all values in the rectangle from $(0,0)$ to $(i,j)$:
>
> $$P[i][j] = A[i][j] + P[i-1][j] + P[i][j-1] - P[i-1][j-1]$$
>
> After one $O(NM)$ pass, the sum of any rectangle needs only four lookups:
>
> $$\text{sum} = P[x_2][y_2] - P[x_1-1][y_2] - P[x_2][y_1-1] + P[x_1-1][y_1-1]$$
>
> It is the 2D version of [[Prefix sum]] and is used in image processing to compute box filters quickly.

![[prefix_sum_2d.png|440]]
*Figure: Rectangle query with a 2D prefix sum: take the big rectangle from the origin to the query's far corner (blue outline), subtract the strip to the left and the strip below (red), and add back their overlap at the origin corner, which was subtracted twice. Four lookups, O(1) per query.*

## Code

```python
# Build a prefix table padded with one row and one column of zeros,  # ⁂✓
# so P[i+1][j+1] = sum of grid[0..i][0..j] and no boundary checks are needed.
def build_prefix(grid):
    n, m = len(grid), len(grid[0])
    P = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n):
        for j in range(m):
            P[i + 1][j + 1] = grid[i][j] + P[i][j + 1] + P[i + 1][j] - P[i][j]
    return P

grid = [[1, 0, 0, 0],  # ⁂✓
        [0, 0, 0, 0],
        [0, 0, 0, 5]]
P = build_prefix(grid)

#Applications:
# 1. Sum of any submatrix
# Sum of the rectangle from (x1, y1) to (x2, y2), corners included, in O(1)
def rect_sum(P, x1, y1, x2, y2):
    return P[x2 + 1][y2 + 1] - P[x1][y2 + 1] - P[x2 + 1][y1] + P[x1][y1]

print(rect_sum(P, 0, 0, 2, 3))  # whole grid: 6
print(rect_sum(P, 1, 1, 2, 3))  # bottom-right block: 5

# 2. Image processing (Integral Images)
# Compute sum of pixel intensities in a region
pixels = [[1,2,3],[4,5,6],[7,8,9]]
prefix = [[0]*len(pixels[0]) for _ in pixels]
for i in range(len(pixels)):
    for j in range(len(pixels[0])):
        prefix[i][j] = (
            pixels[i][j] + 
            (prefix[i-1][j] if i>0 else 0) +
            (prefix[i][j-1] if j>0 else 0) - 
            (prefix[i-1][j-1] if i>0 and j>0 else 0)
        )

# 3. Counting occurrences in a grid
# Count number of cells with value=1 in a rectangle
binary_grid = [[1,0,1],[0,1,0],[1,0,1]]
prefix = [[0]*len(binary_grid[0]) for _ in binary_grid]
# Build prefix as above
# Then use same formula as sum_rect

# 4. Maximum sum submatrix
# For each rectangle (i,j)->(k,l), compute sum using 2D prefix
# Keep track of max_sum

# 5. Dynamic range updates / queries
# Using 2D prefix sums as part of 2D Fenwick Tree or BIT
# After preprocessing, queries over rectangles in O(1)

# 6. Path and obstacle problems
# Count obstacles in a rectangular region of a map
# Convert obstacles to 1, empty cells to 0, then use prefix sum formula

# 7. Heatmaps / statistical grids
# Compute total/average value in a rectangular region
# Example: prefix sum of population density grid
# Then average = sum_rect / area
```
