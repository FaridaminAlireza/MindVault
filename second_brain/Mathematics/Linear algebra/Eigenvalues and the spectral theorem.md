---
type: concept
level: 3-advanced
subject: Linear algebra
source: mathematical_concepts/linalg_eigen_values_n_spectral_theorem.py
tags: [math/linear-algebra, level/3-advanced]
---
# Eigenvalues and the spectral theorem

Map: [[Linear algebra (map)]] · Source: `mathematical_concepts/linalg_eigen_values_n_spectral_theorem.py`

![[eigen_ellipse.png|560]]
*Figure: A symmetric matrix maps the unit circle to an ellipse whose axes are its orthogonal eigenvectors (1, 1)/√2 and (1, −1)/√2, stretched by the eigenvalues 3 and 1 (spectral theorem).*


*Eigenvalues and eigenvectors and also of symmetric matrices. Spectral theorem for real symmetric matrices (a real symmetric matrix $S$ has an orthonormal basis of eigenvectors and real eigenvalues).*

---

## What are eigenvalues and eigenvectors?

Let $A$ be an $n \times n$ matrix (real or complex). A scalar $\lambda$ and a non-zero vector $v \in \mathbb{R}^n$ (or $\mathbb{C}^n$) are called an eigenvalue and eigenvector of $A$ if

$$Av = \lambda v.$$

> **Interpretation:** applying the linear map $A$ to $v$ just stretches (by $\lambda$) and possibly flips it — it does not change the direction of $v$.

**To compute them:**

1. Solve $(A - \lambda I)v = 0$ for nonzero $v$.
2. Nontrivial solutions exist only when $\det(A - \lambda I) = 0$. This is because if $(A - \lambda I)$ has inverse, after multiplying both sides by the inverse of $(A - \lambda I)$, $v = 0$ will have the trivial solution.

   The polynomial $p(\lambda) = \det(A - \lambda I)$ is the **characteristic polynomial**; its roots are the eigenvalues.
3. For each eigenvalue $\lambda$, solve $(A - \lambda I)v = 0$ to get the eigenspace (all eigenvectors for that $\lambda$), whose dimension is the **geometric multiplicity**. The multiplicity of $\lambda$ as a root of $p(\lambda)$ is its **algebraic multiplicity**.

> Always: geometric multiplicity ≤ algebraic multiplicity.

---

## Special case: real symmetric matrices

A real matrix $S$ is symmetric if $S^T = S$. These matrices have special properties:

**Spectral theorem (real symmetric case) — statement (informal):** If $S$ is a real symmetric $n \times n$ matrix, then:

- All eigenvalues of $S$ are real.
- There exists an orthonormal basis of $\mathbb{R}^n$ consisting of eigenvectors of $S$.

Equivalently, there exists an orthogonal matrix $Q$ (i.e. $Q^TQ = I$) and a real diagonal matrix $\Lambda$ such that

$$S = Q\Lambda Q^T,$$

where $\Lambda$ contains the eigenvalues of $S$ on the diagonal.

**Consequences:**

- $S$ is diagonalizable by an orthogonal change of basis.
- $S$ is symmetric ⇒ "nice" spectral decomposition; eigenvectors for distinct eigenvalues are orthogonal.
- Quadratic form $x^TSx$ is easy to analyze in eigenbasis; signs of eigenvalues tell you definiteness.

---

## Example 1: 3x3 symmetric matrix (step-by-step)

Matrix:

$$S = \begin{bmatrix} 2 & 0 & 0 \\ 0 & 3 & 4 \\ 0 & 4 & 9 \end{bmatrix}$$

**1) Form $S - \lambda I$:**

$$S - \lambda I = \begin{bmatrix} 2-\lambda & 0 & 0 \\ 0 & 3-\lambda & 4 \\ 0 & 4 & 9-\lambda \end{bmatrix}$$

**2) Characteristic polynomial** $p(\lambda) = \det(S - \lambda I)$. Expand along first row (since two zeros):

