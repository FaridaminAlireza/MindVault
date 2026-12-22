---
type: concept
subject: Linear algebra
---
# Orthogonal matrices

Index: [[Mathematics/Linear algebra/index|Linear algebra index]]

## Key idea

### Orthogonal matrices - definition and properties

*Orthogonal Matrices — Definition, Derivation, and Properties*

#### 1. Definition

**Orthogonal vectors:** Two vectors are orthogonal if their dot product is zero. In mathematical terms, for vectors $u$ and $v$,

$$u \cdot v = 0 \iff u \text{ and } v \text{ are orthogonal.}$$

**Orthonormal vectors:** Two vectors are orthonormal if they are both orthogonal and each has a magnitude (length) of 1. That is, for vectors $u$ and $v$,

$$u \cdot v = 0 \text{ and } \|u\| = \|v\| = 1 \iff u \text{ and } v \text{ are orthonormal.}$$

A square matrix $Q \in \mathbb{R}^{n \times n}$ is **orthogonal** if:

$$Q^T Q = Q Q^T = I$$

Equivalently, $Q^{-1} = Q^T$.

#### 2. Geometric meaning

Orthogonal matrices preserve the Euclidean inner product, lengths, and angles. For any $x, y \in \mathbb{R}^n$:

$$(Qx) \cdot (Qy) = x \cdot y$$

Hence norms are preserved: $\|Qx\| = \|x\|$.

#### 3. Deriving the orthogonality condition

Start from the requirement that a linear map $Q$ preserves inner products:

$$(Qx) \cdot (Qy) = x \cdot y \quad \text{for all } x, y \in \mathbb{R}^n.$$

Write using transpose:

$$(Qx)^T (Qy) = x^T Q^T Q y.$$

This must equal $x^T y$ for all $x, y$, therefore: $Q^T Q = I$. Thus $Q$ is orthogonal.

#### 4. Column-orthonormality

Let $Q = [q_1, q_2, \dots, q_n]$ with columns $q_i \in \mathbb{R}^n$. Then

$$Q^T Q = [\, q_i^T q_j \,]_{i,j=1..n}.$$

For $Q^T Q = I$ we require:

$$q_i^T q_j = 0 \text{ if } i \ne j, \quad \text{and} \quad q_i^T q_i = 1.$$

So columns are an orthonormal set.

#### 5. Row-orthonormality

Because $QQ^T = I$ also holds for orthogonal $Q$, the rows of $Q$ are orthonormal as well.

#### 6. Example — 2×2 rotation

Let

$$Q = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}.$$

Compute $Q^T Q$; using $\cos^2\theta + \sin^2\theta = 1$ we get $I$, so $Q$ is orthogonal. This matrix represents a rotation by angle $\theta$ (determinant +1).

#### 7. Proof that orthogonal $Q$ preserves lengths and inner products

For any $x \in \mathbb{R}^n$:

$$\|Qx\|^2 = (Qx)^T (Qx) = x^T Q^T Q x = x^T x = \|x\|^2.$$

For any $x, y$:

$$(Qx)\cdot(Qy) = x^T Q^T Q y = x^T y.$$

#### 8. Properties

- **Inverse:** $Q^{-1} = Q^T$.
- **Determinant:** $\det(Q) = \pm 1$. Matrices with det = +1 form the special orthogonal group $SO(n)$ (rotations).
- **Eigenvalues:** all eigenvalues $\lambda$ satisfy $|\lambda| = 1$ (for real orthogonal matrices, eigenvalues are $\pm 1$ or complex conjugate pairs on the unit circle).
- **Composition:** product of orthogonal matrices is orthogonal; the set of orthogonal matrices $O(n)$ forms a group under multiplication.
- **Orthogonal diagonalization:** symmetric matrices with an orthonormal set of eigenvectors can be diagonalized as $A = Q \Lambda Q^T$ with $Q$ orthogonal.

#### 9. Constructing orthogonal matrices

- Gram-Schmidt Orthogonalization

#### 10. Remarks and summary

- Orthogonal matrices represent rigid motions that preserve distances and angles: rotations, reflections, and combinations.
- To verify orthogonality numerically, check that $Q^T Q \approx I$ within numerical tolerance.
- Orthogonalization algorithms (Gram–Schmidt, modified Gram–Schmidt, QR factorization) are practical ways to derive orthogonal matrices from arbitrary matrices.

### Gram–Schmidt orthogonalization

![[gram_schmidt.png|560]]
*Figure: One Gram–Schmidt step: remove from v₂ its projection onto u₁; what remains, u₂, is orthogonal to u₁ (normalise both to get an orthonormal basis).*


*Gram-Schmidt Orthogonalization*

#### Prerequisites

Before understanding Gram-Schmidt, you should be familiar with:

1. **Vectors:** Concept of a vector in $\mathbb{R}^n$ (e.g., $[1, 2, 3]$).
2. **Vector operations:** Vector addition, scalar multiplication.
3. **Dot product:** For vectors $u$ and $v$ in $\mathbb{R}^n$: $u \cdot v = \sum u_i v_i$
4. **Norm (length) of a vector:** $\|v\| = \sqrt{v \cdot v}$
5. **Linear independence:** A set of vectors $\{v_1, v_2, \dots, v_n\}$ is linearly independent if no vector can be written as a linear combination of the others.

---

#### Purpose of Gram-Schmidt

Given a set of linearly independent vectors $\{v_1, v_2, \dots, v_n\}$, Gram-Schmidt produces an orthogonal (or orthonormal) set $\{u_1, u_2, \dots, u_n\}$ that spans the same space:

