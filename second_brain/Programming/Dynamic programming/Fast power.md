---
type: snippet
level: 2-core
subject: Dynamic programming
source: programming_cookbook/dynamic_pr/power.py
tags: [programming/dynamic-pr, level/2-core]
---
# Fast power

Map: [[Dynamic programming (map)]] · Source: `programming_cookbook/dynamic_pr/power.py`

> [!abstract] Overview *(added)*
> **Fast power** computes $b^e$ by splitting the exponent: $b^e = b^{\lfloor e/2 \rfloor} \cdot b^{\lceil e/2 \rceil}$. Storing the results (memoization) means each distinct exponent is computed once, so only about $\log_2 e$ distinct subproblems appear instead of $e - 1$ multiplications. The usual iterative version is *exponentiation by squaring*: $b^e = (b^{e/2})^2$ for even $e$, $b \cdot b^{e-1}$ for odd $e$. See also [[How computers compute roots and powers]].

> [!warning] Check *(added)*
> `memo` is keyed only by the exponent, and it is a global dictionary. After `power_dp(2, 10)`, a call `power_dp(3, 10)` returns the cached $2^{10} = 1024$. Key the cache by `(base, exp)` or create the memo inside the function. Also `exp == 0` is not handled (it recurses forever).

> **Dynamic programming (DP)** is used when:
> - A problem has overlapping subproblems (the same computation occurs multiple times).
> - You store results of subproblems (memoization or tabulation) to avoid recomputation.

## Code

```python
# Dynamic programming (DP) is used when:
# A problem has overlapping subproblems (the same computation occurs multiple times).
# You store results of subproblems (memoization or tabulation) to avoid recomputation.

memo = {}
def power_dp(base, exp):
    if exp in memo:
        return memo[exp]
    if exp == 1:
        result = base
    else:
        first_exp = exp // 2
        second_exp = exp - first_exp
        result = power_dp(base, first_exp) * power_dp(base, second_exp)
    memo[exp] = result
    return result
```

## Topics

[[Dynamic programming]]
