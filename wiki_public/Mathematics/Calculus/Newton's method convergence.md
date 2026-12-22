---
type: concept
level: 3-advanced
subject: Calculus
source: mathematical_concepts/calc_newton_method_convergence.py
tags: [math/calculus, level/3-advanced]
---
# Newton's method convergence

Map: [[Calculus (map)]] · Source: `mathematical_concepts/calc_newton_method_convergence.py`

![[newton_method.png|560]]
*Figure: Newton's method on f(x) = x² − 2 from x₀ = 3: each tangent meets the axis closer to √2 (3 → 1.8333 → 1.4621 → 1.4150), the number of correct digits roughly doubling per step.*


*Newton-Raphson Method and Convergence Analysis*

**1. Newton-Raphson Iteration:**

$$x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}$$

**2. Fixed-Point Form:**

$$x_{n+1} = g(x_n), \quad \text{where } g(x) = x - \frac{f(x)}{f'(x)}$$

**3. Define Error:**

$$e_n = x_n - \alpha \quad (\alpha \text{ is the root where } f(\alpha) = 0)$$

**4. Taylor Expansion of $g(x)$ around root $\alpha$:**

$$g(x_n) = g(\alpha + e_n) = g(\alpha) + g'(\alpha)e_n + \frac{g''(\alpha)}{2}e_n^2 + \frac{g'''(\alpha)}{6}e_n^3 + \dots$$

Since $g(\alpha) = \alpha$:

$$e_{n+1} = x_{n+1} - \alpha = g'(\alpha)e_n + \frac{g''(\alpha)}{2}e_n^2 + \frac{g'''(\alpha)}{6}e_n^3 + \dots$$

**5. First Derivative $g'(x)$:**

$$g'(x) = 1 - \frac{f'(x)f'(x) - f(x)f''(x)}{(f'(x))^2} = \frac{f(x)f''(x)}{(f'(x))^2}$$

At $x = \alpha$: $g'(\alpha) = 0$

**6. Implication of $g'(\alpha) = 0$:** Linear term in error vanishes ⇒ quadratic convergence

**7. Second Derivative $g''(\alpha)$:** $g''(\alpha)$ controls the constant factor in quadratic convergence

**8. Third Derivative $g'''(\alpha)$:** $g'''(\alpha)$ affects higher-order error terms for precise analysis

**9. Error Iteration Summary:**

$$e_{n+1} = g'(\alpha)e_n + \frac{g''(\alpha)}{2}e_n^2 + \frac{g'''(\alpha)}{6}e_n^3 + \dots$$

For Newton-Raphson, $e_{n+1} \sim \frac{g''(\alpha)}{2}e_n^2$ (quadratic)

**10. Convergence Insights:**

| Condition | Meaning |
|---|---|
| $g'(\alpha) < 1$ | linear convergence |
| $g'(\alpha) = 0$ | quadratic convergence |
| $g''(\alpha)$ | gives proportionality of error shrinkage |
| $g'''(\alpha)$ | shows higher-order corrections |

**11. Summary:**

> Newton-Raphson is very fast near the root due to quadratic convergence. Evaluating $g', g'', g'''$ at the root explains convergence speed and error behavior. Choosing a good initial guess ensures convergence.

## Topics

[[Derivative]] · [[Newton's method]]
