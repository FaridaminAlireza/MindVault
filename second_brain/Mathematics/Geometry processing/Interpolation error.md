---
type: concept
level: 2-core
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_interpolation_error.py
tags: [math/geometry-processing, level/2-core]
---
# Interpolation error

Map: [[Geometry processing (map)]] · Source: `mathematical_concepts/polygon_mesh_processing_interpolation_error.py`


*Interpolation error theorem*

## 1. The problem

Suppose $G(t)$ is a smooth function. We approximate $G(t)$ by a polynomial $F(t)$ of degree $p$. We choose $p + 1$ interpolation points $t_0, t_1, \dots, t_p$ and construct $F$ so that

$$F(t_i) = G(t_i), \qquad i = 0, \dots, p.$$

The question is: how large can the approximation error $|G(t) - F(t)|$ be?

## 2. The interpolation error formula

The exact interpolation error formula is

$$G(t) - F(t) = \frac{G^{(p+1)}(\xi)}{(p + 1)!}\prod_{i=0}^{p}(t - t_i)$$

for some point $\xi$ in the interpolation interval. Therefore,

$$|G(t) - F(t)| \le \frac{\max|G^{(p+1)}|}{(p + 1)!}\left|\prod_{i=0}^{p}(t - t_i)\right|$$

There are three important parts:

| Part | Meaning |
|---|---|
| $G^{(p+1)}$ | behavior of $G$ that a degree-$p$ polynomial cannot reproduce |
| $(p + 1)!$ | comes from differentiating $t^{p+1}$ $p + 1$ times |
| $\prod(t - t_i)$ | comes from the interpolation points |

The maximum appears because $\xi$ is unknown.

## 3. Why does the product ∏(t − tᵢ) appear?

Define the interpolation error $E(t) = G(t) - F(t)$. At every interpolation point, $F(t_i) = G(t_i)$. Therefore,

$$E(t_i) = G(t_i) - F(t_i) = 0.$$

So the error has zeros at $t_0, t_1, \dots, t_p$. If a function has a zero at $t_i$, then its corresponding factor is $(t - t_i)$. Therefore the error contains the factors

$$(t - t_0)(t - t_1)\cdots(t - t_p) = \prod_{i=0}^{p}(t - t_i).$$

This is why the product term appears in the error formula.

## 4. Simple example of the product

Suppose we use two interpolation points: $t_0 = 0$, $t_1 = 1$. Then

$$\prod_{i=0}^{1}(t - t_i) = (t - 0)(t - 1) = t(t - 1).$$

At the interpolation points: $t = 0 \to t(t - 1) = 0$ and $t = 1 \to t(t - 1) = 0$. This is exactly what we expect because the interpolation error must be zero at the interpolation points.

At $t = 0.5$: $|t(t - 1)| = |(0.5)(-0.5)| = 0.25$. So the product also tells us how the error depends on the location of $t$ relative to the interpolation points.

## 5. Why does the (p + 1)-th derivative appear?

$F$ is a polynomial of degree $p$. For example, if $p = 1$, $F(t) = a + bt$. Then $F'(t) = b$ and $F''(t) = 0$. Since $p + 1 = 2$, the second derivative vanishes. More generally, if $\deg(F) = p$, then

$$F^{(p+1)}(t) = 0.$$

This is the key reason why the $(p + 1)$-th derivative of $G$ appears in the error formula. The degree-$p$ polynomial $F$ cannot reproduce the $(p + 1)$-th-order behavior of $G$. Therefore: degree $p$ → error controlled by $G^{(p+1)}$.

## 6. Examples

