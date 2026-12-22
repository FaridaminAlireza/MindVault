---
type: concept
level: 1-foundation
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_surface_views.py
tags: [math/geometry-processing, level/1-foundation]
---
# Surface views

Map: [[Geometry processing (map)]] · Source: `mathematical_concepts/polygon_mesh_processing_surface_views.py`


*Two views of a surface — based on Polygon Mesh Processing, Chapter 1*

## 1. Parametric view

A surface is described by parameters that generate points on the surface. For a circle of radius $R$:

$$x = R\cos t, \qquad y = R\sin t, \qquad 0 \le t < 2\pi$$

So: $t \to (x,y)$. Example:

| $t$ | point |
|---|---|
| $0$ | $(R, 0)$ |
| $\pi/2$ | $(0, R)$ |
| $\pi$ | $(-R, 0)$ |

As $t$ changes, the point moves along the circle. For a 3D surface, usually two parameters are needed:

$$S(u,v) = \big(x(u,v),\ y(u,v),\ z(u,v)\big)$$

## 2. Zero-set / implicit view

A surface is defined as all points where a function equals zero. For a circle, $x^2 + y^2 = R^2$. Rewrite as:

$$F(x,y) = x^2 + y^2 - R^2$$

The circle is $F(x,y) = 0$. Example for $R = 1$:

| Point | $F$ | |
|---|---|---|
| $(1,0)$ | $0$ | on circle |
| $(0,0)$ | $-1$ | inside |
| $(2,0)$ | $3$ | outside |

Thus:

- $F < 0$ → inside
- $F = 0$ → surface
- $F > 0$ → outside

## Key difference

| Parametric | Zero-set |
|---|---|
| parameter → point on surface | point → function value |
| $t \to (x,y)$ | $(x,y) \to F(x,y)$ |
| | $F(x,y) = 0$ means the point is on the surface. |

## Same circle, two descriptions

- **Parametric:** $(x,y) = (R\cos t, R\sin t)$
- **Zero-set:** $x^2 + y^2 - R^2 = 0$

## Intuition

- **Parametric:** "How do I generate points on the surface?"
- **Zero-set:** "Which points belong to the surface?"

---

*For curves · For spheres*

## Topics

[[Parametric curves and surfaces]]
