---
type: concept
level: 2-core
subject: Linear algebra
source: mathematical_concepts/linalg_orthonormal_bases.py
tags: [math/linear-algebra, level/2-core]
---
# Orthonormal bases

Map: [[Linear algebra (map)]] · Source: `mathematical_concepts/linalg_orthonormal_bases.py`


*Mapping coordinates into an orthonormal basis*

> If $\{e_1,\dots,e_k\}$ is an orthonormal basis, the coordinates of a vector $v$ in that basis are simply the dot products $c_i = v \cdot e_i$. If you start with some other basis, use Gram–Schmidt to make it orthonormal first.

---

## 1) Problem setup (example)

Work in $\mathbb{R}^3$. Start with a non-orthonormal basis of a 2-dimensional subspace:

$$u_1 = (1, 1, 0), \qquad u_2 = (1, 0, 1)$$

and take the input vector

$$v = (2, 1, 1)$$

**Goal:** find coordinates of $v$ in an orthonormal basis for $\operatorname{span}\{u_1, u_2\}$.

---

## 2) Orthonormalize the basis (Gram–Schmidt)

**Step 2.1 — first orthonormal vector $e_1$:**

$$\|u_1\| = \sqrt{2}, \qquad e_1 = (1/\sqrt{2},\ 1/\sqrt{2},\ 0)$$

**Step 2.2 — make $u_2$ orthogonal to $e_1$:**

$$\operatorname{proj}_{e_1}(u_2) = (u_2 \cdot e_1)e_1 = (1/\sqrt{2})e_1$$

$$v_2 = u_2 - \operatorname{proj}_{e_1}(u_2) = (1,0,1) - (\tfrac12,\tfrac12,0) = (\tfrac12, -\tfrac12, 1)$$

**Step 2.3 — normalize $v_2$ to get $e_2$:**

$$\|v_2\| = \sqrt{3/2} = \sqrt{6}/2, \qquad e_2 = (1/\sqrt{6},\ -1/\sqrt{6},\ 2/\sqrt{6})$$

Now $\{e_1, e_2\}$ is an orthonormal basis.

---

## 3) Compute coordinates of v in the orthonormal basis

$$c_1 = v \cdot e_1 = 3/\sqrt{2}, \qquad c_2 = v \cdot e_2 = 3/\sqrt{6}$$

Coordinates of $v$ relative to $\{e_1, e_2\}$:

$$[v]_{(e_1,e_2)} = [3/\sqrt{2},\ 3/\sqrt{6}]^T$$

**Reconstruction check:** $(3/\sqrt{2})e_1 + (3/\sqrt{6})e_2 = (2, 1, 1) = v$

---

## 4) Matrix viewpoint

Matrix $Q = [e_1\ e_2]$. Then:

- $c = Q^Tv$
- Projection onto the span: $\operatorname{proj}(v) = QQ^Tv$ (reconstruction of $v$)

If $Q$ is square and orthonormal, $Q^{-1} = Q^T$.

---

## 5) Orthogonal projection explained

Projection means finding the point $v_S$ inside the subspace $S = \operatorname{span}\{e_1, e_2, \dots\}$ that is closest to $v$, such that $v - v_S \perp S$.

For orthonormal basis:

$$\operatorname{proj}_S(v) = (v \cdot e_1)e_1 + (v \cdot e_2)e_2 + \dots = QQ^Tv$$

**Example** (same as before):

- $v = (2,1,1)$
- $c_1 = 3/\sqrt{2}$, $c_2 = 3/\sqrt{6}$
- $\operatorname{proj}_S(v) = c_1 e_1 + c_2 e_2 = (2,1,1)$

Since $v$ already lies in the span, projection equals $v$.

---

## 6) Matrix computation example for QQᵀv

$$Q = \begin{bmatrix} 0.7071 & 0.4082 \\ 0.7071 & -0.4082 \\ 0.0000 & 0.8165 \end{bmatrix}, \qquad v = [2, 1, 1]^T$$

**Step 1:** $Q^Tv = [2.1213,\ 1.2247]^T$

**Step 2:**

$$Q(Q^Tv) = \begin{bmatrix} 0.7071 & 0.4082 \\ 0.7071 & -0.4082 \\ 0.0000 & 0.8165 \end{bmatrix} \begin{bmatrix} 2.1213 \\ 1.2247 \end{bmatrix} = (2, 1, 1)$$

$v$ lies entirely in the plane spanned by $e_1$ and $e_2$.

---

## 7) Interpretation of coordinates c₁, c₂ and relation to eigenvalues

- $c_i = v \cdot e_i$ are the coordinate scalars — they tell how much $v$ points along each orthonormal direction.
- They are **not eigenvalues** by themselves.

Eigenvalues appear only when there is a linear operator $A$ such that $Ae_i = \lambda_i e_i$. Then, projecting $v$ along each eigenvector $e_i$ gives the decomposition of $v$ in the eigenbasis.

$$c_i = v \cdot e_i, \qquad Ae_i = \lambda_i e_i.$$

Applying $A$ to $v$ scales each component $c_i$ by the corresponding eigenvalue $\lambda_i$:

$$Av = \sum c_i \lambda_i e_i.$$

> So eigenvalues describe how the operator scales eigenvectors, while $c_i$ describe how $v$ is composed of those directions.

### General proof: Why Av = Σ cᵢ λᵢ eᵢ holds

**Assume:**

- $A$ is a diagonalizable (or symmetric) linear operator on $\mathbb{R}^n$.
- $\{e_1, e_2, \dots, e_n\}$ are orthonormal eigenvectors of $A$.
- The corresponding eigenvalues are $\{\lambda_1, \lambda_2, \dots, \lambda_n\}$, meaning $Ae_i = \lambda_i e_i$ for all $i$.

