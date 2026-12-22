---
type: concept
subject: Calculus
---
# Taylor expansion (code)

Index: [[Mathematics/Calculus/index|Calculus]]

> [!abstract] ⁂
> Python code that sums the first $n$ terms of a [[Taylor and Maclaurin series|Taylor series]], $\sum_{i<n} \frac{f^{(i)}(a)}{i!}(x-a)^i$, computing the derivatives numerically with [[Central finite difference|central differences]]. For $e^x$ at $x = 1$ with 6 terms it gives about 2.7167 versus $e \approx 2.7183$. Higher numerical derivatives become noisy, so this is for illustration, not production use.

- Compute Taylor expansion of function $f$ around point $a$ up to $n$ terms.
- Approximate $n$th derivative using central differences.

![[taylor_exp.png|540]]
*Figure: Taylor polynomials of eˣ around a = 0: each added term fits the curve over a wider range. At x = 1 the first 6 terms (degree 5) give 2.7167, against e = 2.7183.*

## Code

```python
import math

def taylor_expansion(f, a, x, n):
    result = 0
    for i in range(n):
        term = (f(a) if i == 0 else derivative(f, a, i)) * ((x - a)**i) / math.factorial(i)
        result += term
    return result

def derivative(f, x, n, h=1e-5):
    if n == 0:
        return f(x)
    elif n == 1:
        return (f(x + h) - f(x - h)) / (2*h)
    else:
        return (derivative(f, x + h, n - 1, h) - derivative(f, x - h, n - 1, h)) / (2*h)

# Example: e^x
approx = taylor_expansion(math.exp, a=0, x=1, n=6)
print(f"Approximation of e^1 using 6 terms: {approx}")
print(f"Actual value: {math.e}")
```
