---
type: concept
level: 2-core
subject: Calculus
source: mathematical_concepts/calc_integeration_substitution_ex.py
part_of: "[[Integration by substitution examples]]"
tags: [math/calculus, level/2-core]
---
# Hyperbolic substitution example

Part 2 of [[Integration by substitution examples]] · Map: [[Calculus (map)]]

> [!warning] Check *(added)*
> In the source, the signs in both final answers had turned into bullet marks. They were restored as the standard results $+\tfrac{a^2}{2}\operatorname{arcsinh}(x/a) + C$ and $-\tfrac{a^2}{2}\operatorname{arccosh}(x/a) + C$; please check against your book.

*Hyperbolic substitution — step by step example*

Hyperbolic substitution is useful for integrals involving expressions like:

$$\sqrt{x^2 + a^2}, \qquad \sqrt{x^2 - a^2}$$

It works because hyperbolic functions have identities very similar to trigonometric ones.

---

## 1. Key hyperbolic identities

$$\cosh^2 t - \sinh^2 t = 1$$

From this we get:

$$1 + \sinh^2 t = \cosh^2 t, \qquad \cosh^2 t - 1 = \sinh^2 t$$

---

## 2. When to use each substitution

| If the integrand contains | Substitute |
|---|---|
| $\sqrt{x^2 + a^2}$ | $x = a\sinh t$ |
| $\sqrt{x^2 - a^2}$ | $x = a\cosh t$ |

---

## 3. Example integral

Compute:

$$\int \sqrt{x^2 + a^2}\,dx$$

## 4. Choose the substitution

Because we have $\sqrt{x^2 + a^2}$, use:

$$x = a\sinh t$$

## 5. Compute dx

$$dx = a\cosh t\,dt$$

## 6. Substitute into the square root

$$
\begin{aligned}
\sqrt{x^2 + a^2} &= \sqrt{a^2\sinh^2 t + a^2} \\
&= \sqrt{a^2(\sinh^2 t + 1)} \\
&= \sqrt{a^2\cosh^2 t} \\
&= a\cosh t
\end{aligned}
$$

## 7. Rewrite the integral

$$\int \sqrt{x^2 + a^2}\,dx = \int (a\cosh t)(a\cosh t\,dt) = \int a^2\cosh^2 t\,dt$$

## 8. Simplify the integrand

Use the identity:

$$\cosh^2 t = \frac{1 + \cosh 2t}{2}$$

So:

$$\int a^2\cosh^2 t\,dt = \frac{a^2}{2}\int (1 + \cosh 2t)\,dt = \frac{a^2}{2}\left(t + \frac{\sinh 2t}{2}\right) + C$$

## 9. Convert back to x

From the substitution:

$$x = a\sinh t, \qquad t = \operatorname{arcsinh}(x / a)$$

Also:

$$\sinh 2t = 2\sinh t\cosh t, \qquad \sinh t = x / a, \qquad \cosh t = \frac{\sqrt{x^2 + a^2}}{a}$$

So:

$$\sinh 2t = \frac{2x\sqrt{x^2 + a^2}}{a^2}$$

## 10. Final answer

$$\int \sqrt{x^2 + a^2}\,dx = \frac{x}{2}\sqrt{x^2 + a^2} + \frac{a^2}{2}\operatorname{arcsinh}(x / a) + C$$

---

## 11. Second quick example (√(x² − a²))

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

## 12. Summary table

| Expression | Substitution |
|---|---|
| $\sqrt{a^2 - x^2}$ | $x = a\sin t$ |
| $\sqrt{x^2 + a^2}$ | $x = a\sinh t$ |
| $\sqrt{x^2 - a^2}$ | $x = a\cosh t$ |

← [[Substitution example]]

## Topics

[[Integration]]
