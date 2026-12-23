---
type: snippet
subject: Mathematical algorithms
---
# Fast power

Index: [[Programming/Mathematical algorithms/index|Mathematical algorithms]]

> **Dynamic programming (DP)** is used when:
> - A problem has overlapping subproblems (the same computation occurs multiple times).
> - You store results of subproblems (memoization or tabulation) to avoid recomputation.

> [!abstract] ⁂
> **Fast power** computes $b^e$ by splitting the exponent: $b^e = b^{\lfloor e/2 \rfloor} \cdot b^{\lceil e/2 \rceil}$. Storing the results (memoization) means each distinct exponent is computed once, so only about $\log_2 e$ distinct subproblems appear instead of $e - 1$ multiplications. The usual iterative version is *exponentiation by squaring*: $b^e = (b^{e/2})^2$ for even $e$, $b \cdot b^{e-1}$ for odd $e$. See also [[How computers compute roots and powers]].

## Code

```python
# Dynamic programming (DP) is used when:
# A problem has overlapping subproblems (the same computation occurs multiple times).
# You store results of subproblems (memoization or tabulation) to avoid recomputation.

def power_dp(base, exp, memo=None):  # ⁂✓
    if memo is None:
        memo = {}  # a fresh cache for each top-level call
    if (base, exp) in memo:
        return memo[(base, exp)]
    if exp == 0:
        result = 1
    elif exp == 1:
        result = base
    else:
        first_exp = exp // 2
        second_exp = exp - first_exp
        result = power_dp(base, first_exp, memo) * power_dp(base, second_exp, memo)  # ⁂✓
    memo[(base, exp)] = result
    return result
```
