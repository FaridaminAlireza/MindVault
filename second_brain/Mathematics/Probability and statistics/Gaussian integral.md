---
type: concept
subject: Probability and statistics
---
# Gaussian integral

Index: [[Mathematics/Probability and statistics/index|Probability and statistics]]

![[gaussian_integral.png|640]]
*Figure: The Gaussian integral trick: square I, rename the second variable (x → y) to get a 2D integral of e^(−(x² + y²)), which is radially symmetric. In polar coordinates the area element r dr dθ makes it elementary: I² = π, so I = √π ≈ 1.7725.*

## Key idea

### Dummy variables in the Gaussian integral

Introducing another dummy variable when computing $I^2$ is completely valid and is one of the key mathematical tricks in the Gaussian integral proof.

We start with the one-dimensional integral:

$$I = \int_{-\infty}^{\infty} e^{-Bx^2}\,dx$$

This integral involves only one variable, $x$. Now we want to compute:

$$I^2 = \left(\int_{-\infty}^{\infty} e^{-Bx^2}\,dx\right)\left(\int_{-\infty}^{\infty} e^{-Bx^2}\,dx\right)$$

This is a product of two identical numbers.

To write this product as a double integral, we do the following step: introduce an independent dummy variable $y$ for the second copy:

$$I^2 = \left(\int e^{-Bx^2}\,dx\right)\left(\int e^{-By^2}\,dy\right)$$

> **Question:** Why are we allowed to do this?

---

#### Why it is legal to introduce a new variable

1. **Each integral is just a number.** Example: $(5)(5) = 25$. Writing 5 as $\int f(x)\,dx$ and the other 5 as $\int f(y)\,dy$ does not change the value.
2. **The variable inside an integral is a dummy variable**, meaning it has no meaning outside the integral.
   - $\int f(x)\,dx$
   - $\int f(u)\,du$
   - $\int f(y)\,dy$

   All represent the same number. The letter used is irrelevant.
3. **When multiplying two integrals, if we used $x$ in both, we would run into a logical problem:**
   $$\left(\int f(x)\,dx\right)\left(\int f(x)\,dx\right)$$
   This expression is ambiguous, because the $x$ in the first integral is not the same $x$ as in the second. Using distinct dummy variables avoids confusion.
4. **Using different dummy variables allows us to combine the integrals via Fubini's theorem:**
   $$\left(\int f(x)\,dx\right)\left(\int f(y)\,dy\right) = \iint f(x)\,f(y)\,dx\,dy$$
   This step requires $x$ and $y$ to be treated as independent variables.

---

#### A clear analogy

Think of it like this:

- $I$ = area under the curve of $e^{-Bx^2}$.
- $I^2$ = area × area = area of a rectangle.

To compute the area of that rectangle, you use two independent axes: $x$ and $y$. That is why a second variable is needed.

---

#### The key point

> You are NOT changing the mathematics. You are simply giving the two integrals different internal variable names so they can be combined.

In short:

- $x$ is just a placeholder inside the first integral
- $y$ is just a placeholder inside the second integral
- They are independent, so $\int f(x)\,dx$ and $\int f(y)\,dy$ represent the same number
- This allows rewriting the product as a double integral over $(x, y)$

---

#### Final form

$$I^2 = \iint e^{-B(x^2 + y^2)}\,dx\,dy$$

This is why the "dummy variable trick" is essential.

---

#### Q1. Why does "area × area = area of a rectangle"?

Let's say:

$$I = \int f(x)\,dx, \qquad J = \int g(y)\,dy$$

Think of $I$ and $J$ as pure numbers. Now imagine $I = A$ and $J = B$. Then $I \cdot J = A \cdot B$.

Now here is the key geometric fact: if you have a region on the x-axis of width $A$, and a region on the y-axis of height $B$, then in the xy-plane the rectangle they form has area:

$$\text{Area} = A \times B.$$

This is not a deep theorem — it's just the geometric definition of a rectangle: "width × height".

The Gaussian trick applies this idea:

- The first integral gives a "length" in the $x$ direction.
- The second integral gives a "length" in the $y$ direction.
- Multiply them → that is the area of a rectangular region.

We convert the product into a double integral because a double integral literally computes area in the xy-plane weighted by the function.

---

#### Q2. Does it matter if the functions are the same (f = g) or different (f ≠ g)?

**No** — the rule works in general, with same or different functions. Here is the rule:

$$\left(\int f(x)\,dx\right)\left(\int g(y)\,dy\right) = \iint f(x)\,g(y)\,dx\,dy$$

This is ALWAYS true as long as the integrals converge.

**Why?** Because the two variables $x$ and $y$ are independent, meaning:

