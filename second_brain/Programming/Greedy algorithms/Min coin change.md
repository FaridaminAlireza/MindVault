---
type: snippet
subject: Greedy algorithms
---
# Min coin change

Index: [[Programming/Greedy algorithms/index|Greedy algorithms]]

> [!abstract] ⁂
> **Coin change, greedy version:** to pay an amount with as few coins as possible, repeatedly take the largest coin that still fits. For "canonical" coin systems such as 25/10/5/1 this gives the optimal answer (63 = 2×25 + 1×10 + 3×1, six coins).
>
> Greedy is **not always optimal**: with coins [1, 3, 4] and amount 6, greedy takes 4+1+1 (three coins) but 3+3 (two coins) is better. The general case needs dynamic programming — see [[Min coin change (dynamic programming)]] and [[Greedy approach]].

![[coin_change_dp.png|540]]
*Figure: Minimum coin change with coins [1, 3, 4] and target 6: dp[x] = 1 + min over coins of dp[x − coin], starting from dp[0] = 0. dp[6] = 2, and following the choices back (red arrows) gives 3 + 3; greedy would take 4 + 1 + 1, three coins.*

## Code

```python
def greedy_coin_change(coins, amount):
    coins.sort(reverse=True)
    count = 0
    used = []
    for coin in coins:
        if amount >= coin:
            num = amount // coin
            count += num
            used.append((coin, num))
            amount -= coin * num
    if amount != 0:
        return -1, []
    return count, used

# Example usage
coins = [25, 10, 5, 1]
amount = 63
count, used_coins = greedy_coin_change(coins, amount)
print("Minimum coins:", count)
print("Coins used:", used_coins)

# Time complexity: O(n)
# Space complexity O(n)
```
