---
type: snippet
level: 2-core
subject: Greedy algorithms
source: programming_cookbook/greedy/min_coin_change.py
tags: [programming/greedy, level/2-core]
---
# Min coin change

Map: [[Greedy algorithms (map)]] · Source: `programming_cookbook/greedy/min_coin_change.py`

> [!abstract] Overview *(added)*
> **Coin change, greedy version:** to pay an amount with as few coins as possible, repeatedly take the largest coin that still fits. For "canonical" coin systems such as 25/10/5/1 this gives the optimal answer (63 = 2×25 + 1×10 + 3×1, six coins).
>
> Greedy is **not always optimal**: with coins [1, 3, 4] and amount 6, greedy takes 4+1+1 (three coins) but 3+3 (two coins) is better. The general case needs dynamic programming — see [[Min coin change (dynamic programming)]] and [[Greedy approach]].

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

## Topics

[[Algorithm complexity]] · [[Greedy algorithms]] · [[Sorting algorithms]]