- $f(x)$ does not depend on $y$
- $g(y)$ does not depend on $x$

So their product $f(x)g(y)$ is a function over the whole xy-plane.

**A simple example:** Let $\int_0^1 x\,dx = 1/2$ and $\int_0^2 y\,dy = 2$. Their product is $(1/2)(2) = 1$.

Now compute the double integral:

$$\int_0^1\int_0^2 xy\,dy\,dx = \int_0^1 x\left(\int_0^2 y\,dy\right)dx = \int_0^1 x \cdot 2\,dx = 2\int_0^1 x\,dx = 2(1/2) = 1$$

Same result.

This works regardless of whether the two functions are:

- the same ($f = g$)
- different ($f \ne g$)
- completely unrelated

> The key condition is **separability**: $f$ depends only on $x$, $g$ depends only on $y$.

#### Why it is important in the Gaussian proof

In the Gaussian proof, we have:

$$I = \int e^{-Bx^2}\,dx, \qquad I^2 = \left(\int e^{-Bx^2}\,dx\right)\left(\int e^{-By^2}\,dy\right)$$

We introduce a second variable $y$ so that the product becomes:

$$I^2 = \iint e^{-Bx^2}e^{-By^2}\,dx\,dy = \iint e^{-B(x^2 + y^2)}\,dx\,dy$$

Now it becomes a circularly symmetric 2D problem, which is easy to solve using polar coordinates.

---

#### Summary

1. **Area × area = area of rectangle** → because "rectangle area = width × height".
2. **The product-to-double-integral rule works for** → same functions ($f = g$) → different functions ($f \ne g$), as long as the variables are independent.
3. **Introducing a second variable (dummy variable) is legitimate**
   - → each integral is just a number
   - → dummy variables can be renamed freely
   - → separating variables allows conversion to a double integral.

## Proof / derivation

### Normal distribution and the Gaussian integral derivation

##### What is the Gaussian (Normal) Distribution?

The Gaussian distribution is a probability distribution:

$$f(x) = \frac{1}{\sqrt{2\pi\sigma^2}}\exp\left(-\frac{(x - \mu)^2}{2\sigma^2}\right)$$

- $\mu$ = mean (center)
- $\sigma^2$ = variance (spread)
- Bell-shaped curve: highest at $\mu$, decreases as you move away.

> **Intuition:** Many small independent effects add together, forming a bell curve.

**Example) Measurement errors:** $\mu = 0$ cm, $\sigma = 0.1$ cm

$$f(x) = \frac{1}{\sqrt{2\pi \cdot 0.1^2}}\exp\left(-\frac{x^2}{2 \cdot 0.1^2}\right)$$

- Most errors around 0, errors > 0.3 cm are rare.

---

##### Relation to RBF Kernel

**RBF kernel:** $K(x, y) = \exp(-\gamma\|x - y\|^2)$

**Similarity to Gaussian:**

- Gaussian: $\exp\left(-(x - \mu)^2 / (2\sigma^2)\right)$ → probability
- RBF kernel: $\exp\left(-\gamma(x - y)^2\right)$ → similarity

Both use squared distance inside an exponential → bell-shaped curve.

**In summary:**

| | Formula | Meaning |
|---|---|---|
| Gaussian PDF | $f(x) = \dfrac{1}{\sqrt{2\pi\sigma^2}}\exp\left(-\dfrac{(x - \mu)^2}{2\sigma^2}\right)$ | probability |
| RBF Kernel | $K(x, y) = \exp(-\gamma\|x - y\|^2)$ | similarity measure |

> **Key link:** Both have the Gaussian form $e^{-(\text{distance})^2}$.

---

#### Step-by-step derivation of the Gaussian integral

$$I = \int_{-\infty}^{\infty} e^{-Bx^2}\,dx$$

##### Prerequisites

1. **Improper integrals:** definition and how to evaluate limits of integrals on unbounded domains.
   - You must know how to write $\int_{-\infty}^{\infty} f(x)\,dx$ as $\lim_{R\to\infty}\int_{-R}^{R} f(x)\,dx$.
2. **Fubini/Tonelli theorem:**
   - **Tonelli:** if a function is nonnegative on a product domain, then the double integral equals the iterated integrals and we may interchange sums/limits/integrals.
   - **Fubini:** if the double integral of the absolute value is finite (absolute integrability), then iterated integrals equal the double integral and you may change the order of integration.
   - We will invoke Tonelli/Fubini to justify turning a product of integrals into a double integral and to swap integration order.
3. **Polar coordinates in the plane:**
   - The change of variables $(x, y) \to (r, \theta)$ with $x = r\cos\theta$, $y = r\sin\theta$.
   - Jacobian/differential area element: $dx\,dy = r\,dr\,d\theta$.
   - $r \ge 0$, $\theta \in [0, 2\pi)$.
   - You should be comfortable computing $\int_0^{2\pi} d\theta = 2\pi$.