| $F$ | $p$ | Error controlled by |
|---|---|---|
| constant | 0 | $G'(t)$ |
| linear | 1 | $G''(t)$ |
| quadratic | 2 | $G'''(t)$ |
| cubic | 3 | $G^{(4)}(t)$ |

In general: degree $p$ → $(p + 1)$-th derivative.

## 7. Example: approximating G(t) = t²

Take $G(t) = t^2$. We approximate it with a linear polynomial, so $p = 1$. Choose $t_0 = 0$, $t_1 = 1$. The line passing through $(0, 0)$ and $(1, 1)$ is $F(t) = t$.

At $t = 0.5$: $G(0.5) = 0.25$ while $F(0.5) = 0.5$. Therefore the actual error is

$$|G(0.5) - F(0.5)| = |0.25 - 0.5| = 0.25.$$

## 8. Applying the error formula to the example

Since $p = 1$, we need the second derivative $G''(t)$. For $G(t) = t^2$, we have $G''(t) = 2$. Therefore, $\max|G''(t)| = 2$. The error bound becomes

$$|G(t) - F(t)| \le \frac{2}{2!}\,|(t - 0)(t - 1)|.$$

Since $2! = 2$, we obtain $|G(t) - F(t)| \le |t(t - 1)|$. At $t = 0.5$,

$$|G(0.5) - F(0.5)| \le |(0.5)(-0.5)| = 0.25.$$

The actual error is also 0.25, so the bound is exact in this example.

## 9. Where does the factorial (p + 1)! come from?

Define

$$W(t) = \prod_{i=0}^{p}(t - t_i).$$

$W(t)$ is a polynomial of degree $p + 1$. Its highest-degree term is $t^{p+1}$. For example,

$$(t - t_0)(t - t_1) = t^2 + \text{lower-degree terms}, \qquad (t - t_0)(t - t_1)(t - t_2) = t^3 + \text{lower-degree terms}.$$

In general, $W(t) = t^{p+1} + \text{lower-degree terms}$. Now differentiate $p + 1$ times. All lower-degree terms disappear. For the highest-degree term,

$$\frac{d^{p+1}}{dt^{p+1}}\left[t^{p+1}\right] = (p + 1)!.$$

Therefore, $W^{(p+1)}(t) = (p + 1)!$. This is exactly where the factorial comes from.

## 10. Seeing the factorial with simple examples

| $p$ | $W(t)$ | Derivative |
|---|---|---|
| 1 | $t^2 + \dots$ | $W''(t) = 2 = 2!$ |
| 2 | $t^3 + \dots$ | $W'''(t) = 6 = 3!$ |
| 3 | $t^4 + \dots$ | $W^{(4)}(t) = 24 = 4!$ |

Therefore, in general, $W^{(p+1)}(t) = (p + 1)!$.

## 11. How the exact error formula is obtained

The error has zeros at $t_0, t_1, \dots, t_p$. We therefore introduce $W(t) = \prod_{i=0}^{p}(t - t_i)$.

A rigorous proof constructs an auxiliary function whose zeros include all the interpolation points and the target point $t$. Using Rolle's theorem repeatedly, one can show that there is some $\xi$ in the interval such that

$$G(t) - F(t) = \frac{G^{(p+1)}(\xi)}{(p + 1)!}\prod_{i=0}^{p}(t - t_i).$$

The important point is that $\xi$ is guaranteed to exist, but we generally do not know exactly where it is.

## 12. Why is ξ not simply t?

The theorem does not generally say $G(t) - F(t) = \dfrac{G^{(p+1)}(t)}{(p + 1)!}\prod(t - t_i)$. Instead, it says that there exists some intermediate point $\xi$ such that

$$G(t) - F(t) = \frac{G^{(p+1)}(\xi)}{(p + 1)!}\prod(t - t_i).$$

The point $\xi$ is somewhere in the relevant interval. We know that it exists, but we generally do not know its exact location.

## 13. Why do we use max |G⁽ᵖ⁺¹⁾|?

The exact formula contains $|G^{(p+1)}(\xi)|$. But $\xi$ is unknown. However, we know

$$|G^{(p+1)}(\xi)| \le \max|G^{(p+1)}|.$$

Therefore,

$$|G(t) - F(t)| \le \frac{\max|G^{(p+1)}|}{(p + 1)!}\left|\prod_{i=0}^{p}(t - t_i)\right|.$$

The maximum gives us a guaranteed upper bound without knowing $\xi$. It is therefore a worst-case bound. It does not mean that the derivative at $\xi$ actually equals the maximum.

## 14. Why does G⁽ᵖ⁺¹⁾ measure approximation difficulty?

Suppose $G$ itself is a polynomial of degree $p$. Then $G^{(p+1)}(t) = 0$. Therefore the interpolation error is zero. This makes sense because a degree-$p$ polynomial can be reproduced exactly by a degree-$p$ interpolant.

For example, $G(t) = 2t + 3$ is already linear. A linear interpolant reproduces it exactly. Indeed, $G''(t) = 0$. So the second derivative measures the curvature that a linear approximation cannot reproduce.

## 15. Why does the error become O(h⁽ᵖ⁺¹⁾)?

Suppose the interpolation points have a characteristic spacing $h$. Inside a small interval, each distance is approximately $|t - t_i| = O(h)$. There are $p + 1$ such factors: $|t - t_0|, |t - t_1|, \dots, |t - t_p|$. Therefore,

$$\left|\prod_{i=0}^{p}(t - t_i)\right| = O(h^{p+1}).$$

If the derivative is bounded, $\max|G^{(p+1)}| < \infty$, then $\max|G^{(p+1)}|/(p + 1)!$ acts like a constant with respect to $h$. Therefore,

$$|G(t) - F(t)| = O(h^{p+1}).$$

This means that decreasing $h$ makes the interpolation error decrease at order $p + 1$.

## 16. What does O(h⁽ᵖ⁺¹⁾) mean?

The statement $|G(t) - F(t)| = O(h^{p+1})$ means that, for sufficiently small $h$,

