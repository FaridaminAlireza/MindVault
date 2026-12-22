---
type: concept
level: 2-core
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_curvature_derivation.py
tags: [math/geometry-processing, level/2-core]
---
# Curvature derivation

Map: [[Geometry processing (map)]] · Source: `mathematical_concepts/polygon_mesh_processing_curvature_derivation.py`


*Derivation of the plane curve curvature formula*

Given a plane curve $r(t) = (x(t), y(t))$, the unit tangent vector is

$$T(t) = \frac{(x', y')}{v}, \qquad v = \sqrt{x'^2 + y'^2}$$

Curvature is defined as

$$k = \left\|\frac{dT}{ds}\right\|$$

Since arc length satisfies $ds/dt = v$, we can write

$$\frac{dT}{ds} = \frac{dT/dt}{ds/dt} = \frac1v\,\frac{dT}{dt}$$

Therefore, the main task is to compute $dT/dt$.

---

## 1. Differentiate the unit tangent

Starting from $T = (x', y')/v$, use the quotient rule (or product rule with $v^{-1}$):

$$\frac{dT}{dt} = \frac{(x'', y'')}{v} - \frac{(x', y')\,v'}{v^2}$$

To continue, we need $v'$.

---

## 2. Differentiate the speed v

Since $v = \sqrt{x'^2 + y'^2}$, apply the chain rule:

$$v' = \frac12(x'^2+y'^2)^{-1/2}\cdot(2x'x'' + 2y'y'') = \frac{x'x'' + y'y''}{\sqrt{x'^2+y'^2}} = \frac{x'x'' + y'y''}{v}$$

Substituting into $dT/dt$ gives

$$\frac{dT}{dt} = \frac{(x'', y'')}{v} - \frac{(x', y')(x'x'' + y'y'')}{v^3}$$

Putting everything over the common denominator $v^3$:

$$\frac{dT}{dt} = \frac{v^2(x'', y'') - (x'x'' + y'y'')(x', y')}{v^3}$$

where $v^2 = x'^2 + y'^2$.

---

## 3. Simplify the numerator

**First component:**

$$\begin{aligned}
(x'^2+y'^2)x'' - x'(x'x''+y'y'') &= x'^2x'' + y'^2x'' - x'^2x'' - x'y'y'' \\
&= y'^2x'' - x'y'y'' \\
&= y'(y'x'' - x'y'')
\end{aligned}$$

**Second component:**

$$\begin{aligned}
(x'^2+y'^2)y'' - y'(x'x''+y'y'') &= x'^2y'' + y'^2y'' - x'y'x'' - y'^2y'' \\
&= x'^2y'' - x'y'x'' \\
&= x'(x'y'' - y'x'')
\end{aligned}$$

Therefore

$$\frac{dT}{dt} = \frac{\big(y'(y'x''-x'y''),\ x'(x'y''-y'x'')\big)}{v^3}$$

Notice that $y'x'' - x'y'' = -(x'y'' - y'x'')$, so both components contain the common factor $(x'y'' - y'x'')$. Factoring it out gives

$$\frac{dT}{dt} = \frac{(x'y'' - y'x'')\,(-y', x')}{v^3}$$

---

## 4. Compute the magnitude

Take the norm:

$$\left\|\frac{dT}{dt}\right\| = \frac{|x'y'' - y'x''|\cdot\|(-y', x')\|}{v^3}$$

The vector $(-y', x')$ has length

$$\|(-y', x')\| = \sqrt{(-y')^2 + (x')^2} = \sqrt{x'^2 + y'^2} = v$$

Therefore

$$\left\|\frac{dT}{dt}\right\| = \frac{|x'y'' - y'x''|}{v^2}$$

---

## 5. Convert to curvature

Since $k = \|dT/ds\|$ and $dT/ds = (1/v)\,dT/dt$, we obtain

$$k = \frac1v\cdot\frac{|x'y'' - y'x''|}{v^2} = \frac{|x'y'' - y'x''|}{v^3}$$

Finally, replacing $v = \sqrt{x'^2 + y'^2}$ gives

$$\boxed{k(t) = \frac{|x'y'' - y'x''|}{(x'^2 + y'^2)^{3/2}}}$$

This is the standard curvature formula for a plane curve parameterized by an arbitrary parameter $t$.

## Topics

[[Curvature]] · [[Derivative]]