4. **Basic 1D substitution rule:**
   - If $u = g(x)$ is differentiable and invertible on the domain, then $\int f(g(x))\,g'(x)\,dx = \int f(u)\,du$.
5. **Elementary integrals:**
   - $\int_0^{\infty} e^{-u}\,du = 1$.
   - Familiarity with square-root and properties of positive real numbers.

If any of these points feels shaky, review integration basics, change of variables, and Tonelli/Fubini before proceeding.

##### The problem and assumptions

We want to evaluate $I = \int_{-\infty}^{\infty} e^{-Bx^2}\,dx$.

Assume $B$ is a complex number with $\operatorname{Re}(B) > 0$, so that $e^{-Bx^2}$ decays for large $|x|$ and the integral converges absolutely. For most applied uses $B$ is a positive real number; from now on consider $B > 0$ (real) for simplicity — I will note where the complex-case difference appears.

---

##### Step-by-step derivation (classical method: square + polar)

**Step 1 — Square the integral.** $I$ is a single (real) number. Consider:

$$I^2 = \left(\int_{-\infty}^{\infty} e^{-Bx^2}\,dx\right)\left(\int_{-\infty}^{\infty} e^{-By^2}\,dy\right).$$

We introduced a second, independent dummy variable $y$ for the second factor. This is legitimate because each integral is just a number and dummy variable names do not matter.

**Step 2 — Write the product as a double integral.** Because $x$ and $y$ are independent and the integrand is nonnegative when $B > 0$, Tonelli's theorem applies and we may write:

$$I^2 = \int_{-\infty}^{\infty}\int_{-\infty}^{\infty} e^{-Bx^2}e^{-By^2}\,dx\,dy = \int_{-\infty}^{\infty}\int_{-\infty}^{\infty} e^{-B(x^2 + y^2)}\,dx\,dy.$$

This integral is over the whole plane $\mathbb{R}^2$.

**Step 3 — Change to polar coordinates.** Set $x = r\cos\theta$, $y = r\sin\theta$. Then $x^2 + y^2 = r^2$ and the area element $dx\,dy$ becomes $r\,dr\,d\theta$. The entire plane corresponds to $r \in [0, \infty)$, $\theta \in [0, 2\pi)$. Thus:

$$I^2 = \int_{\theta=0}^{2\pi}\int_{r=0}^{\infty} e^{-Br^2}\,r\,dr\,d\theta.$$

**Step 4 — Separate the θ integral and the r integral.** The integrand is independent of $\theta$, so integrate over $\theta$ first:

$$I^2 = \left(\int_0^{2\pi} d\theta\right)\left(\int_0^{\infty} r\,e^{-Br^2}\,dr\right) = 2\pi\int_0^{\infty} r\,e^{-Br^2}\,dr.$$

**Step 5 — Evaluate the r-integral by substitution.** Let $u = Br^2$. Then $du = 2Br\,dr$, so $r\,dr = du/(2B)$. When $r$ goes from 0 to ∞, $u$ goes from 0 to ∞. Therefore:

$$\int_0^{\infty} r\,e^{-Br^2}\,dr = \int_0^{\infty} e^{-u}\frac{1}{2B}\,du = \frac{1}{2B}\int_0^{\infty} e^{-u}\,du = \frac{1}{2B} \cdot 1 = \frac{1}{2B}.$$

**Step 6 — Combine the results.**

$$I^2 = 2\pi \cdot \frac{1}{2B} = \frac{\pi}{B}.$$

**Step 7 — Take the positive square root.** Since $I$ is a positive real number whenever $B > 0$, we take the positive square root:

$$I = \sqrt{\pi / B}.$$

So the final result is:

$$\boxed{\int_{-\infty}^{\infty} e^{-Bx^2}\,dx = \sqrt{\pi / B}} \qquad (\text{for real } B > 0).$$

> If $B$ is complex with $\operatorname{Re}(B) > 0$, the same identity holds but the square root is taken using the principal square root branch consistent with analytic continuation (the derivation requires slightly more care about contours, but the Tonelli/Fubini step uses absolute convergence because $\operatorname{Re}(B) > 0$).

---

##### Justifications