$$|G(t) - F(t)| \le C\,h^{p+1}$$

for some constant $C$ independent of $h$. For example:

| $p$ | Error | Halving $h$ |
|---|---|---|
| 1 | $O(h^2)$ | error decreases approximately by a factor of $2^2 = 4$ |
| 2 | $O(h^3)$ | approximately $2^3 = 8$ times smaller error |

## 17. Connection to geometry processing

Now consider an implicit surface. The original function is $G : \mathbb{R}^3 \to \mathbb{R}$. The true surface is the zero level set

$$S_G = \{x \in \mathbb{R}^3 : G(x) = 0\}.$$

The polynomial approximant is $F$. Its approximate surface is

$$S_F = \{x \in \mathbb{R}^3 : F(x) = 0\}.$$

The interpolation theorem gives a function-value error: $|F(x) - G(x)| = O(h^{p+1})$. But we actually care about geometric error: *How far apart are $S_F$ and $S_G$?*

## 18. Converting function error into geometric error

Choose a point $x$ on the approximate surface: $x \in S_F$. Therefore, $F(x) = 0$. Now find a nearby point $x + d$ on the true surface: $x + d \in S_G$. Therefore, $G(x + d) = 0$. Here $d$ is the displacement vector. It is not a point on the surface.

We approximately move in the normal direction:

$$d = \delta\,\frac{\nabla F(x)}{\|\nabla F(x)\|}.$$

Using a first-order Taylor expansion, $F(x + d) \approx F(x) + \nabla F(x)\cdot d$. Since $F(x) = 0$, we obtain $F(x + d) \approx \nabla F(x)\cdot d$. Substituting $d$,

$$F(x + d) \approx \delta\,\|\nabla F(x)\|.$$

Since $\|d\| = |\delta|$, we obtain

$$\|d\| \approx \frac{|F(x + d)|}{\|\nabla F(x)\|}.$$

## 19. Using the interpolation error

Because $x + d$ lies on the true surface, $G(x + d) = 0$. Therefore, $F(x + d) - G(x + d) = F(x + d)$. Hence, $|F(x + d) - G(x + d)| = |F(x + d)|$.

The interpolation theorem gives $|F(x + d) - G(x + d)| = O(h^{p+1})$. Therefore, $|F(x + d)| = O(h^{p+1})$. Substitute this into $\|d\| \approx |F(x + d)|/\|\nabla F(x)\|$.

If $\|\nabla F(x)\| \ge \varepsilon > 0$, then the denominator cannot become arbitrarily small. Therefore,

$$\|d\| = O(h^{p+1}).$$

## 20. Complete picture

The complete reasoning is:

```
F(tᵢ) = G(tᵢ)
    ↓
error is zero at tᵢ
    ↓
product ∏ᵢ₌₀ᵖ(t - tᵢ)
    ↓
F has degree p
    ↓
F⁽ᵖ⁺¹⁾ = 0
    ↓
G⁽ᵖ⁺¹⁾ controls the error
    ↓
G(t) - F(t) = [G⁽ᵖ⁺¹⁾(ξ)/(p + 1)!] · ∏(t - tᵢ)
    ↓
ξ is unknown
    ↓
replace |G⁽ᵖ⁺¹⁾(ξ)| by max |G⁽ᵖ⁺¹⁾|
    ↓
|G - F| = O(h⁽ᵖ⁺¹⁾)
    ↓
convert function error into spatial displacement
    ↓
||d|| ≈ |F(x + d)| / ||∇F(x)||
    ↓
if ||∇F|| ≥ ε > 0
    ↓
||d|| = O(h⁽ᵖ⁺¹⁾)
```

## 21. The formula to remember

The main interpolation error bound is

$$|G(t) - F(t)| \le \frac{\max|G^{(p+1)}|}{(p + 1)!}\left|\prod_{i=0}^{p}(t - t_i)\right|.$$

Each part has a specific reason:

| Part | Reason |
|---|---|
| $\prod_{i=0}^{p}(t - t_i)$ | the error is zero at every interpolation point. |
| $G^{(p+1)}$ | a degree-$p$ polynomial has zero $(p + 1)$-th derivative. |
| $(p + 1)!$ | $\dfrac{d^{p+1}}{dt^{p+1}}\left[t^{p+1}\right] = (p + 1)!$ |
| $\max\lvert G^{(p+1)}\rvert$ | $\xi$ is unknown, so we use a guaranteed upper bound. |
| $O(h^{p+1})$ | there are $p + 1$ factors, each of size $O(h)$. |

Therefore, $|G - F| = O(h^{p+1})$. For the implicit surface, this becomes

$$\|d\| = O(h^{p+1})$$

provided that $\|\nabla F\| \ge \varepsilon > 0$.

## Topics

[[Derivative]] · [[Interpolation]]
