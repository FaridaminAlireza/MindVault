---
type: snippet
level: 2-core
subject: Array and sequence problems
source: programming_cookbook/sequence/trapping_rain_water.py
tags: [programming/sequence, level/2-core]
---
# Trapping rain water

Map: [[Array and sequence problems (map)]] · Source: `programming_cookbook/sequence/trapping_rain_water.py`

> [!abstract] Overview *(added)*
> The water above bar $i$ is limited by the **lower of the tallest bars to its left and right**, minus its own height. Precomputing left and right maxima gives an $O(n)$ solution with $O(n)$ memory; a two-pointer version needs only $O(1)$ memory. Related: [[Container with most water]].

## Problem

Given an array `height[]` representing the height of bars, compute how much water can be trapped after raining.

- Each bar has width 1.
- Water is trapped between bars.

## Intuition for the solution

> At any point: the amount of trapped water depends on the smaller of the two maxes seen from left and right.

$$\text{water}[i] = \min(\text{maxLeft}[i], \text{maxRight}[i]) - \text{height}[i]$$

## Code

```python
# Given an array height[] representing the height of bars,
# compute how much water can be trapped after raining.
# Each bar has width 1.
# Water is trapped between bars.

# Intuition for the solution:
# At any point: The amount of trapped water depends
#  on the smaller of the two maxes seen from left and right.

def trap_rain_water(height):
    arr_L = [0] * len(height)
    max_so_far = 0
    for i in range(1, len(height)):
        max_so_far = max(height[i-1], max_so_far)
        arr_L[i] = max_so_far

    arr_R = [0] * len(height)
    max_so_far = 0
    for i in range(len(height)-2, -1, -1):
        max_so_far = max(height[i+1], max_so_far)
        arr_R[i] = max_so_far

    total_water = 0 
    for i in range(len(height)):
        total_water +=  max(0, min(arr_L[i], arr_R[i]) - height[i])

    return total_water

heights = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
print(trap_rain_water(heights))

# Time complexity: O(n)
# Space complexity: O(n)
```

## Topics

[[Algorithm complexity]]