- **Orthogonal:** $u_i \cdot u_j = 0$ for $i \ne j$
- **Orthonormal:** $u_i \cdot u_j = 0$ for $i \ne j$ and $\|u_i\| = 1$

---

#### Gram-Schmidt Procedure

**Step 1: Start with the first vector.** Set $u_1 = v_1$

**Step 2: Orthogonalize the next vector.** For $v_2$:

$$u_2 = v_2 - \operatorname{proj}_{u_1}(v_2), \qquad \operatorname{proj}_{u_1}(v_2) = \frac{v_2 \cdot u_1}{u_1 \cdot u_1}\, u_1$$

**Step 3: Repeat for subsequent vectors.** For $v_3$:

$$u_3 = v_3 - \operatorname{proj}_{u_1}(v_3) - \operatorname{proj}_{u_2}(v_3), \qquad \operatorname{proj}_{u_i}(v_3) = \frac{v_3 \cdot u_i}{u_i \cdot u_i}\, u_i$$

**Step 4: (Optional) Normalize to get orthonormal vectors.**

$$e_i = \frac{u_i}{\|u_i\|}$$

---

#### Example

Let's orthonormalize the following set of 2D vectors: $v_1 = [1, 1]$, $v_2 = [1, 0]$

**Step 1: Start with $u_1$.** $u_1 = v_1 = [1, 1]$

**Step 2: Orthogonalize $v_2$.** $\operatorname{proj}_{u_1}(v_2) = \frac{v_2 \cdot u_1}{u_1 \cdot u_1}\, u_1$

- $v_2 \cdot u_1 = (1\cdot1 + 0\cdot1) = 1$
- $u_1 \cdot u_1 = (1\cdot1 + 1\cdot1) = 2$
- $\operatorname{proj}_{u_1}(v_2) = (1/2) \cdot [1, 1] = [0.5, 0.5]$

$$u_2 = v_2 - \operatorname{proj}_{u_1}(v_2) = [1, 0] - [0.5, 0.5] = [0.5, -0.5]$$

**Step 3: Normalize to get orthonormal vectors.**

- $e_1 = u_1 / \|u_1\| = [1, 1] / \sqrt{1^2 + 1^2} = [1, 1] / \sqrt{2} = [0.707, 0.707]$
- $e_2 = u_2 / \|u_2\| = [0.5, -0.5] / \sqrt{0.5^2 + (-0.5)^2} = [0.5, -0.5] / \sqrt{0.5} = [0.707, -0.707]$

**Result:**

- Orthogonal vectors: $u_1 = [1, 1]$, $u_2 = [0.5, -0.5]$
- Orthonormal vectors: $e_1 = [0.707, 0.707]$, $e_2 = [0.707, -0.707]$

---

#### Example in 3D

$v_1 = [1, 1, 0]$, $v_2 = [1, 0, 1]$, $v_3 = [0, 1, 1]$

**Step 1:** $u_1 = v_1 = [1, 1, 0]$

**Step 2:** $u_2 = v_2 - \operatorname{proj}_{u_1}(v_2)$

- $v_2 \cdot u_1 = 1\cdot1 + 0\cdot1 + 1\cdot0 = 1$
- $u_1 \cdot u_1 = 1^2 + 1^2 + 0^2 = 2$
- $\operatorname{proj}_{u_1}(v_2) = (1/2) \cdot [1, 1, 0] = [0.5, 0.5, 0]$
- $u_2 = [1, 0, 1] - [0.5, 0.5, 0] = [0.5, -0.5, 1]$

**Step 3:** $u_3 = v_3 - \operatorname{proj}_{u_1}(v_3) - \operatorname{proj}_{u_2}(v_3)$

- $\operatorname{proj}_{u_1}(v_3) = \frac{v_3 \cdot u_1}{u_1 \cdot u_1}\, u_1$
  - $v_3 \cdot u_1 = 0\cdot1 + 1\cdot1 + 1\cdot0 = 1$
  - $\operatorname{proj}_{u_1}(v_3) = (1/2) \cdot [1, 1, 0] = [0.5, 0.5, 0]$
- $\operatorname{proj}_{u_2}(v_3) = \frac{v_3 \cdot u_2}{u_2 \cdot u_2}\, u_2$
  - $v_3 \cdot u_2 = 0\cdot0.5 + 1\cdot(-0.5) + 1\cdot1 = -0.5 + 1 = 0.5$
  - $u_2 \cdot u_2 = 0.5^2 + (-0.5)^2 + 1^2 = 0.25 + 0.25 + 1 = 1.5$
  - $\operatorname{proj}_{u_2}(v_3) = (0.5 / 1.5) \cdot [0.5, -0.5, 1] = (1/3) \cdot [0.5, -0.5, 1] = [0.1667, -0.1667, 0.3333]$
- $u_3 = v_3 - \operatorname{proj}_{u_1}(v_3) - \operatorname{proj}_{u_2}(v_3) = [0, 1, 1] - [0.5, 0.5, 0] - [0.1667, -0.1667, 0.3333]$
- $u_3 = [-0.6667, 0.6667, 0.6667]$

**Step 4:** Normalize to get orthonormal vectors $e_1, e_2, e_3$.

---

#### In Summary

- Gram-Schmidt takes linearly independent vectors and makes them orthogonal/orthonormal.
- It uses projection subtraction repeatedly.
- Orthonormal sets are extremely useful in QR decomposition, eigenvector computations, and numerical linear algebra.
