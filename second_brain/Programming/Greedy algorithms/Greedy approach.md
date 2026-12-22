---
type: concept
level: 1-foundation
subject: Greedy algorithms
source: programming_cookbook/greedy/greedy_approach.txt
tags: [programming/greedy, level/1-foundation]
---
# Greedy approach

Map: [[Greedy algorithms (map)]] · Source: `programming_cookbook/greedy/greedy_approach.txt`

> [!abstract] Overview *(added)*
> A greedy algorithm never reconsiders a choice, which makes it simple and fast — but it is only correct when the problem has the two properties described below. When it doesn't, [[Top-down vs bottom-up|dynamic programming]] is usually the alternative (compare the greedy and DP versions of coin change: [[Min coin change]], [[Min coin change (dynamic programming)]]).

## 1. Definition

A **greedy algorithm** is a problem-solving approach that makes the locally optimal choice at each step with the hope that it will lead to a globally optimal solution.

| Term | Meaning |
|---|---|
| Locally optimal choice | The best choice available right now. |
| Globally optimal solution | The best overall solution for the entire problem. |

## 2. Properties

**Greedy-choice property:** Choosing locally optimal solutions leads to a global optimum.

- Example: Coin Change (if denominations allow it) — always take the largest coin ≤ remaining amount.

**Optimal substructure:** Problem can be broken into smaller subproblems, and solutions to subproblems help solve the bigger problem.

- Example: [[Minimum spanning tree]] (MST), [[Activity selection|activity selection problem]].

## 3. Typical steps in a greedy algorithm

1. Sort or prioritize options if needed (e.g., by value/weight ratio).
2. Iterate through choices in order of priority.
3. Make the best local choice at each step.
4. Check constraints (e.g., capacity, non-overlapping activities).
5. Stop when done or when no more valid choices exist.

## Topics

[[Greedy algorithms]] · [[Sorting algorithms]] · [[Trees]]
