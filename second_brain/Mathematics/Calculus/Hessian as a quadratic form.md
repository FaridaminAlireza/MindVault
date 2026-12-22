---
type: concept
subject: Calculus
---
# Hessian as a quadratic form

Index: [[Mathematics/Calculus/index|Calculus]]

> [!abstract] ⁂
> The **Hessian** $H$ (matrix of second partial derivatives) describes the curvature of a function of several variables near a point, through the quadratic form $\mathbf{h}^\top H \mathbf{h}$ that appears in the second-order Taylor term. This note defines quadratic forms, connects them to the Hessian and works examples. Next: [[Multivariable calculus#Second derivative test - Hessian determinant and eigenvalues|Second derivative test - Hessian determinant and eigenvalues]]; see [[Quadratic forms]].

![[quadratic_forms.png|620]]
*Figure: Level sets of the quadratic form xᵀAx: when both eigenvalues are positive they are ellipses (axes along the eigenvectors); with eigenvalues of opposite sign they are hyperbolas.*

## Key idea

### 1. Quadratic Form

A quadratic form in variables $x_1, x_2, \dots, x_n$ is:

$$Q(x) = \sum_{i,j} a_{ij}\, x_i\, x_j$$

This can be written in matrix form:

$$Q(x) = x^T A x$$

Where:

- $x = [x_1, x_2, \dots, x_n]^T$
- $A$ is an $n \times n$ symmetric matrix (Off-diagonal elements are half the coefficients of cross-terms.)

---

### 3. Hessian and Quadratic Forms

The Hessian of a scalar function $f(x_1, \dots, x_n)$ is the matrix of second derivatives:

$$H(f) = \left[\frac{\partial^2 f}{\partial x_i\, \partial x_j}\right]$$

- For a quadratic form $f(x) = x^T A x$, the Hessian is simply:
  $$H(f) = 2A$$
- **Example:** $f(x, y, z) = x^2 + 2xy + 4xz + 3y^2 + 6yz + 5z^2$

$$H(f) = 2 \begin{bmatrix} 1 & 1 & 2 \\ 1 & 3 & 3 \\ 2 & 3 & 5 \end{bmatrix} = \begin{bmatrix} 2 & 2 & 4 \\ 2 & 6 & 6 \\ 4 & 6 & 10 \end{bmatrix}$$

---

### 4. Generalization to Higher-Order Forms

**Cubic form (degree 3):**

$$Q(x) = \sum_{i,j,k} a_{ijk}\, x_i\, x_j\, x_k$$

- Represented by a 3D tensor $A_{ijk}$
- Symmetric: $a_{ijk} = a_{jik} = \dots$ (all permutations)

---

## Example

### 2. Examples

**Example 1: 2 variables**

$$Q(x, y) = 3x^2 + 2xy + y^2$$

Matrix form:

$$A = \begin{bmatrix} 3 & 1 \\ 1 & 1 \end{bmatrix}$$

**Check:**

$$x^T A x = [x\ y] \begin{bmatrix} 3 & 1 \\ 1 & 1 \end{bmatrix} [x\ y]^T = 3x^2 + 2xy + y^2$$

**Example 2: 3 variables**

$$Q(x, y, z) = x^2 + 2xy + 4xz + 3y^2 + 6yz + 5z^2$$

Matrix form:

$$A = \begin{bmatrix} 1 & 1 & 2 \\ 1 & 3 & 3 \\ 2 & 3 & 5 \end{bmatrix}$$

---

### Hessian Calculation Examples

**Example: 3-variable function**

Let:

$$f(x, y, z) = x^2 + 2xy + 4xz + 3y^2 + 6yz + 5z^2$$

**Step 1: Variables** — $x, y, z$

**Step 2: First derivatives**

$$\frac{\partial f}{\partial x} = 2x + 2y + 4z, \qquad \frac{\partial f}{\partial y} = 2x + 6y + 6z, \qquad \frac{\partial f}{\partial z} = 4x + 6y + 10z$$

**Step 3: Second derivatives**

| | $\partial/\partial x$ | $\partial/\partial y$ | $\partial/\partial z$ |
|---|---|---|---|
| $\partial f/\partial x$ | $\partial^2 f/\partial x^2 = 2$ | $\partial^2 f/\partial x\partial y = 2$ | $\partial^2 f/\partial x\partial z = 4$ |
| $\partial f/\partial y$ | $\partial^2 f/\partial y\partial x = 2$ | $\partial^2 f/\partial y^2 = 6$ | $\partial^2 f/\partial y\partial z = 6$ |
| $\partial f/\partial z$ | $\partial^2 f/\partial z\partial x = 4$ | $\partial^2 f/\partial z\partial y = 6$ | $\partial^2 f/\partial z^2 = 10$ |

**Step 4: Hessian matrix**

$$H(f) = \begin{bmatrix} 2 & 2 & 4 \\ 2 & 6 & 6 \\ 4 & 6 & 10 \end{bmatrix}$$
