---
type: concept
subject: Numerical methods
---
# Central finite difference

Index: [[Mathematics/Numerical methods/index|Numerical methods]]

> [!warning] ⁂ !
> Section 5: the left-hand sides are missing their divisors. They should read $\frac{f(x+h) - f(x)}{h} = f'(x) + \frac{h}{2}f''(x) + O(h^2)$ and $\frac{f(x+h) - f(x-h)}{2h} = f'(x) + \frac{h^2}{6}f'''(x) + O(h^4)$.

*Finite Differences, Central Differences, and Order of Accuracy*

---

![[finite_differences.png|540]]
*Figure: Finite differences for f(x) = sin x at x = 1, h = 0.6: forward (0.264) and backward (0.753) differences miss the true slope 0.540 by O(h); the central difference (0.508, dashed, parallel to the chord) misses it only by O(h²).*

## Key idea

### Section 1: The second finite difference

The second finite difference ($\Delta^2 f_i$) is a discrete analogue of the second derivative.

**Definition:** Delta squared $f_i$ is defined as

$$\Delta^2 f_i = f(x_i + h) - 2f(x_i) + f(x_i - h)$$

This quantity is called the **second central finite difference** of the function $f$ at the point $x_i$.

- It uses three points: left, center, and right
- It is a discrete approximation of the second derivative $f''(x_i)$
- It measures curvature (how much the function bends)

| Function | $\Delta^2 f_i$ |
|---|---|
| linear | $= 0$ |
| convex (curving upward) | $> 0$ |
| concave (curving downward) | $< 0$ |

---

### Section 4: What is the Central Difference Method

**Definition:** The central difference method approximates derivatives using points on both sides of $x_i$.

**First derivative (central difference):**

$$f'(x_i) \approx \frac{f(x_i + h) - f(x_i - h)}{2h}$$

**Second derivative (central difference):**

$$f''(x_i) \approx \frac{f(x_i + h) - 2f(x_i) + f(x_i - h)}{h^2}$$

**Why "central"?**

- $x_i$ is the center point
- The stencil is symmetric around $x_i$

This symmetry causes cancellation of odd error terms and improves accuracy.

---

### Section 5: Comparison with Forward and Backward Differences

**Forward difference (first derivative):**

$$\frac{f(x_i + h) - f(x_i)}{h}$$

Taylor expansion gives:

$$f(x_i + h) = f'(x_i) + \frac{h}{2}f''(x_i) + O(h^2)$$

Error order: $O(h)$

**Backward difference (first derivative):**

$$\frac{f(x_i) - f(x_i - h)}{h}$$

Error order: $O(h)$

**Central difference (first derivative):**

$$\frac{f(x_i + h) - f(x_i - h)}{2h}$$

Taylor expansion gives:

$$f(x+h) - f(x-h) = f'(x_i) + \frac{h^2}{6}f'''(x_i) + O(h^4)$$

Error order: $O(h^2)$

**Summary table:**

| Method | Accuracy |
|---|---|
| Forward difference | first-order accurate |
| Backward difference | first-order accurate |
| Central difference | second-order accurate |

---

### Section 6: First Derivative representation (Δ fᵢ)

**Definition of derivative:** $f'(x)$ is defined as the limit as $h$ goes to zero of

$$\frac{f(x + h) - f(x)}{h}$$

**Finite differences:**

- Replace the limit with a small but finite $h$
- This gives an approximation instead of the exact derivative

**Discrete grid:** $x_i = x_0 + ih$, $f_i = f(x_i)$

- **Forward difference:** $\Delta f_i = f_{i+1} - f_i$
- **Central difference:** $\Delta f_i = f_{i+1} - f_{i-1}$

**Relation to derivative:** $\Delta f_i$ is proportional to $h$ times $f'(x_i)$. As $h$ goes to zero: finite difference → exact derivative.

> Thus: Finite differences are discrete versions of derivatives.

---

### Section 7: Relation Between First and Second Differences

- First difference measures slope.
- Second difference measures change in slope.

**Discrete analogy:** Second difference = difference of first differences

$$\Delta^2 f_i = (f_{i+1} - f_i) - (f_i - f_{i-1})$$

This mirrors calculus: Second derivative = derivative of first derivative

---

### Section 9: Final Points

- Finite differences converge to derivatives as $h \to 0$
- This framework is fundamental in numerical analysis, PDEs, and physics

**Connection to:**

- Formal consistency and convergence proofs
- Discrete Laplacian in multiple dimensions
- Stability analysis
- Connection to PDE solvers

## Example

### Section 8: Example

Let $f(x) = x^2$. Compute:

$$f(x_i + h) = (x_i + h)^2, \qquad f(x_i - h) = (x_i - h)^2$$

$$\Delta^2 f_i = (x_i + h)^2 - 2x_i^2 + (x_i - h)^2 = 2h^2$$

Divide by $h^2$: $= 2$, which is exactly $f''(x) = 2$.

> The method is exact for quadratic polynomials.

## Proof / derivation

### Section 2: Derivation of Δ² fᵢ Using Taylor Expansion

**Step 1: Taylor expansion of $f(x_i + h)$**

$$f(x_i + h) = f(x_i) + h f'(x_i) + \frac{h^2}{2}f''(x_i) + \frac{h^3}{6}f'''(x_i) + \frac{h^4}{24}f''''(x_i) + \text{higher order terms}$$

**Step 2: Taylor expansion of $f(x_i - h)$**

$$f(x_i - h) = f(x_i) - h f'(x_i) + \frac{h^2}{2}f''(x_i) - \frac{h^3}{6}f'''(x_i) + \frac{h^4}{24}f''''(x_i) - \text{higher order terms}$$

**Step 3: Add the two expansions**

$$f(x_i + h) + f(x_i - h) = 2f(x_i) + h^2 f''(x_i) + \frac{h^4}{12}f''''(x_i) + \text{higher order terms}$$

Odd powers of $h$ cancel because of symmetry.

**Step 4: Subtract $2f(x_i)$**

$$f(x_i + h) - 2f(x_i) + f(x_i - h) = h^2 f''(x_i) + \frac{h^4}{12}f''''(x_i) + \text{higher order terms}$$

**Step 5: Divide by $h^2$**

$$\frac{f(x_i + h) - 2f(x_i) + f(x_i - h)}{h^2} = f''(x_i) + \frac{h^2}{12}f^{(4)}(x_i) + \dots$$

> **Conclusion:** The finite difference approximation equals the true second derivative plus an error proportional to $h^2$. The error is $O(h^2)$, meaning that the error shrinks proportionally to $h$ squared as $h$ goes to zero.

**Derivation of the error:**

- The Taylor expansion contains powers of $h$
- Because the stencil is symmetric, all odd powers of $h$ cancel
- The first non-zero error term comes from $h^4$
- After dividing by $h^2$, the leading error term is proportional to $h^2$

This is why the method is called **second-order accurate**.

---