Let any vector $v \in \mathbb{R}^n$ be expressed as a linear combination of these eigenvectors:

$$v = \sum_i c_i e_i$$

where $c_i = v \cdot e_i$ are the coordinates of $v$ in the eigenbasis.

**Goal:** Prove that $Av = \sum_i c_i \lambda_i e_i$.

**Proof:**

1. Start from the linearity of $A$:
   $$A(v) = A\Big(\sum_i c_i e_i\Big) = \sum_i A(c_i e_i)$$
2. Constants can be factored out of linear maps:
   $$\sum_i A(c_i e_i) = \sum_i c_i A(e_i)$$
3. Use the eigenvector property $Ae_i = \lambda_i e_i$:
   $$\sum_i c_i A(e_i) = \sum_i c_i (\lambda_i e_i)$$
4. Simplify notation:
   $$Av = \sum_i c_i \lambda_i e_i$$

This completes the proof.

**Interpretation:**

- Each component of $v$ in the eigenbasis (the $c_i$) is scaled by its corresponding eigenvalue $\lambda_i$ when $A$ acts on $v$.
- So $A$ acts as a *diagonal operator* in the eigenbasis.

**Matrix form equivalence:** Let $Q = [e_1\ e_2\ \dots\ e_n]$ and $\Lambda = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. Then for any $v$:

$$v = Qc \quad \text{where} \quad c = Q^Tv.$$

$$Av = Q\Lambda Q^Tv = Q\Lambda c = \sum_i \lambda_i c_i e_i.$$

Hence the identity holds both in vector and matrix form.

**Geometric meaning:** $A$ simply stretches or compresses $v$ along each eigenvector direction $e_i$ by factor $\lambda_i$.

### Why A = QΛQᵀ? Spectral decomposition

- Suppose $A$ is a real symmetric matrix (or more generally diagonalizable with an orthonormal eigenbasis).
- Let $e_1,\dots,e_n$ be orthonormal eigenvectors of $A$ and $\lambda_1,\dots,\lambda_n$ their eigenvalues, so $Ae_i = \lambda_i e_i$.
- Put the eigenvectors as columns of $Q$: $Q = [e_1\ e_2\ \dots\ e_n]$. Then $Q$ is orthogonal: $Q^TQ = I$.
- Let $\Lambda = \operatorname{diag}(\lambda_1,\dots,\lambda_n)$. The eigen-equations for all columns can be written together as: $AQ = Q\Lambda$.
- Multiply on the right by $Q^T$ and use $QQ^T = I$ to get:
  $$A = Q\Lambda Q^T.$$
  This is the spectral (eigendecomposition) of $A$.

> **Interpretation:** write $A$ as: rotate to eigenbasis ($Q^T$), scale each coordinate by $\Lambda$, rotate back ($Q$).

### Coordinates in eigenbasis, and effect of A

- Coordinates of a vector $v$ in the eigenbasis are given by $c = Q^Tv$. So $v = Qc$ and $c_i = v \cdot e_i$.
- Apply $A$:
  $$Av = (Q\Lambda Q^T)v = Q\Lambda(Q^Tv) = Q\Lambda c.$$
- $\Lambda c = (\lambda_1 c_1, \lambda_2 c_2, \dots, \lambda_n c_n)^T$.
- Therefore:
  $$Av = Q(\Lambda c) = \sum_i (\lambda_i c_i) e_i.$$
  So, in the eigenbasis, coordinates are simply scaled: $c'_i = \lambda_i c_i$. In other words, $A$ multiplies the coefficient along each eigenvector $e_i$ by the eigenvalue $\lambda_i$.

**Geometric intuition:**

- $Q^T$: change coordinates from standard basis to eigenbasis (express vector in eigen-directions).
- $\Lambda$: scale each eigen-coordinate independently by $\lambda_i$.
- $Q$: convert scaled coordinates back to the original coordinate system.
- So $A$ acts by "rotate → scale → rotate back".

---

## 8) Summary formulas

| | |
|---|---|
| Coordinates | $c = Q^Tv$ |
| Projection | $v_{\text{proj}} = QQ^Tv$ |
| Residual | $r = v - v_{\text{proj}}$ (orthogonal to subspace) |

If basis vectors are eigenvectors of a symmetric matrix $A$:

$$Av = Q\Lambda Q^Tv = \sum \lambda_i c_i e_i$$

### Are eigenvectors normalized / orthonormal?

Eigenvectors are not always normalized by default. An eigenvector $v$ multiplied by any non-zero scalar $c$ (i.e., $cv$) is still an eigenvector for the same eigenvalue. The length of an eigenvector is arbitrary by definition, although they can be scaled (normalized) to unit length for convenience. Furthermore, eigenvectors do not always form an orthonormal basis (a set of mutually orthogonal unit vectors) for the entire vector space.

This depends on the specific matrix:

- **General Matrices:** For most matrices, eigenvectors are neither necessarily orthogonal nor do they always form a complete basis.
- **Normal (e.g., Real Symmetric) Matrices:** A special class of matrices called normal matrices (which includes all real symmetric matrices) is guaranteed to have a full set of eigenvectors that can be chosen to form an orthonormal basis. For these matrices, eigenvectors corresponding to distinct eigenvalues are automatically orthogonal.

> In essence, while you can always normalize any given non-zero eigenvector to unit length, the set of all eigenvectors for a general matrix may not be orthogonal to each other, nor form a complete basis.

## Topics

[[Eigenvalues and eigenvectors]] · [[Orthogonality]] · [[Periodogram and spectrum]] · [[QR and Gram–Schmidt]] · [[Span and rank (topic)]]