$$
\begin{aligned}
p(\lambda) &= (2-\lambda) \det\begin{bmatrix} 3-\lambda & 4 \\ 4 & 9-\lambda \end{bmatrix} \\
&= (2-\lambda)\big((3-\lambda)(9-\lambda) - 16\big) \\
&= (2-\lambda)\big((27 - 12\lambda + \lambda^2) - 16\big) \\
&= (2-\lambda)(\lambda^2 - 12\lambda + 11)
\end{aligned}
$$

Set $p(\lambda) = 0$: $(2-\lambda)(\lambda^2 - 12\lambda + 11) = 0$

Solve factors:

- From first factor: $\lambda = 2$
- From quadratic: $\lambda = \frac{12 \pm \sqrt{144 - 44}}{2} = \frac{12 \pm \sqrt{100}}{2} = \frac{12 \pm 10}{2}$ ⇒ $\lambda = 11$ and $\lambda = 1$

**Eigenvalues:** $\lambda_1 = 2$, $\lambda_2 = 11$, $\lambda_3 = 1$ (all real, as expected for symmetric $S$)

**3) Eigenvectors** (solve $(S - \lambda I)v = 0$):

**For $\lambda = 2$:**

$$S - 2I = \begin{bmatrix} 0 & 0 & 0 \\ 0 & 1 & 4 \\ 0 & 4 & 7 \end{bmatrix}$$

Equations: $y + 4z = 0$, $4y + 7z = 0$. From first: $y = -4z$. Substitute: $4(-4z) + 7z = -16z + 7z = -9z = 0$ ⇒ $z = 0$ ⇒ $y = 0$. $x$ is free. Choose $x = 1$.

Eigenvector $v_1 = (1, 0, 0)^T$. (Check: $Sv_1 = (2,0,0)^T = 2v_1$)

**For $\lambda = 11$:**

$$S - 11I = \begin{bmatrix} -9 & 0 & 0 \\ 0 & -8 & 4 \\ 0 & 4 & -2 \end{bmatrix}$$

System (ignore first row → $x=0$):

- $-8y + 4z = 0$ ⇒ $z = 2y$
- $4y - 2z = 0$ ⇒ same relation

Choose $y = 1$ ⇒ $z = 2$. Eigenvector $v_2 = (0, 1, 2)^T$.
(Check: $Sv_2 = (0,\ 3\cdot1 + 4\cdot2,\ 4\cdot1 + 9\cdot2)^T = (0, 11, 22)^T = 11v_2$)

**For $\lambda = 1$:**

$$S - I = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 2 & 4 \\ 0 & 4 & 8 \end{bmatrix}$$

From first row: $x = 0$. From second: $2y + 4z = 0$ ⇒ $y = -2z$. Third: $4y + 8z = 0$ ⇒ same relation. Choose $z = 1$ ⇒ $y = -2$.

Eigenvector $v_3 = (0, -2, 1)^T$. (Or multiply by −1 → $(0, 2, -1)^T$)
(Check: $Sv_3 = (0,\ 3(-2)+4\cdot1,\ 4(-2)+9\cdot1)^T = (0, -6+4, -8+9)^T = (0, -2, 1)^T = 1 \cdot v_3$)

**4) Multiplicities:**

- Each eigenvalue appears once as a root of $p(\lambda)$: algebraic multiplicity (AM) = 1 for $\lambda = 2, 11, 1$.
- Eigenspaces each found to be 1-dimensional: geometric multiplicity (GM) = 1 for each eigenvalue.
- For symmetric matrices, AM = GM for all eigenvalues; matrix is diagonalizable.

**5) Orthonormal eigenvectors and spectral decomposition.** Normalize vectors:

| Vector | Norm | Normalized |
|---|---|---|
| $v_1 = (1,0,0)$ | 1 | $q_1 = (1,0,0)$ |
| $v_2 = (0,1,2)$ | $\sqrt{1^2 + 2^2} = \sqrt{5}$ | $q_2 = (0, 1/\sqrt5, 2/\sqrt5)$ |
| $v_3 = (0,2,-1)$ | $\sqrt{4 + 1} = \sqrt{5}$ | $q_3 = (0, 2/\sqrt5, -1/\sqrt5)$ |

