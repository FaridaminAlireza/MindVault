---
type: concept
level: 3-advanced
subject: Machine learning
source: mathematical_concepts/ML_kernel_quadratic_form.py
tags: [math/machine-learning, level/3-advanced]
---
# Kernels and quadratic forms

Map: [[Machine learning (map)]] · Source: `mathematical_concepts/ML_kernel_quadratic_form.py`

> [!warning] Check *(added)*
> Section 7: every symmetric matrix can be diagonalized by an orthogonal matrix, not only PSD ones. And $\alpha^\top A \alpha = 1$ is an ellipse only when $A$ is positive **definite**; a PSD matrix with a zero eigenvalue gives a pair of parallel lines.

*Dot product kernels, kernel matrix coefficients, quadratic forms, and PSD*

This document covers:

1. Dot product kernels
2. Kernel (Gram) matrix example and coefficients
3. Why coefficient groupings arise
4. Why $\alpha^TK\alpha$ is introduced
5. Why cross-term expressions ($\alpha_1\alpha_2K_{12}$) are still quadratic
6. Geometry of quadratic forms, PSD, eigenvalues, and ellipses

---

## 1. What is a dot-product kernel?

A **dot-product kernel** is any kernel of the form:

$$K(x, y) = f(x \cdot y)$$

**Examples:**

- Linear kernel: $K(x, y) = x \cdot y$
- Polynomial kernel: $K(x, y) = (x \cdot y + c)^d$
- Quadratic special case: $K(x, y) = (x \cdot y)^2$

Such kernels implicitly map data into (possibly higher) feature spaces in which inner products can be computed through the kernel function.

---

## 2. Example: Kernel (Gram) matrix for a tiny dataset

Take a 2-point dataset: $x_1 = [1, 2]$, $x_2 = [3, 4]$, and use the **quadratic dot-product kernel**:

$$K(x, y) = (x \cdot y)^2$$

| Dot product | Value | Squared |
|---|---|---|
| $x_1 \cdot x_1 = 1\cdot1 + 2\cdot2$ | 5 | $5^2 = 25$ |
| $x_1 \cdot x_2 = 1\cdot3 + 2\cdot4$ | 11 | $11^2 = 121$ |
| $x_2 \cdot x_2 = 3\cdot3 + 4\cdot4$ | 25 | $25^2 = 625$ |

Thus the Gram matrix is:

$$K = \begin{bmatrix} 25 & 121 \\ 121 & 625 \end{bmatrix}$$

### What are "the coefficients" inside the kernel matrix?

Just the **inner-product results** after applying the kernel function. For quadratic kernel, the entries look like:

$$K_{ij} = (x_i \cdot x_j)^2$$

The cross term $K_{12} = 121$, for instance, comes from $(1\cdot3 + 2\cdot4)^2 = 11^2 = 121$.

> These numbers are **not** arbitrary; they are enforced by the kernel function and must yield a **positive semidefinite** matrix. This automatically guarantees the kernel is valid.

---

## 3. How the coefficients "group" into terms

When you expand $(x \cdot y)^2$:

$$(x_1y_1 + x_2y_2)^2 = x_1^2y_1^2 + 2x_1x_2y_1y_2 + x_2^2y_2^2$$

The grouping follows **algebraic rules of multiplying sums**. The kernel matrix entry $K_{ij}$ contains the sum of all such grouped terms.

More generally, the grouping follows the **product rule for polynomials**:

$$(a + b + c + \dots)^2 \to \text{pairwise products: } a^2 + b^2 + 2ab + \dots$$

This grouping structure is why dot-product kernels correspond to polynomial feature mappings.

---

## 4. Why αᵀKα appears and why it matters

$\alpha^TK\alpha$ appears in SVMs, Gaussian processes, kernel ridge regression, and all dual formulations. It comes from rewriting an optimization objective in dual form.

**Example:** SVM dual objective contains the term $\tfrac12\alpha^TK\alpha$ because:

$$\alpha^TK\alpha = \left(\sum_i \alpha_i\varphi(x_i)\right) \cdot \left(\sum_j \alpha_j\varphi(x_j)\right)$$

This equals the **squared norm of a weighted combination of mapped data points**:

$$\left\|\sum_i \alpha_i\varphi(x_i)\right\|^2 \ge 0$$

This explains why kernels must be PSD:

- $\alpha^TK\alpha$ must always be nonnegative (it is a squared norm)
- Negative value would break convexity, optimization stability, and violate geometry.

> Thus $\alpha^TK\alpha$ is not optional — it is the core of the dual formulation and what ensures optimization remains convex.

