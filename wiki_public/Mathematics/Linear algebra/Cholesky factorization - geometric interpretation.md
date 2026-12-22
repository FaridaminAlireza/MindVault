---
type: concept
level: 3-advanced
subject: Linear algebra
source: mathematical_concepts/linalg_cholesky_factorization.py
part_of: "[[Cholesky factorization]]"
tags: [math/linear-algebra, level/3-advanced]
---
# Cholesky factorization: geometric interpretation

Part 2 of [[Cholesky factorization]] · Map: [[Linear algebra (map)]]

> [!abstract] Overview *(added)*
> Why does every symmetric positive definite matrix $A$ factor as $A = LL^\top$ with $L$ lower triangular? The geometric view: $A$ is a table of inner products (a Gram matrix) of some vectors, and Cholesky finds coordinates for those vectors in which each new vector adds only one new direction — which is exactly what [[Gram–Schmidt orthogonalization|Gram–Schmidt]] does. The note then proves existence and uniqueness. Start with [[Cholesky factorization - introduction]].

## Visual / geometric interpretation (intuition)

Think of a symmetric positive-definite matrix $A$ as encoding **inner products** between some list of vectors $v_1, \dots, v_n$ in Euclidean space. Concretely, there exist vectors (not unique) so that

$$a_{ij} = \langle v_i, v_j \rangle$$

where $\langle \cdot, \cdot \rangle$ is the usual dot product. We call $A$ a *Gram matrix* of these vectors.

Cholesky factorization ($A = LL^T$) can be seen as producing a new list of vectors $u_1, u_2, \dots, u_n$ (the columns of $L$) that are **lower-triangular coordinates** relative to some orthonormal basis built step-by-step.

Geometrically each step does:

**1.** Start with the original vector $v_1$. Its length squared is $a_{11} = |v_1|^2$. Set $u_1$ to be the vector along the first axis with length $\sqrt{a_{11}}$. (So $u_1$ encodes the norm of $v_1$.)

ASCII sketch (1D along first axis):

```
v1  --->  length sqrt(a11)
u1  --->  same length placed on axis 1
```

**2.** Now take $v_2$. Decompose $v_2$ into a part parallel to $u_1$ and a part orthogonal to $u_1$:

$$v_2 = (\text{projection onto } u_1) + (\text{remainder orthogonal to } u_1)$$

The projection length onto $u_1$ is encoded by the off-diagonal entry $a_{21}$ relative to $\ell_{11}$; the orthogonal remainder has length squared equal to $a_{22} - (\text{proj length})^2$. That remainder's length is $\ell_{22}$. In coordinates: the column 2 of $L$ contains the projection coefficients onto previous axes and the new diagonal entry is the norm of the perpendicular remainder.

ASCII sketch (2D):

```
axis1 --->  u1
axis2

   |
   |    remainder (perpendicular part)
   |   /
   |  /  v2 (original)
   | /
   |/ projection on u1
```

**3.** Continue: for $v_3$, remove components along both $u_1$ and $u_2$; the leftover perpendicular component's length is $\ell_{33}$. The entries $\ell_{31}, \ell_{32}$ store the projection coefficients of $v_3$ onto $u_1$ and $u_2$.

So each diagonal $\ell_{kk}$ is the length (norm) of the component of $v_k$ orthogonal to the span of the previous $u_1, \dots, u_{k-1}$. Each subdiagonal $\ell_{ik}$ (for $i > k$) is the coordinate (projection coefficient) of $v_i$ onto the newly created axis $u_k$.

> That's exactly the Gram–Schmidt viewpoint: Cholesky is Gram–Schmidt applied to the (hypothetical) vectors whose Gram matrix is $A$, but keeping coordinates in a lower-triangular form.

**Key geometric takeaways:**

- Cholesky = build orthogonal axes step-by-step; diagonal entries are norms of successive orthogonal remainders.
- The formula
  $$\ell_{kk} = \sqrt{a_{kk} - \sum_{j<k} \ell_{kj}^2}$$
  says: *"take the squared length of $v_k$, subtract squared lengths of its projections onto previously built axes — what's left is squared length of the orthogonal remainder."*
- Positive-definiteness ensures at each step the remaining length is strictly positive (so square root is real and nonzero).

---

## Proof — Part 1: overview + base case + idea for induction

**Goal.** Show that for any real symmetric positive-definite $A$ there exists a unique lower-triangular $L$ with strictly positive diagonal entries such that

$$A = LL^T.$$

I'll prove this in two logical parts (uniqueness and existence). For now I'll do:

- a short *intuition* for uniqueness,
- the *constructive existence* approach, and
- the detailed **base case** of the construction.

(We'll do the full induction step and the rigorous uniqueness finish next.)

### Uniqueness — intuitive remark (preview)

If two lower-triangular matrices with positive diagonals produced the same $A$, their ratio would be a lower-triangular orthogonal matrix. A lower-triangular orthogonal matrix with positive diagonal must be the identity, so the two factors are equal. (I'll give the explicit algebraic short argument in the next chunk.)

### Existence — constructive plan (Gram–Schmidt picture)

We will construct $L$ column by column. Denote $L = (\ell_{ij})$, with $\ell_{ij} = 0$ for $j > i$. For each $k$ from 1 to $n$ we will set:

1. **For diagonal:**
   $$\ell_{kk} = \sqrt{a_{kk} - \sum_{j=1}^{k-1} \ell_{kj}^2}$$
   (this is the length of the orthogonal remainder after removing projections onto columns $1..k-1$.)
2. **For rows below diagonal** ($i > k$):
   $$\ell_{ik} = \frac{a_{ik} - \sum_{j=1}^{k-1} \ell_{ij}\, \ell_{kj}}{\ell_{kk}}$$
   (these are projection coefficients of row $i$ onto the new axis $k$).

Two things must be shown for this plan to succeed:

- **(A)** the quantity inside each square root is positive, so $\ell_{kk}$ is real and nonzero;
- **(B)** after computing column $k$ the top-left $k \times k$ block of $LL^T$ matches that of $A$.

### Base case (k = 1) — fully explicit

- Because $A$ is positive-definite, for the first standard basis vector $e_1$ we have
  $$e_1^T A e_1 = a_{11} > 0.$$
- Set
  $$\ell_{11} = \sqrt{a_{11}} \quad \text{(positive)}$$
- For $i = 2..n$ set
  $$\ell_{i1} = a_{i1} / \ell_{11}.$$
- Now compute the first column of $LL^T$:
  - Entry $(1,1)$: $\ell_{11}^2 = a_{11}$.
  - Entry $(i,1)$: $\sum_{j=1}^{1} \ell_{ij}\ell_{1j} = \ell_{i1}\ell_{11} = (a_{i1}/\ell_{11}) \cdot \ell_{11} = a_{i1}$.
- So after this step the first row and column of $LL^T$ match those of $A$.

This completes the base case. Everything is explicit and correct; note the diagonal entry is positive because $A$ is positive-definite.

← [[Cholesky factorization - introduction]]

## Topics

[[Dot product]] · [[LU and Cholesky decomposition]] · [[Orthogonality]] · [[QR and Gram–Schmidt]]
