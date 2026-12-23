---
type: snippet
subject: Array and sequence problems
---
# Largest rectangle in histogram

Index: [[Programming/Array and sequence problems/index|Array and sequence problems]]

> [!abstract] ⁂
> The brute force tries every pair of bars ($O(n^2)$). The standard $O(n)$ solution keeps a **stack of bar indices with increasing heights**: when a lower bar arrives, the taller bars on the stack can no longer extend to the right, so their largest rectangle (height × width to the previous lower bar) is computed and they are popped. Related: [[Trapping rain water]].

![[largest_rectangle.png|500]]
*Figure: Largest rectangle in the histogram [2, 1, 5, 6, 2, 3]: bars 2 to 3 share height 5, giving area 10. The monotonic-stack solution finds it by popping a bar when a lower one arrives; the popped bar's rectangle extends from the bar below it on the stack to the current index.*

## Key idea

### Problem

You are given an array of integers `heights[]` representing the height of bars in a histogram. Each bar has a width of 1. Your task is to find the area of the largest rectangle that can be formed within the histogram.

**Example:** `heights = [2, 1, 5, 6, 2, 3]` → Output: `10`

### Approach

Approach using a **monotonic stack**: keep the indices of bars in increasing height. When a lower bar arrives, each taller bar on the stack can no longer extend to the right, so pop it and compute its rectangle: its height times the width between the bar below it on the stack and the current index. Each bar is pushed and popped once, so the whole scan is $O(n)$. ⁂✓

## Code

```python
# You are given an array of integers heights[] representing
# the height of bars in a histogram. Each bar has a width of 1.
# Your task is to find the area of the largest rectangle that can
# be formed within the histogram.

# Ex heights = [2, 1, 5, 6, 2, 3] Output: 10

# Approach using a monotonic stack, O(n)  # ⁂✓
def find_largest_rect_area(heights):
    max_area = 0
    stack = []  # indices of bars with increasing heights
    for i, h in enumerate(heights + [0]):  # the 0 at the end empties the stack
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]
            # the popped bar extends left to the bar now on top of the stack
            # and right up to (not including) bar i
            left = stack[-1] + 1 if stack else 0
            max_area = max(max_area, height * (i - left))
        stack.append(i)
    return max_area

print(find_largest_rect_area([2, 1, 5, 6, 2, 3]))     # 10  # ⁂✓
print(find_largest_rect_area([6, 2, 5, 4, 5, 1, 6]))  # 12
```
