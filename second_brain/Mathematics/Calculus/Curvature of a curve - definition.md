---
type: concept
level: 2-core
subject: Calculus
source: mathematical_concepts/calc_geometry_curvature.py
part_of: "[[Curvature of a curve]]"
tags: [math/calculus, level/2-core]
---
# Curvature of a curve: definition

Part 1 of [[Curvature of a curve]] · Map: [[Calculus (map)]]

![[curvature_parabola.png|560]]
*Figure: Osculating circles of y = x²: at the vertex the curve bends sharply (κ = 2, radius 0.5); at x = 1 it bends much less (κ = 2/5^1.5 ≈ 0.18, radius ≈ 5.59).*

> [!warning] Check *(added)*
> Parabola example: 0.5 (at $x = 0$) and 5.590… (at $x = 1$) are **radii of curvature** $\rho = 1/\kappa$, not curvatures. The curvatures are $\kappa(0) = 2$ and $\kappa(1) = 2/5^{3/2} \approx 0.179$.

Curvature is a measure of how sharply a curve bends or changes direction at a specific point.

A line has zero curvature because it does not bend, while a small circle has a large curvature because it changes direction quickly, and a large circle has a small curvature because it changes direction slowly.

Mathematically, curvature can be defined as the magnitude of the rate of change of the unit tangent vector with respect to arc length.

---

## What curvature measures (intuitively)

Curvature tells you how sharply a curve bends at a point. Equivalently: how fast the unit tangent direction rotates per unit arc length.

- Large curvature = tight bending;
- small curvature = gentle bending.

Curvature $\kappa$ is nonnegative when given as a magnitude; a signed curvature records the bend direction (left vs right).

## Basic definitions (plain formulas)

| # | Case | Formula |
|---|---|---|
| 1 | Intrinsic definition (vector form), $T$ = unit tangent, $s$ = arc length | $\kappa = \left\|\dfrac{dT}{ds}\right\|$ |
| 2 | Parametric plane curve $r(t) = (x(t), y(t))$ | $\kappa(t) = \dfrac{\lvert x'(t)y''(t) - y'(t)x''(t)\rvert}{\left(x'(t)^2 + y'(t)^2\right)^{3/2}}$ |
| 3 | Function $y = f(x)$ (viewed as parametric with $x = t$) | $\kappa(x) = \dfrac{\lvert f''(x)\rvert}{\left(1 + (f'(x))^2\right)^{3/2}}$ |
| 4 | Space curve in $\mathbb{R}^3$, $r(t)$ | $\kappa(t) = \dfrac{\lVert r'(t) \times r''(t)\rVert}{\lVert r'(t)\rVert^3}$ |

---

## How the y = f(x) formula comes from the parametric formula (step by step)

1. Represent the graph as $r(x) = (x, f(x))$. Treat $x$ as parameter $t$.
2. Compute derivatives: $r'(x) = (1, f'(x))$, $r''(x) = (0, f''(x))$.
3. Plug into parametric numerator: $|x'y'' - y'x''| = |1 \cdot f''(x) - f'(x) \cdot 0| = |f''(x)|$.
4. Denominator: $(x'^2 + y'^2)^{3/2} = (1 + (f'(x))^2)^{3/2}$.
5. Therefore
   $$\kappa(x) = \frac{|f''(x)|}{(1 + (f'(x))^2)^{3/2}}.$$

---

## Geometric interpretation and osculating circle

At a point the curve can be locally approximated by a circle (the osculating circle). Its radius $\rho$ (radius of curvature) is

$$\rho = \frac{1}{\kappa}.$$

- So large curvature → small osculating circle (tight bend);
- zero curvature → infinite radius → straight line.

## Signed curvature (optional)

If you want to keep orientation (which side the curve bends toward), use the signed version for $y = f(x)$:

$$\kappa_{\text{signed}} = \frac{f''(x)}{(1 + (f'(x))^2)^{3/2}}$$

Positive/negative indicates bend direction relative to chosen orientation.

---

## Insightful examples (step-by-step with arithmetic)

### A — parabola y = x²

1. Compute derivatives: $f'(x) = 2x$, $f''(x) = 2$
2. Plug into curvature formula:
   $$\kappa(x) = \frac{|2|}{(1 + (2x)^2)^{3/2}} = \frac{2}{(1 + 4x^2)^{3/2}}$$
3. Evaluate at $x = 0$: 0.5
4. Evaluate at $x = 1$: 5.590169943749475

**Interpretation for the parabola:**

- At the vertex ($x=0$) curvature is highest ($\kappa=2$), so the parabola is bending most there.
- As $x$ increases, curvature decreases; far out the parabola becomes gentler ($\kappa \to 0$), which matches the graph flattening out.

### B — circle of radius R (parametric example)

1. Parametrize: $x(t) = R\cos t$, $y(t) = R\sin t$.
2. Compute derivatives:
   - $x'(t) = -R\sin t$, $x''(t) = -R\cos t$
   - $y'(t) = R\cos t$, $y''(t) = -R\sin t$
3. Plug into parametric formula numerator:
   $$
   \begin{aligned}
   x'y'' - y'x'' &= (-R\sin t)(-R\sin t) - (R\cos t)(-R\cos t) \\
   &= R^2\sin^2 t + R^2\cos^2 t \\
   &= R^2(\sin^2 t + \cos^2 t) = R^2
   \end{aligned}
   $$
   Absolute value: $|R^2| = R^2$ ($R > 0$)
4. Denominator: $x'^2 + y'^2 = R^2\sin^2 t + R^2\cos^2 t = R^2$, and $(R^2)^{3/2} = R^3$
5. $\kappa = R^2 / R^3 = 1/R$

So curvature is constant and equals reciprocal of radius. **Radius of curvature $\rho = R$.**

---

## Practical uses

- Curvature is used in geometry, computer graphics, path planning (robots/vehicles), interpolation (creating smooth splines), differential geometry, and physics (motion on curved paths).
- In design and manufacturing, curvature continuity (C2 continuity) is important for visually smooth transitions.

[[Curvature examples]] →

## Topics

[[Arc length (topic)]] · [[Curvature]] · [[Derivative]] · [[Graph search]] · [[Parametric curves and surfaces]]
