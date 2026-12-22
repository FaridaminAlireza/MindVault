---
type: concept
level: 2-core
subject: Linear algebra
source: mathematical_concepts/linalg_matrix_quadratic_form.py
tags: [math/linear-algebra, level/2-core]
---
# Quadratic forms

Map: [[Linear algebra (map)]] · Source: `mathematical_concepts/linalg_matrix_quadratic_form.py`

![[quadratic_forms.png|560]]
*Figure: Level sets of the quadratic form xᵀAx: when both eigenvalues are positive they are ellipses (axes along the eigenvectors); with eigenvalues of opposite sign they are hyperbolas.*


*Matrix Definiteness and Quadratic Forms*

## 1. Quadratic Form

For a square matrix $A$ and vector $x$ ($x \ne 0$), the quadratic form is:

$$Q(x) = x^T A x$$

- $x$ is a point/vector in space.
- $Q(x)$ can be thought of as the "height" of a surface defined by $A$ at point $x$.
- This is why definiteness of $A$ is linked to "bowl up", "bowl down", or "saddle" shapes.

---

## 2. Intuition: Why Q(x) is like height

- Think of $x$ as a vector from the origin.
- $Q(x) = x^T A x$ measures a "curvature along $x$".
- If $Q(x) > 0$ for all $x \ne 0$ → surface always goes "up" (bowl up).
- If $Q(x) < 0$ → surface always goes "down" (bowl down).
- If $Q(x) > 0$ in some directions and $< 0$ in others → saddle (indefinite).

**Example 1: Identity matrix (simple bowl)**

$$A = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}, \qquad Q(x) = x_1^2 + x_2^2$$

- At $(1,0)$ → $Q = 1$
- At $(0,2)$ → $Q = 4$

Surface: symmetric bowl, height increases with distance from origin.

**Example 2: Stretch/Compression**

$$A = \begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix}, \qquad Q(x) = 2x_1^2 + 3x_2^2$$

- Along $x_1$ axis, height increases twice as fast.
- Along $x_2$ axis, height increases three times as fast.

Surface: stretched bowl.

**Example 3: Rotation**

$$A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$$

- Eigenvalues = 3, 1 → positive definite
- $Q(x) = 2x_1^2 + 2x_2^2 + 2x_1x_2$
- The principal axes are rotated → "bowl" rotated in the plane.

---

## 3. Types of Definiteness

| Type | Condition on Q(x) | Eigenvalues | Intuition / Shape |
|---|---|---|---|
| Positive Definite (PD) | $Q(x) > 0\ \forall x \ne 0$ | all $> 0$ | Bowl up |
| Positive Semi-Definite (PSD) | $Q(x) \ge 0\ \forall x$ | all $\ge 0$ | Bowl up, flat directions |
| Negative Definite (ND) | $Q(x) < 0\ \forall x \ne 0$ | all $< 0$ | Bowl down |
| Negative Semi-Definite (NSD) | $Q(x) \le 0\ \forall x$ | all $\le 0$ | Bowl down, flat directions |
| Indefinite | $Q(x) > 0$ for some $x$, $< 0$ for some $x$ | mixed signs | Saddle |

---

## 4. Examples with intuition

**Positive Definite**

$A = \begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix}$, $\quad Q([1,1]) = 2\cdot1^2 + 3\cdot1^2 = 5 > 0$

- "Bowl up", stable minimum.
- Application: optimization (minimization of quadratic form).

**Positive Semi-Definite**

$A = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$, $\quad Q([0,1]) = 0$

- Flat along y-axis, curved along x-axis.
- Application: covariance matrices in statistics (spread $\ge 0$).

**Negative Definite**

$A = \begin{bmatrix} -2 & 0 \\ 0 & -3 \end{bmatrix}$, $\quad Q([1,1]) = -2 - 3 = -5 < 0$

- "Bowl down", single maximum.
- Application: maximization problems.

**Negative Semi-Definite**

$A = \begin{bmatrix} -1 & 0 \\ 0 & 0 \end{bmatrix}$, $\quad Q([0,1]) = 0$

- Flat along y-axis, downward along x-axis.

**Indefinite**

$A = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$, $\quad Q([1,0]) = 1 > 0$, $\quad Q([0,1]) = -1 < 0$

- Saddle shape: up in some directions, down in others.
- Application: saddle-point problems, game theory, optimization.

---

## 5. Eigenvalues and definiteness

- Positive definite → all eigenvalues $> 0$
- Positive semi-definite → all eigenvalues $\ge 0$
- Negative definite → all eigenvalues $< 0$
- Negative semi-definite → all eigenvalues $\le 0$
- Indefinite → mixed positive and negative eigenvalues

Eigenvalues tell you curvature along principal axes:

- Big eigenvalue → steep direction
- Zero eigenvalue → flat direction
- Negative → downward curvature

---

## 6. Geometric Summary

- Positive → "uphill"
- Negative → "downhill"
- Semi-definite → some flat directions
- Indefinite → saddle, mixed curvature

<!-- -->

- Quadratic form $Q(x) = x^T A x$ encodes the height of the surface along vector $x$.
- Stretching / compression → different scaling along axes (controlled by eigenvalues)
- Rotation → principal axes of the surface rotated (off-diagonal elements in $A$)

---

## 7. Applications

1. **Optimization:** PD → unique minimum, ND → unique maximum, Indefinite → saddle point.
2. **Physics / Mechanics:** Potential energy surfaces near equilibrium are quadratic; definiteness → stability.
3. **Statistics / ML:** Covariance matrices PSD → measure spread, variance $\ge 0$.
4. **Economics / Game Theory:** Saddle points in payoff matrices → indefinite Hessians.

---

## 8. Visual intuition (2D surface analogy)

- PD: bowl up
- PSD: bowl up, flat along some axes
- ND: bowl down
- NSD: bowl down, flat along some axes
- Indefinite: saddle

Stretching/compression → different steepness along axes
Rotation → principal axes of surface rotated in space

---

## 9. Summary

| Type | Q(x) | Eigenvalues | Shape | Example |
|------|------|-------------|-------|---------|
| PD | $>0$ | all $>0$ | Bowl up | $\begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix}$ |
| PSD | $\ge 0$ | all $\ge 0$ | Bowl up, flat | $\begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$ |
| ND | $<0$ | all $<0$ | Bowl down | $\begin{bmatrix} -2 & 0 \\ 0 & -3 \end{bmatrix}$ |
| NSD | $\le 0$ | all $\le 0$ | Bowl down, flat | $\begin{bmatrix} -1 & 0 \\ 0 & 0 \end{bmatrix}$ |
| Indefinite | mixed | ± | Saddle | $\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$ |

## Topics

[[Covariance]] · [[Curvature]] · [[Eigenvalues and eigenvectors]] · [[Quadratic form]] · [[Rotation]] · [[Variance and standard deviation (topic)]]

## See also (other sources)

- [[PCA = eigen-decomposition of the covariance]]
- [[PCA (principal component analysis)]]