Note: $q_2$ and $q_3$ are orthogonal to each other and to $q_1$.

Assemble $Q = [q_1\ q_2\ q_3]$, $\Lambda = \operatorname{diag}(2, 11, 1)$, then

$$S = Q\Lambda Q^T.$$

---

## Example 2: 3x3 non-symmetric matrix (Jordan upper-triangular example)

Matrix:

$$A = \begin{bmatrix} 2 & 1 & 0 \\ 0 & 2 & 1 \\ 0 & 0 & 2 \end{bmatrix}$$

This is an upper-triangular (Jordan block-like) matrix. Its eigenvalues are the diagonal entries (2, 2, 2).

**1) Characteristic polynomial:**

$$p(\lambda) = \det(A - \lambda I) = (2 - \lambda)^3$$

Eigenvalue: $\lambda = 2$ with algebraic multiplicity AM = 3.

**2) Solve $(A - 2I)v = 0$ to find eigenspace:**

$$A - 2I = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}$$

Let $v = (x, y, z)^T$. Then $(A - 2I)v = 0$ gives:

- $0x + 1y + 0z = 0$ ⇒ $y = 0$
- $0x + 0y + 1z = 0$ ⇒ $z = 0$
- $0 = 0$ (third row)

Thus $y = 0$, $z = 0$; $x$ is free. So eigenspace consists of vectors $(x, 0, 0)^T$ (one-dimensional). Geometric multiplicity GM = 1.

**Conclusion about diagonalizability:**

- Algebraic multiplicity AM(2) = 3.
- Geometric multiplicity GM(2) = 1.

> Because GM < AM, $A$ is **not diagonalizable**. In particular, $A$ has a single independent eigenvector $v = (1,0,0)^T$ (up to scaling). This matrix is similar to a Jordan block of size 3.

**General check:** Compute $Av$ for $v = (1,0,0)^T$: $Av = (2,0,0)^T = 2v$ ⇒ valid eigenvector.

For completeness, generalized eigenvectors exist (solve $(A - 2I)w = v$) and form a Jordan chain, but they are not eigenvectors.

---

## If A is symmetric then eigenvectors corresponding to distinct eigenvalues are always orthogonal

*Orthogonality of eigenvectors for symmetric (real) matrices — Step-by-step proof*

### 1) Statement (what we want to show)

Let $A$ be a real symmetric matrix ($A = A^T$). Show that eigenvectors belonging to *distinct* eigenvalues are orthogonal. Also explain what happens when eigenvalues are equal, and how to obtain an orthonormal basis of eigenvectors.

### 2) Setup (definitions and notation)

- $A$ is an $n \times n$ real matrix with $A = A^T$.
- $v$ and $w$ are two eigenvectors of $A$ with eigenvalues $\lambda$ and $\mu$ respectively:
  $$Av = \lambda v, \qquad Aw = \mu w.$$
- We use the standard real inner product: $x \cdot y = x^Ty$.
- **Goal:** show $v \cdot w = 0$ when $\lambda \ne \mu$.

### 3) Key property of symmetric matrices (used in the proof)

For any vectors $x$ and $y$ in $\mathbb{R}^n$, if $A = A^T$ then

$$x^T(Ay) = (Ax)^Ty.$$

This follows because $x^T(Ay)$ is a scalar and equals its transpose:

$$x^T(Ay) = (x^T(Ay))^T = y^TA^Tx = y^TAx = (Ax)^Ty.$$

So for symmetric $A$ we may interchange $A$ between the two slots of the inner product.

### 4) The proof (distinct eigenvalues)

Start from the two eigen-equations:

$$Av = \lambda v \quad (1) \qquad\qquad Aw = \mu w \quad (2)$$

Take the inner product of $v$ with (2):

$$v^T(Aw) = v^T(\mu w) = \mu(v^Tw). \quad (3)$$

Take the inner product of (1) with $w$ (equivalently the inner product of $Av$ with $w$):

$$(Av)^Tw = (\lambda v)^Tw = \lambda(v^Tw). \quad (4)$$