1. **Squaring is algebraically valid:** $I^2$ is the product of the two identical real numbers.
2. **Replacing the second integrand variable $x$ by $y$** is legitimate because the integration variable is a dummy symbol.
3. **Tonelli/Fubini justification:** for $B > 0$, the function $e^{-B(x^2 + y^2)}$ is nonnegative and integrable over $\mathbb{R}^2$; Tonelli guarantees that the double integral equals the iterated integrals and that we may form the double integral from the product of single integrals.
4. **Polar change-of-variables** is valid with Jacobian $r$ because the mapping $(r, \theta) \to (x, y)$ is smooth almost everywhere and covers the plane with $r \ge 0$, $\theta \in [0, 2\pi)$. Standard change-of-variables theorem for integrals supplies $dx\,dy = r\,dr\,d\theta$.
5. **u-substitution in the r-integral** is routine and justified since the substitution is monotone and differentiable on $[0, \infty)$.
6. **Taking the positive square root** is valid because each single integral is positive (integrand positive for all $x$ when $B > 0$).

##### Alternative view (product-of-1D integrals approach)

Instead of starting from $I$ and squaring, one can note directly:

$$\int_{-\infty}^{\infty} e^{-Bx^2}\,dx \cdot \int_{-\infty}^{\infty} e^{-By^2}\,dy = \iint_{\mathbb{R}^2} e^{-B(x^2+y^2)}\,dx\,dy$$

and then proceed with the polar calculation. This is the same as the previous approach but highlights that the double integral is separable into the product of one-dimensional integrals.

---

##### Extensions

**1. Standard Gaussian normalization (example).** For the standard normal probability density function

$$\varphi(x) = \frac{1}{\sqrt{2\pi\sigma^2}}\,e^{-(x-\mu)^2/(2\sigma^2)},$$

the normalization constant comes from the Gaussian integral. For $B = 1/(2\sigma^2)$ and centered at $\mu = 0$, we need

$$\int_{-\infty}^{\infty} e^{-x^2/(2\sigma^2)}\,dx = \sqrt{2\pi}\,\sigma.$$

*Proof:* set $B = 1/(2\sigma^2)$ in the main result: $\sqrt{\pi/B} = \sqrt{\pi \cdot 2\sigma^2} = \sqrt{2\pi}\,\sigma$.

**2. Multi-dimensional Gaussian ($n$ dimensions).** Let $x \in \mathbb{R}^n$ and consider $\int_{\mathbb{R}^n} e^{-B\|x\|^2}\,d^nx$. Because the integral factors in Cartesian coordinates or by using spherical coordinates, one gets:

$$\int_{\mathbb{R}^n} e^{-B\|x\|^2}\,d^nx = (\pi / B)^{n/2}.$$

For example, for $n = 2$ this gives $\pi/B$, consistent with $I^2$ above. For $n = 3$, the integral equals $(\pi/B)^{3/2}$, etc.

**3. Non-isotropic quadratic forms.** If the exponent is $-x^TAx$ with $A$ positive-definite symmetric matrix, then

$$\int_{\mathbb{R}^n} e^{-x^TAx}\,d^nx = \frac{\pi^{n/2}}{\sqrt{\det(A)}}.$$

This follows by diagonalizing $A$ and changing variables.

---

##### Summary

> Assuming $B$ is real and $B > 0$ (or complex with $\operatorname{Re}(B) > 0$),
> $$I = \int_{-\infty}^{\infty} e^{-Bx^2}\,dx = \sqrt{\pi/B}.$$
> **Justification:** square the integral, write the square as a double integral, convert to polar coordinates ($dx\,dy = r\,dr\,d\theta$), evaluate θ-integral to get $2\pi$, then evaluate radial integral by substitution $u = Br^2$ to obtain $I^2 = \pi/B$, and take positive square root.

---

##### 2D illustration showing the Gaussian PDF and RBF kernel intuitively

###### 1D Gaussian PDF (centered at 0)

```
f(x)
^
|        *
|       * *
|      *   *
|     *     *
|    *       *
|   *         *
|  *           *
+-----------------> x
 -3 -2 -1  0  1  2  3
```

- Peak at 0 (mean $\mu = 0$)
- Decays smoothly as $x$ moves away
- Represents probability density of a random variable

###### RBF Kernel (similarity to a point at 0)

```
K(x, 0)
^
|        *
|       * *
|      *   *
|     *     *
|    *       *
|   *         *
|  *           *
+-----------------> x
 -3 -2 -1  0  1  2  3
```

- Peak at $x = 0$ (point of reference)
- Decays with distance $\|x - 0\|$
- Represents similarity: closer points → higher value

###### Observation

- Shape is identical: bell curve
- Difference is meaning:
  - Gaussian PDF → probability density
  - RBF kernel → similarity measure
- Both use `exp(-distance^2 / scaling)` form

## Related

- [[Theory 01a - Proofs for note 1#5. A still bird's step is GPS noise: the ~3 m mode|A still bird's step is GPS noise - the ~3 m mode]]