---

## 5. Why α₁α₂K₁₂ is still quadratic, even without squares

Quadratic form:

$$Q(\alpha) = \alpha^TK\alpha = K_{11}\alpha_1^2 + 2K_{12}\alpha_1\alpha_2 + K_{22}\alpha_2^2$$

A term like $\alpha_1\alpha_2$ is still **quadratic**, because:

- "Quadratic" means "degree 2 polynomial in the variables".
- $\alpha_1\alpha_2$ has total degree 2: $1+1 = 2$.

You do **not** need a square like $\alpha_1^2$ to be quadratic. Mixed terms are still degree-2 monomials. Thus $\alpha_1\alpha_2K_{12}$ is part of a quadratic expression.

---

## 6. Why quadratic forms relate to geometry

A symmetric matrix $A$ defines a quadratic form:

$$Q(\alpha) = \alpha^TA\alpha$$

In 2-D:

$$Q(x,y) = ax^2 + 2bxy + cy^2$$

This describes conic sections (ellipse, hyperbola, parabola).

- If $A$ is PSD (all eigenvalues $\ge 0$), then $\{\alpha \mid \alpha^TA\alpha = 1\}$ is an **ellipse**
- If $A$ is indefinite, the curve becomes a hyperbola.

**The cross term ($2bxy$):**

- causes tilting of the ellipse
- couples $x$ and $y$
- indicates basis is not aligned with eigenvectors

---

## 7. Diagonalization removes cross terms

Any symmetric PSD matrix $A$ can be diagonalized:

$$A = P\Lambda P^T$$

If we rotate coordinates by $\beta = P^T\alpha$, then:

$$Q(\beta) = \lambda_1\beta_1^2 + \lambda_2\beta_2^2$$

All the cross-terms vanish. The ellipse becomes axis-aligned in the eigenvector basis.

**Eigenvalues control stretching:**

- Large $\lambda$ = short axis
- Small $\lambda$ = long axis

---

## 8. PSD condition in terms of eigenvalues

A matrix $A$ is PSD exactly when its eigenvalues satisfy $\lambda_i \ge 0$. This ensures the quadratic form is always non-negative:

$$\alpha^TA\alpha = \sum \lambda_i\beta_i^2 \ge 0.$$

**For kernels:**

- Gram matrix $K$ must be PSD
- This ensures it truly represents inner products in some feature space
- If $K$ were not PSD, such a feature space could not exist

Thus PSD = valid kernel.

---

## 9. Summary

- Dot-product kernels generate Gram matrices via $K(x_i, x_j)$.
- These matrices must be PSD to represent legitimate inner products.
- The dual formulation of many learning algorithms introduces $\alpha^TK\alpha$.
- This is a quadratic form whose geometry depends on eigenvalues of $K$.
- Cross terms (e.g., $2K_{12}\alpha_1\alpha_2$) are quadratic even though not squared.
- Diagonalizing $K$ removes cross terms and reveals eigenvalue structure.
- PSD kernels correspond to inner-product geometries that form ellipses.
- Non-PSD matrices correspond to impossible geometries and invalid kernels.

> **In short:** $K$ valid ⇔ $K$ PSD ⇔ $\alpha^TK\alpha \ge 0$ for all $\alpha$ ⇔ Realizable feature space ⇔ Sound geometry.

---

## 2D illustration showing the Gaussian PDF and RBF kernel intuitively

### 1D Gaussian PDF (centered at 0)

```
f(x)
^
|        *
|       * *
|      *   *
|     *     *
|    *       *
|   *         *
|  *           *
+-----------------> x
 -3 -2 -1  0  1  2  3
```

- Peak at 0 (mean $\mu = 0$)
- Decays smoothly as $x$ moves away
- Represents **probability density** of a random variable

### RBF Kernel (similarity to a point at 0)

```
K(x, 0)
^
|        *
|       * *
|      *   *
|     *     *
|    *       *
|   *         *
|  *           *
+-----------------> x
 -3 -2 -1  0  1  2  3
```

- Peak at $x = 0$ (point of reference)
- Decays with distance $\|x - 0\|$
- Represents **similarity**: closer points → higher value

### Observation

- Shape is **identical**: bell curve
- Difference is **meaning**:
  - Gaussian PDF → probability density
  - RBF kernel → similarity measure
- Both use `exp(-distance^2 / scaling)` form

## Topics

[[Dot product]] · [[Eigenvalues and eigenvectors]] · [[Kernels and SVM]] · [[Normal distribution (topic)]] · [[Probability density]] · [[Quadratic form]]