Use the symmetry property to equate the left-hand sides of (3) and (4): $v^T(Aw) = (Av)^Tw$. Therefore from (3) and (4) we get:

$$\mu(v^Tw) = \lambda(v^Tw).$$

Rearranging gives:

$$(\mu - \lambda)(v^Tw) = 0.$$

> If $\lambda \ne \mu$ then $\mu - \lambda \ne 0$, hence $v^Tw = 0$. That is, $v$ and $w$ are orthogonal.

### 5) What if λ = μ (repeated eigenvalue)

If two eigenvectors share the same eigenvalue, the above argument gives no information (it only yields $0 = 0$). In that case the eigenvectors lie in the same eigenspace (a subspace).

Any basis of that eigenspace is valid, and we can apply the Gram–Schmidt process (or orthonormal diagonalization theory) to choose an orthonormal basis of that eigenspace. Therefore for symmetric matrices we can always choose a full set of $n$ orthonormal eigenvectors (one for each dimension), i.e., $A$ is diagonalizable by an orthogonal matrix:

$$A = QDQ^T \quad \text{with } Q^TQ = I.$$

### 6) Complex case (Hermitian matrices)

For complex matrices $A$ with $A = A^*$, i.e. $A$ equals its conjugate transpose (Hermitian), the same proof works using the complex inner product $\langle x,y \rangle = x^*y$ (conjugate transpose of $x$ times $y$).

The key identity becomes $\langle x, Ay \rangle = \langle Ax, y \rangle$ and leads to orthogonality of eigenvectors for distinct eigenvalues. Repeated eigenvalues again allow orthonormalization within each eigenspace, so a Hermitian matrix has an orthonormal eigenbasis and is unitarily diagonalizable: $A = UDU^*$.

### 7) Short numeric example (real symmetric 2×2)

Let $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$. Its eigenvalues are $\lambda_1 = 3$ and $\lambda_2 = 1$.

Corresponding eigenvectors: $v_1 = [1, 1]^T$, $v_2 = [1, -1]^T$.

Their dot product: $v_1^Tv_2 = 1\cdot1 + 1\cdot(-1) = 0$ ⇒ orthogonal (as predicted).

### 8) Final remarks

- Distinct eigenvalues ⇒ eigenvectors are orthogonal for symmetric (or Hermitian) matrices.
- Repeated eigenvalues ⇒ eigenvectors need not be orthogonal automatically, but we can choose an orthonormal basis inside each eigenspace.
- Therefore every real symmetric matrix has a complete orthonormal set of eigenvectors and can be diagonalized by an orthogonal matrix.

---

## The eigenvalues in symmetric matrix are real

**Realness of eigenvalues:** If $S$ is real symmetric and $Sv = \lambda v$ with possibly complex $v$, take conjugate transpose $v^*S = \bar{\lambda}v^*$ (because $S^T = S$). Now compute:

$$v^*Sv = v^*(\lambda v) = \lambda(v^*v).$$

But also

$$v^*Sv = (v^*Sv)^* = \overline{v^*Sv} = \bar{\lambda}(v^*v).$$

So $\lambda(v^*v) = \bar{\lambda}(v^*v)$. Since $v \ne 0$ implies $v^*v > 0$, we get $\lambda = \bar{\lambda}$, i.e. $\lambda$ real.

---

> These two facts are central to proving the spectral theorem.

---

## Spectral Decomposition of a Real Symmetric Matrix

### 1) Setup and notation

Let $S$ be a real symmetric matrix, i.e. $S = S^T$. We know from the spectral theorem that any real symmetric matrix can be diagonalized by an orthogonal matrix.

That means there exists an orthogonal matrix $Q$ and a diagonal matrix $\Lambda$ (Greek letter "Lambda") such that

$$S = Q\Lambda Q^T$$

Here:

- $Q = [q_1\ q_2\ \dots\ q_n]$ is the matrix whose columns are the eigenvectors of $S$.
- Each $q_i$ is a unit-length (normalized) eigenvector.
- $\Lambda = \operatorname{diag}(\lambda_1, \lambda_2, \dots, \lambda_n)$ is a diagonal matrix containing the eigenvalues of $S$ on the diagonal.

