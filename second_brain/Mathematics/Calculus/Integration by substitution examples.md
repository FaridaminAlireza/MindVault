---
type: concept
subject: Calculus
---
# Integration by substitution examples

Index: [[Mathematics/Calculus/index|Calculus index]]

## Example

### Substitution example

*Substitution example for integrals with $\sqrt{a^2 - x^2}$*

#### 1. Recognizing the pattern

When an integral contains $\sqrt{a^2 - x^2}$, this matches the trigonometric identity:

$$\sin^2\theta + \cos^2\theta = 1$$

Rewriting:

$$1 - \sin^2\theta = \cos^2\theta$$

So we choose the substitution:

$$x = a\sin\theta$$

---

#### 2. Example integral

Compute:

$$\int \sqrt{a^2 - x^2}\,dx$$

---

#### 3. Perform the substitution

**Step 1: Substitute $x$** — $x = a\sin\theta$

**Step 2: Differentiate $x$** — $dx = a\cos\theta\,d\theta$

**Step 3: Substitute inside the square root**

$$
\begin{aligned}
\sqrt{a^2 - x^2} &= \sqrt{a^2 - a^2\sin^2\theta} \\
&= \sqrt{a^2(1 - \sin^2\theta)} \\
&= \sqrt{a^2\cos^2\theta} \\
&= a\cos\theta
\end{aligned}
$$

---

#### 4. Rewrite the integral ∫ √(a² − x²) dx

- $\sqrt{a^2 - x^2} = a\cos\theta$
- $dx = a\cos\theta\,d\theta$
- $\displaystyle\int \sqrt{a^2 - x^2}\,dx = \int (a\cos\theta)(a\cos\theta\,d\theta) = \int a^2\cos^2\theta\,d\theta$

---

#### 5. Simplify the integral

Use the identity:

$$\cos^2\theta = \frac{1 + \cos 2\theta}{2}$$

So:

$$\int a^2\cos^2\theta\,d\theta = \frac{a^2}{2}\int (1 + \cos 2\theta)\,d\theta = \frac{a^2}{2}\left(\theta + \frac{\sin 2\theta}{2}\right) + C$$

---

#### 6. Convert back to x

From the substitution:

$$x = a\sin\theta, \qquad \theta = \arcsin(x / a)$$

Also:

$$\sin 2\theta = 2\sin\theta\cos\theta$$

$$\sin\theta = x / a, \qquad \cos\theta = \frac{\sqrt{a^2 - x^2}}{a}$$

So:

$$\sin 2\theta = \frac{2x\sqrt{a^2 - x^2}}{a^2}$$

---

#### 7. Final answer

Replacing in the result:

- $\sin 2\theta = \dfrac{2x\sqrt{a^2 - x^2}}{a^2}$
- $\theta = \arcsin(x / a)$

$$\int \sqrt{a^2 - x^2}\,dx = \frac{a^2}{2}\left(\theta + \frac{\sin 2\theta}{2}\right) + C = \frac{a^2}{2}\arcsin(x/a) + \frac{x}{2}\sqrt{a^2 - x^2} + C$$

---

#### 8. Useful substitution rules

| Integrand contains | Substitution |
|---|---|
| $\sqrt{a^2 - x^2}$ | $x = a\sin\theta$ |
| $\sqrt{a^2 + x^2}$ | $x = a\tan\theta$ |
| $\sqrt{x^2 - a^2}$ | $x = a\sec\theta$ |

### Hyperbolic substitution example

> [!warning] ⁂ !
> In the source, the signs in both final answers had turned into bullet marks. They were restored as the standard results $+\tfrac{a^2}{2}\operatorname{arcsinh}(x/a) + C$ and $-\tfrac{a^2}{2}\operatorname{arccosh}(x/a) + C$; please check against your book.

*Hyperbolic substitution — step by step example*

Hyperbolic substitution is useful for integrals involving expressions like:

$$\sqrt{x^2 + a^2}, \qquad \sqrt{x^2 - a^2}$$

It works because hyperbolic functions have identities very similar to trigonometric ones.

---

#### 1. Key hyperbolic identities

$$\cosh^2 t - \sinh^2 t = 1$$

From this we get:

$$1 + \sinh^2 t = \cosh^2 t, \qquad \cosh^2 t - 1 = \sinh^2 t$$

---

#### 2. When to use each substitution

| If the integrand contains | Substitute |
|---|---|
| $\sqrt{x^2 + a^2}$ | $x = a\sinh t$ |
| $\sqrt{x^2 - a^2}$ | $x = a\cosh t$ |

---

#### 3. Example integral

Compute:

$$\int \sqrt{x^2 + a^2}\,dx$$

#### 4. Choose the substitution

Because we have $\sqrt{x^2 + a^2}$, use:

$$x = a\sinh t$$

#### 5. Compute dx

$$dx = a\cosh t\,dt$$

#### 6. Substitute into the square root

$$
\begin{aligned}
\sqrt{x^2 + a^2} &= \sqrt{a^2\sinh^2 t + a^2} \\
&= \sqrt{a^2(\sinh^2 t + 1)} \\
&= \sqrt{a^2\cosh^2 t} \\
&= a\cosh t
\end{aligned}
$$

#### 7. Rewrite the integral

$$\int \sqrt{x^2 + a^2}\,dx = \int (a\cosh t)(a\cosh t\,dt) = \int a^2\cosh^2 t\,dt$$

#### 8. Simplify the integrand

Use the identity:

$$\cosh^2 t = \frac{1 + \cosh 2t}{2}$$

So:

$$\int a^2\cosh^2 t\,dt = \frac{a^2}{2}\int (1 + \cosh 2t)\,dt = \frac{a^2}{2}\left(t + \frac{\sinh 2t}{2}\right) + C$$

#### 9. Convert back to x

From the substitution:

$$x = a\sinh t, \qquad t = \operatorname{arcsinh}(x / a)$$

Also:

$$\sinh 2t = 2\sinh t\cosh t, \qquad \sinh t = x / a, \qquad \cosh t = \frac{\sqrt{x^2 + a^2}}{a}$$

So:

$$\sinh 2t = \frac{2x\sqrt{x^2 + a^2}}{a^2}$$

#### 10. Final answer

$$\int \sqrt{x^2 + a^2}\,dx = \frac{x}{2}\sqrt{x^2 + a^2} + \frac{a^2}{2}\operatorname{arcsinh}(x / a) + C$$

---

#### 11. Second quick example (√(x² − a²))

**Integral:**

$$\int \sqrt{x^2 - a^2}\,dx$$

**Substitution:**

$$x = a\cosh t, \qquad dx = a\sinh t\,dt$$

Then:

$$\sqrt{x^2 - a^2} = \sqrt{a^2\cosh^2 t - a^2} = a\sinh t$$

Integral becomes:

$$\int a^2\sinh^2 t\,dt$$

Using:

$$\sinh^2 t = \frac{\cosh 2t - 1}{2}$$

This leads to:

$$\int \sqrt{x^2 - a^2}\,dx = \frac{x}{2}\sqrt{x^2 - a^2} - \frac{a^2}{2}\operatorname{arccosh}(x / a) + C$$

---

#### 12. Summary table

| Expression | Substitution |
|---|---|
| $\sqrt{a^2 - x^2}$ | $x = a\sin t$ |
| $\sqrt{x^2 + a^2}$ | $x = a\sinh t$ |
| $\sqrt{x^2 - a^2}$ | $x = a\cosh t$ |
