---
type: concept
level: 1-foundation
subject: Calculus
source: mathematical_concepts/calc_prabola_projectile_in_vertex_form.py
tags: [math/calculus, level/1-foundation]
---
# Projectile parabola in vertex form

Map: [[Calculus (map)]] · Source: `mathematical_concepts/calc_prabola_projectile_in_vertex_form.py`


*Projectile Motion in Vertex Form*

The vertex form of a quadratic function is

$$y = a(x - h)^2 + k,$$

where $(h,k)$ is the vertex (turning point) of the parabola. It is used to instantly identify the maximum or minimum point of a graph and to easily graph functions through transformations, where $h$ is the horizontal shift and $k$ is the vertical shift.

## Example

We are given the parametric equations of motion:

$$x = u\,t, \qquad y = 0, \qquad z = v\,t - \tfrac12 g t^2$$

**Step 1:** Solve for $t$ from the x-equation:

$$t = x / u$$

**Step 2:** Substitute $t$ into the z-equation:

$$z = v\frac{x}{u} - \frac12 g\left(\frac{x}{u}\right)^2$$

Simplify:

$$z = \frac{v}{u}x - \frac{g}{2u^2}x^2$$

**Step 3:** Rewrite $z$ in vertex form by completing the square:

$$z = -\frac{g}{2u^2}\left(x^2 - \frac{2uv}{g}x\right)$$

Complete the square:

$$x^2 - \frac{2uv}{g}x = \left(x - \frac{uv}{g}\right)^2 - \left(\frac{uv}{g}\right)^2$$

Substitute back:

$$z = -\frac{g}{2u^2}\left(x - \frac{uv}{g}\right)^2 + \frac{g}{2u^2}\left(\frac{uv}{g}\right)^2$$

Simplify the constant term:

$$\frac{g}{2u^2}\left(\frac{uv}{g}\right)^2 = \frac{v^2}{2g}$$

**Step 4:** Final form of the trajectory in terms of $x$:

$$y = 0, \qquad z = \frac{v^2}{2g} - \frac{g}{2u^2}\left(x - \frac{uv}{g}\right)^2$$

## Vertex Explanation

- The vertex of the parabola is at $x = uv/g$, $y = 0$, $z = v^2 / (2g)$.
- This corresponds to the maximum height of the projectile.
- In general, the vertex form $z = A - B(x - h)^2$ makes the maximum point immediately visible, which is why it is useful in projectile motion problems.

## Summary

| | |
|---|---|
| Standard form | $z = \dfrac{v}{u}x - \dfrac{g}{2u^2}x^2$ |
| Vertex form | $z = \dfrac{v^2}{2g} - \dfrac{g}{2u^2}\left(x - \dfrac{uv}{g}\right)^2$ |
| Vertex coordinates | $(x, y, z) = (uv/g,\ 0,\ v^2/2g)$ |

## Topics

[[Graph search]]