The term "orthogonal matrix" means $Q$ satisfies $Q^TQ = I$, i.e., its columns are orthonormal:

$$q_i^Tq_j = 0 \text{ if } i \ne j, \qquad q_i^Tq_i = 1 \text{ for all } i.$$

### 2) What S = QΛQᵀ really means

If we expand this expression, we can write $S$ in terms of its eigenvectors and eigenvalues as a sum:

$$S = \lambda_1 q_1q_1^T + \lambda_2 q_2q_2^T + \dots + \lambda_n q_nq_n^T$$

This is equivalent to writing

$$S = \sum_{i=1}^{n} \lambda_i q_iq_i^T.$$

Each term $q_iq_i^T$ is a matrix formed by the *outer product* of $q_i$ with itself.

- The matrix $q_iq_i^T$ is called an *orthogonal projection matrix*. It projects any vector onto the direction of $q_i$.
- Because the $q_i$ are orthonormal, these projections are mutually orthogonal — each acts independently on its subspace.
- Each projection is *scaled* by the corresponding eigenvalue $\lambda_i$.

> So $S$ can be thought of as a sum of "scaled projections" onto its eigenvector directions. This expression is called the **spectral decomposition** or **eigendecomposition** of $S$.

### 3) Interpreting QᵀSQ = Λ

Multiplying both sides of $S = Q\Lambda Q^T$ by $Q^T$ on the left and $Q$ on the right, we get:

$$Q^TSQ = \Lambda$$

This means that in the *coordinate system defined by the eigenvectors* (the "eigenbasis"), the matrix $S$ acts as a purely diagonal matrix $\Lambda$. That is, in this basis, $S$ simply scales each coordinate by $\lambda_i$ without mixing them.

So in the standard basis, $S$ might "mix" components, but in the eigenbasis, it acts in a perfectly simple way.

### 4) Connection with positive definiteness

If all eigenvalues $\lambda_i$ are positive ($\lambda_i > 0$ for all $i$), then for any nonzero vector $x$, we have:

$$
\begin{aligned}
x^TSx &= x^T(Q\Lambda Q^T)x \\
&= (Q^Tx)^T\Lambda(Q^Tx) \\
&= \sum \lambda_i (y_i)^2,
\end{aligned}
$$

where $y = Q^Tx$ (a rotated version of $x$).

Since $\lambda_i > 0$ and $(y_i)^2 \ge 0$, the sum is strictly positive for any nonzero $x$. Therefore, $S$ is **positive definite**.

### 5) Key takeaways

- The columns of $Q$ are orthonormal eigenvectors of $S$.
- $\Lambda$ is the diagonal matrix of eigenvalues.
- The relation $S = Q\Lambda Q^T$ is called the spectral decomposition.
- It shows that $S$ can be represented as a weighted sum of orthogonal projections onto its eigenvectors.
- $Q^TSQ = \Lambda$ means the matrix becomes diagonal when expressed in its eigenbasis.
- If all eigenvalues are positive, $S$ is positive definite.

This decomposition is fundamental in many areas: principal component analysis (PCA), quadratic forms, optimization, and numerical linear algebra.

---

## How to compute numerically (practical recipe)

For a real symmetric matrix $S$:

1. **Use a reliable algorithm:** QR algorithm specialized to symmetric matrices (or divide-and-conquer, or tridiagonalization + QR) — these exploit symmetry for numerical stability.
2. **If you compute by hand (small n):**
   - Form characteristic polynomial, find eigenvalues.
   - For each eigenvalue, solve $(S - \lambda I)v = 0$.
   - Apply Gram–Schmidt only if an eigenspace has dimension > 1 (to produce orthonormal eigenvectors inside that eigenspace).
3. **Normalize** all eigenvectors to length 1; assemble $Q$. Then check $Q^TQ = I$ and $Q^TSQ$ is diagonal.

## Topics

[[Dot product]] · [[Eigenvalues and eigenvectors]] · [[Orthogonality]] · [[Periodogram and spectrum]] · [[Principal component analysis]] · [[QR and Gram–Schmidt]] · [[Quadratic form]]
