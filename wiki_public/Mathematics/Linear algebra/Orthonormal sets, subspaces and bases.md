---
type: concept
level: 2-core
subject: Linear algebra
source: mathematical_concepts/linalg_span_and_rank.py
part_of: "[[Span and rank]]"
tags: [math/linear-algebra, level/2-core]
---
# Orthonormal sets, subspaces and bases

Part 2 of [[Span and rank]] · Map: [[Linear algebra (map)]]


*Orthonormal sets, subspaces, and basis*

## Subspaces

A **subspace** is a subset of a vector space that is also a vector space by itself.

To be a subspace, a set of vectors must satisfy three conditions:

1. It contains the zero vector.
2. It is closed under vector addition ($u + v$ is in the set).
3. It is closed under scalar multiplication ($c \cdot u$ is in the set).

**Examples:**

- In $\mathbb{R}^3$, the set of all vectors lying on a plane through the origin is a subspace.
- The set of all scalar multiples of $(1, 2, 3)$ forms a line through the origin → a 1D subspace.
- The span of any set of vectors is always a subspace.

> **Intuitively:** A subspace represents a "flat" region (line, plane, or higher-dimensional analog) that passes through the origin.

---

## Basis

A **basis** of a vector space (or subspace) is a set of vectors that:

1. Are linearly independent, and
2. Span the space.

The number of vectors in the basis is called the **dimension** of the space.

**Formally:** Let $V$ be a vector space. A set of vectors $\{v_1, v_2, \dots, v_k\}$ is a BASIS of $V$ if:

- $\operatorname{Span}\{v_1, v_2, \dots, v_k\} = V$
- The vectors are linearly independent.

**Examples:**

- **Example 1:** The standard basis for $\mathbb{R}^2$ is $e_1 = (1, 0)$, $e_2 = (0, 1)$ → These are independent and span $\mathbb{R}^2$ → Basis = $\{e_1, e_2\}$, Dimension = 2
- **Example 2:** In $\mathbb{R}^3$, the standard basis is $e_1 = (1, 0, 0)$, $e_2 = (0, 1, 0)$, $e_3 = (0, 0, 1)$ → Basis = $\{e_1, e_2, e_3\}$, Dimension = 3
- **Example 3:** Let $v_1 = (1, 2, 3)$, $v_2 = (2, 4, 6)$ → $v_2 = 2 v_1$ → dependent → cannot be a basis → The span is just a line (dimension = 1) → Basis could be just $\{v_1\}$.

---

## Orthonormal sets

A set of vectors is **orthonormal** if:

1. Each pair of different vectors is orthogonal (their dot product is 0).
2. Each vector has unit length (its magnitude is 1).

**Mathematically:** For vectors $u_i$ and $u_j$ in the set:

$$u_i \cdot u_j = 0 \text{ if } i \ne j, \qquad u_i \cdot u_i = 1$$

**Examples:**

- **Example 1:** In $\mathbb{R}^2$: $u_1 = (1, 0)$, $u_2 = (0, 1)$ → $u_1 \cdot u_2 = 0$ and both have length 1 → orthonormal set
- **Example 2:** In $\mathbb{R}^3$: $u_1 = (1, 0, 0)$, $u_2 = (0, 1, 0)$, $u_3 = (0, 0, 1)$ → Orthonormal set (standard basis of $\mathbb{R}^3$)
- **Example 3:** $u_1 = (1/\sqrt{2}, 1/\sqrt{2})$, $u_2 = (-1/\sqrt{2}, 1/\sqrt{2})$ → Also orthonormal, rotated 45° from the standard basis.

---

## Relationships between orthonormal sets, subspaces, and basis

- The span of a set of vectors forms a subspace.
- A basis is a minimal set of independent vectors that span a subspace.
- If the basis vectors are orthonormal, then they form an **orthonormal basis**.

An orthonormal basis has nice properties:

- Coordinates of any vector can be found easily using dot products.
- Transformations and projections are simpler.
- The Gram-Schmidt process can convert any independent set into an orthonormal one.

**Example:** Let's say we have $u_1 = (1/\sqrt{2}, 1/\sqrt{2})$, $u_2 = (-1/\sqrt{2}, 1/\sqrt{2})$. They are orthonormal. So, any vector $v = (x, y)$ can be written as:

$$v = (v \cdot u_1)\,u_1 + (v \cdot u_2)\,u_2$$

The coefficients $(v \cdot u_1)$ and $(v \cdot u_2)$ are the vector's coordinates in this orthonormal basis.

> **In summary:**
> - Subspace = region (like line/plane) that's closed under linear operations.
> - Basis = smallest independent set that defines that subspace.
> - Orthonormal set = "nice" basis with perpendicular unit-length vectors.

← [[Span, rank and linear independence]] · [[The zero vector]] →

## Topics

[[Dot product]] · [[Orthogonality]] · [[Span and rank (topic)]]

## See also (other sources)

- [[Bearing (initial compass direction)]]
