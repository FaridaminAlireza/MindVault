---
type: snippet
level: 2-core
subject: Mathematical algorithms
source: programming_cookbook/mathematical_alg/is_prime.py
tags: [programming/mathematical-alg, level/2-core]
---
# Primality test

Map: [[Mathematical algorithms (map)]] · Source: `programming_cookbook/mathematical_alg/is_prime.py`

> [!abstract] Overview *(added)*
> A number $n \ge 2$ is **prime** if its only divisors are 1 and itself. **Trial division** checks divisors from 2 up to $\sqrt{n}$: if $n = a \cdot b$ with $a \le b$, then $a \le \sqrt{n}$, so a divisor larger than $\sqrt{n}$ would always come with a smaller one already tested. The cost is $O(\sqrt{n})$ divisions, fine for small numbers; very large numbers use probabilistic tests such as Miller–Rabin.

## Code

```python
def is_prime(n):
    if n < 2:
        return False  # numbers less than 2 are not prime
    for i in range(2, int(n ** 0.5) + 1):  # check divisors up to sqrt(n)
        if n % i == 0:
            return False  # divisible by i → not prime
    return True

# Test
print(is_prime(7))   # True
print(is_prime(10))  # False
```
