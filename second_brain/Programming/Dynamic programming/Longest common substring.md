---
type: snippet
subject: Dynamic programming
---
# Longest common substring

Index: [[Programming/Dynamic programming/index|Dynamic programming]]

> [!abstract] ⁂
> A **substring** is contiguous (unlike a *subsequence*). Dynamic programming: let $dp[i][j]$ be the length of the longest common substring that **ends** at `S1[i]` and `S2[j]`. If the characters match, $dp[i][j] = 1 + dp[i-1][j-1]$; otherwise it is 0. The largest entry gives the length, and its position gives the substring. Time and memory $O(nm)$.
>
> Note: the function is named `LCS`, which usually means longest common *subsequence*, a different problem.

![[lcs_substring_table.png|400]]
*Figure: Longest common substring of "ABABC" and "BABCA": dp[i][j] is the length of the common substring ending at both characters — 1 + the diagonal value on a match, otherwise 0. The largest entry, 4, ends the answer "BABC" (its diagonal run is in bold).*

## Key idea

### Problem

Given two strings:

- `S1` of length $n$
- `S2` of length $m$

Find the longest substring that appears in both `S1` and `S2`.

## Code

```python
# Given two strings:
# S1 of length n
# S2 of length m
# Find the longest substring that appears in both S1 and S2.

def LCS(str1, str2):
    dp = [[0] * (len(str2) + 1 )  for _ in range(1+len(str1))] 
    max_length = 0
    max_index = ()
    for row in range(len(str1)):
        for col in range(len(str2)):
            if str1[row] == str2[col]:
                dp[row][col] = 1 +  dp[row-1][col-1]

                if dp[row][col] > max_length:
                    max_length =  dp[row][col]
                    max_index = (row,col)

    return max_length, str1[max_index[0] - max_length +1: max_index[0]+1]

s1 = "abcdf"
s2 = "zbcdf"
print(LCS(s1,s2))


# Time complexity: O(n × m)
# We must compare every pair of positions from s1 and s2.

# Space complexity: O(min(n, m))
# Only two rows are stored at a time 
# (current + previous), instead of the full DP table.

# Approach:
# Track the length of the longest common substring ending at s1[i] and s2[j]:
# If characters match, extend from the stored result at (i-1,j-1) + 1.
# If characters don’t match, reset to 0 (because substring must be contiguous).
# Keep a global maximum and remember the ending index in s1 (or s2).
# After filling the table, slice the substring from s1 using
#  the ending index and maximum length.
```
