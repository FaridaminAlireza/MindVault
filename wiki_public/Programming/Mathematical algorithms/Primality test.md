---
type: snippet
subject: Mathematical algorithms
---
# Primality test

Index: [[Programming/Mathematical algorithms/index|Mathematical algorithms]]

> [!abstract] ⁂
> A number $n \ge 2$ is **prime** if its only divisors are 1 and itself. **Trial division** checks divisors from 2 up to $\sqrt{n}$: if $n = a \cdot b$ with $a \le b$, then $a \le \sqrt{n}$, so a divisor larger than $\sqrt{n}$ would always come with a smaller one already tested. The cost is $O(\sqrt{n})$ divisions, fine for small numbers; very large numbers use probabilistic tests such as Miller–Rabin.

![[divisor_pairs.png|480]]
*Figure: Why trial division can stop at √n: the divisors of 36 come in pairs a × b = 36 (1×36, 2×18, 3×12, 4×9, 6×6), and in each pair the smaller one is at most √36 = 6. If no divisor up to √n is found, n is prime.*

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
