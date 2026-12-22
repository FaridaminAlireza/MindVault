---
type: concept
level: 2-core
subject: Calculus
source: mathematical_concepts/calc_geometry_curvature.py
part_of: "[[Curvature of a curve]]"
tags: [math/calculus, level/2-core]
---
# Curvature examples

Part 2 of [[Curvature of a curve]] · Map: [[Calculus (map)]]

> [!abstract] Overview *(added)*
> A collection of the curvature formulas for the common ways of writing a curve: the intrinsic definition $\kappa = \lVert dT/ds \rVert$, a parametric plane curve, a graph $y = f(x)$ (giving $\kappa = \lvert f'' \rvert / (1 + f'^2)^{3/2}$), and a space curve ($\kappa = \lVert r' \times r'' \rVert / \lVert r' \rVert^3$). Background: [[Curvature of a curve - definition]].

## 1. Intrinsic definition (vector form)

$$\kappa = \left\|\frac{dT}{ds}\right\|$$

- $T$ = unit tangent vector along the curve
- $s$ = arc length along the curve
- **Intuition:** curvature measures how fast the tangent vector changes as you move along the curve

**Example: Circle of radius R**

- Position vector $r(s) = (R\cos(s/R),\ R\sin(s/R))$
- Unit tangent $T(s) = (-\sin(s/R),\ \cos(s/R))$
- Derivative of $T$ w.r.t $s$ $= (-\cos(s/R)/R,\ -\sin(s/R)/R)$
- Norm $= 1/R$ → curvature $= 1/R$

---

## 2. Parametric plane curve r(t) = (x(t), y(t))

$$\kappa(t) = \frac{|x'(t)\,y''(t) - y'(t)\,x''(t)|}{\left(x'(t)^2 + y'(t)^2\right)^{3/2}}$$

- Derived from intrinsic definition using chain rule
- **Intuition:** numerator measures "area" formed by velocity and acceleration, which reflects bending

**Example: Circle of radius R**

- $x(t) = R\cos t$, $y(t) = R\sin t$
- $x' = -R\sin t$, $x'' = -R\cos t$
- $y' = R\cos t$, $y'' = -R\sin t$
- Numerator $= R^2$, denominator $= R^3$ → curvature $= 1/R$

---

## 3. Function y = f(x) (parametric with x = t)

$$\kappa(x) = \frac{|f''(x)|}{\left(1 + (f'(x))^2\right)^{3/2}}$$

- Special case of parametric plane curve
- **Intuition:** combines slope and concavity to measure bending

**Example:** $f(x) = x^2$

- $f'(x) = 2x$, $f''(x) = 2$
- Curvature $\kappa(x) = \dfrac{2}{(1 + (2x)^2)^{3/2}}$
- At $x = 0$ → curvature $= 2$ (maximum at vertex)

---

## 4. Space curve in 3D, r(t)

$$\kappa(t) = \frac{\|r'(t) \times r''(t)\|}{\|r'(t)\|^3}$$

- **Intuition:** cross product gives the perpendicular component of acceleration → measures bending in 3D
- Denominator normalizes by speed cubed

**Example: Helix** $r(t) = (a\cos t,\ a\sin t,\ bt)$

- $r'(t) = (-a\sin t,\ a\cos t,\ b)$
- $r''(t) = (-a\cos t,\ -a\sin t,\ 0)$
- Cross product $r' \times r'' = (ba\sin t,\ -ba\cos t,\ a^2)$
- Norm $= a\sqrt{a^2 + b^2}$, speed cubed $= (a^2 + b^2)^{3/2}$
- Curvature $= \dfrac{a}{a^2 + b^2}$ → constant along the helix

← [[Curvature of a curve - definition]]

## Topics

[[Cross product]] · [[Curvature]] · [[Parametric curves and surfaces]]
