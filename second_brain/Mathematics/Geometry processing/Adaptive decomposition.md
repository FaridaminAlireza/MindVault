---
type: concept
level: 2-core
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_adaptive_decomposition.py
tags: [math/geometry-processing, level/2-core]
---
# Adaptive decomposition

Map: [[Geometry processing (map)]] · Source: `mathematical_concepts/polygon_mesh_processing_adaptive_decomposition.py`


*To read*

*Adaptive binary space decomposition with linear interpolants at the leaves*

## 1. Basic concept

Let $f(x)$ be a function defined on a domain $\Omega$. Adaptive binary space decomposition recursively divides $\Omega$ into two subregions. Each node represents a region $R$. Each internal node is subdivided:

$$R \to R_{\text{left}} + R_{\text{right}}$$

Each leaf is not subdivided further and stores a local linear approximation of $f$. Therefore, the final representation is:

$$f(x) \approx L_i(x), \quad x \in R_i$$

where $R_i$ are the leaf regions and $L_i$ is the linear interpolant associated with leaf $i$.

## 2. Linear interpolant

For a 1D leaf $R = [x_0, x_1]$ with $f(x_0) = y_0$, $f(x_1) = y_1$, the linear interpolant is

$$L(x) = y_0 + (y_1-y_0)\,\frac{x-x_0}{x_1-x_0}.$$

Equivalently, with $t = (x-x_0)/(x_1-x_0)$, we have

$$L(x) = (1-t)\,y_0 + t\,y_1.$$

Thus the approximation exactly matches $f$ at the endpoints.

## 3. Why linear approximation works

If $f$ is twice differentiable, Taylor's theorem gives the linear-interpolation error as

$$f(x) - L(x) = \frac{f''(\xi)}{2}\,(x-x_0)(x-x_1)$$

for some $\xi$ in $[x_0,x_1]$. If $|f''(x)| \le M$, then

$$|f(x)-L(x)| \le \frac{Mh^2}{8}, \qquad h = x_1-x_0.$$

Therefore: smaller region → smaller interpolation error. More specifically, the error decreases quadratically with the region size.

## 4. Adaptivity

For each region $R$, calculate or estimate the interpolation error $E(R)$. Given a tolerance $\varepsilon$:

- $E(R) \le \varepsilon$ → $R$ becomes a leaf.
- $E(R) > \varepsilon$ → subdivide $R$.

Thus the subdivision is determined by the local approximation error rather than by a fixed global resolution.

## 5. Relation to curvature

The error bound $E \le Mh^2/8$ contains two important quantities: $M$ = maximum $|f''(x)|$, $h$ = region size.

- **Large curvature:** large $M$ → larger error → more subdivision.
- **Small curvature:** small $M$ → smaller error → less subdivision.

Therefore adaptive decomposition places fine resolution where the function has greater local complexity.

## 6. Final representation

After recursive subdivision, the domain is partitioned into leaf regions:

$$\Omega = R_1 \cup R_2 \cup \dots \cup R_n.$$

The function is represented piecewise: $f(x) \approx L_i(x)$, $x \in R_i$. The binary tree stores the hierarchy of the subdivision, while each leaf stores its local linear approximation.

## 7. General algorithm

```
Start with Ω.
Construct L for Ω.
Estimate E(Ω).

If E <= ε:
    keep Ω as a leaf.

If E > ε:
    split Ω into two regions.
    Repeat recursively
    for both regions.
```

The process terminates when every leaf satisfies the required error tolerance.

## 8. In 2D

For $f(x,y)$, a leaf represents a spatial region $R$. A linear approximation is a plane:

$$L(x,y) = a + bx + cy.$$

The same adaptive principle applies:

- approximation error $\le \varepsilon$ → keep the region.
- approximation error $> \varepsilon$ → subdivide the region.

Thus:

> adaptive binary decomposition + local linear approximation = adaptive piecewise-linear representation.

## 9. Core idea

The method balances accuracy against number of regions. It does not use the same resolution everywhere. Instead:

- simple region → large leaf
- complex region → smaller leaves

The mathematical justification is that the local interpolation error decreases as the leaf size decreases, approximately as $h^2$ for linear interpolation.

## Topics

[[Curvature]] · [[Interpolation]] · [[Recursion]]
