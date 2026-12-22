---
type: concept
level: 3-advanced
subject: Linear algebra
source: mathematical_concepts/linalg_stochastic_mahalanobis_dist.py
part_of: "[[Mahalanobis distance]]"
tags: [math/linear-algebra, level/3-advanced]
---
# SPD matrices and vectors

Part 3 of [[Mahalanobis distance]] · Map: [[Linear algebra (map)]]

> [!abstract] Overview *(added)*
> A symmetric positive definite (SPD) matrix — such as a covariance matrix — acts on any vector in a simple way: split the vector along the matrix's orthogonal eigenvectors, stretch each part by its (positive) eigenvalue, and add the parts back. No other directions are involved. This note states that fact, explains why, and checks it on a small numerical example. Related: [[What eigen-decomposition means]], [[Eigenvalues and the spectral theorem]].

## ✔ FACT: An SPD matrix transforms *any* vector only through its eigenvector directions

For any SPD matrix $\Sigma$ and any vector $v$:

$$\Sigma v = \sum_i \lambda_i \langle v, e_i \rangle\, e_i$$

This states:

- $\langle v, e_i \rangle$ = projection of $v$ onto eigenvector $e_i$
- $\lambda_i$ = eigenvalue
- each component is scaled and recombined along the same eigenvector directions

This means:

- $v$ is decomposed using only the eigenvectors $e_1, \dots, e_n$
- Each part is scaled by the corresponding eigenvalue $\lambda_i$
- The output $\Sigma v$ is a mixture of those same eigenvectors and no others
- No new directions appear

> So an SPD matrix cannot create components outside its eigenvector directions.

This is true not because SPD matrices are special, but because all real symmetric matrices admit a basis of orthogonal eigenvectors. SPD matrices are a *subset* of symmetric matrices with the additional property $\lambda_i > 0$.

---

## ✔ WHY no other directions appear?

Because symmetric matrices have orthogonal diagonalization:

$$\Sigma = Q \Lambda Q^T$$

Where:

- $Q$ is an orthonormal basis (eigenvectors)
- $\Lambda$ is diagonal (eigenvalues)

So:

$$\Sigma v = Q \Lambda Q^T v$$

Meaning:

1. $Q^T v$ → expresses $v$ entirely in the eigenvector basis
2. $\Lambda (Q^T v)$ → scales each eigen-basis component
3. $Q(\dots)$ → recombines those eigenvectors, still only using eigenvectors

At no point does the matrix introduce a direction outside the span of the eigenvectors — because the eigenvectors *already* form the entire basis of $\mathbb{R}^n$.

---

## ✔ Very simple analogy

Think of eigenvectors as "the native axes" of the matrix. Any vector you feed the matrix gets translated into that coordinate system, stretched along those axes, and then translated back.

So the transformation always stays inside that eigenvector system.

---

## ✔ Important subtlety (but essential)

The output does not necessarily point purely in one eigenvector direction, unless:

- $v$ is itself an eigenvector, OR
- it has nonzero component only along one eigenvector

Usually $v$ has parts along multiple eigenvectors, so the result is a *combination* of eigen-directions:

$$\Sigma v = \lambda_1 c_1 e_1 + \lambda_2 c_2 e_2 + \dots$$

But the space of directions is limited to those eigenvectors — the matrix cannot "invent" new ones.

---

## ✔ Tiny numeric illustration

Given:

$$e_1 = [1, 1] / \sqrt{2}, \qquad e_2 = [1, -1] / \sqrt{2}$$

Any vector $v = [a, b]$ can be written uniquely as:

$$v = c_1 e_1 + c_2 e_2$$

Then:

$$\Sigma v = \lambda_1 c_1 e_1 + \lambda_2 c_2 e_2$$

No third direction. No arbitrary mixing. Only scaled eigenvectors.

---

## ✔ Final statement

> Any general vector multiplied by an SPD matrix is transformed ONLY by scaling its components along the eigenvectors of the SPD matrix.
> No other directions are introduced.
> This is a fundamental consequence of the fact that SPD (and all symmetric) matrices possess an orthonormal eigenbasis.

← [[The expression (x−y)ᵀ Σ⁻¹ (x−y)]] · [[Symmetric matrices acting on vectors]] →

## Topics

[[Eigenvalues and eigenvectors]] · [[Mahalanobis distance (topic)]] · [[Orthogonality]]
