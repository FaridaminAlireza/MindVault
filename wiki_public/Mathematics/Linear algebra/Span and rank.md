---
type: concept
subject: Linear algebra
---
# Span and rank

Index: [[Mathematics/Linear algebra/index|Linear algebra]]

![[span_plane.png|460]]
*Figure: Span and rank: v₁ and v₂ are independent and span a plane in ℝ³; v₃ = v₁ + v₂ lies in that plane, so the three vectors are dependent and the matrix [v₁ v₂ v₃] has rank 2.*

## Key idea

### Span, rank and linear independence

*Span, rank, and linear independence*

#### Linear independence

Vectors are said to be **LINEARLY INDEPENDENT** if none of them can be written as a linear combination of the others.

Formally, a set of vectors $\{v_1, v_2, \dots, v_k\}$ is linearly independent if the only solution to:

$$c_1 v_1 + c_2 v_2 + \dots + c_k v_k = 0$$

is $c_1 = c_2 = \dots = c_k = 0$.

If there exists a non-zero combination (some $c_i \ne 0$) that makes the sum zero, then the vectors are **LINEARLY DEPENDENT**.

**Example:**

- $v_1 = (1, 0)$, $v_2 = (0, 1)$: These are independent because no scalar multiple of $v_1$ can produce $v_2$.
- $v_1 = (1, 2)$, $v_2 = (2, 4)$: These are dependent because $v_2 = 2 v_1$.

Linear independence is important because it tells us whether vectors add "new directions" to the space.

---

#### Span

The **SPAN** of a set of vectors is the set of all possible linear combinations of those vectors.

**Mathematically:**

$$\operatorname{Span}\{v_1, v_2, \dots, v_k\} = \{\, c_1 v_1 + c_2 v_2 + \dots + c_k v_k \mid c_1, c_2, \dots, c_k \in \mathbb{R} \,\}$$

**Geometric meaning:**

- In $\mathbb{R}^2$: the span of one nonzero vector is a line through the origin.
- In $\mathbb{R}^2$: the span of two independent vectors is the whole plane.
- In $\mathbb{R}^3$: the span of three independent vectors is the whole 3D space.

**Examples:**

- **Example 1:** $v_1 = (1, 0)$, $v_2 = (0, 1)$ → $\operatorname{Span}\{v_1, v_2\}$ = all of $\mathbb{R}^2$ (the entire 2D plane)
- **Example 2:** $v_1 = (1, 2)$ → $\operatorname{Span}\{v_1\}$ = all multiples of $(1, 2)$, i.e., a line through the origin.
- **Example 3:** $v_1 = (1, 2)$, $v_2 = (2, 4)$. Since $v_2 = 2 v_1$, they are dependent → $\operatorname{Span}\{v_1, v_2\} = \operatorname{Span}\{v_1\}$ = a line.

---

#### Rank

The **RANK** of a matrix is the number of linearly independent rows or columns. It tells you the dimension of the space spanned by the rows (row rank) or columns (column rank).

$$\text{Row rank} = \text{Column rank} = \operatorname{Rank}(A)$$

So:

$$\operatorname{Rank}(A) = \text{dimension of Span(columns of } A) = \text{number of independent columns.}$$

**How to find rank:**

- **Method 1: Gaussian Elimination** — Reduce the matrix to row echelon form. Count the number of non-zero rows. That count = rank.
- **Method 2:** Check independence manually for small matrices.

**Examples:**

**Example 1:** $A = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$

Row2 = 2 · Row1 → dependent ⇒ Only one independent row ⇒ $\operatorname{Rank}(A) = 1$ ⇒ Column span is a line in $\mathbb{R}^2$

**Example 2:** $B = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$

No row or column is a multiple of another ⇒ Both are independent ⇒ $\operatorname{Rank}(B) = 2$ ⇒ Column span = $\mathbb{R}^2$ (the whole 2D plane)

**Example 3:** $C = \begin{bmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \\ 1 & 1 & 1 \end{bmatrix}$

Perform row operations:

- $R_2 = R_2 - 2R_1$ → $[0, 0, 0]$
- $R_3 = R_3 - R_1$ → $[0, -1, -2]$

Now we have two non-zero rows → rank = 2. So, $\operatorname{Rank}(C) = 2$, meaning the columns (or rows) span a 2D subspace of $\mathbb{R}^3$.

---

#### Relation between span, independence, and rank

- The **span** of a set of vectors tells you the "space covered".
- The **rank** tells you the DIMENSION of that span (how many independent directions it has).
- **Linear independence** determines whether adding a vector increases the span.

If you keep adding vectors:

- Each new independent vector increases the dimension of the span by 1.
- Once a vector is dependent, the span does NOT grow anymore.

**Example:** $v_1 = (1, 0)$, $v_2 = (0, 1)$, $v_3 = (1, 1)$

$\operatorname{Span}\{v_1, v_2\} = \mathbb{R}^2$. Adding $v_3$ does NOT expand it because $v_3 = v_1 + v_2$ → dependent. So Rank = 2 (two independent vectors).

### Orthonormal sets, subspaces and bases

*Orthonormal sets, subspaces, and basis*

#### Subspaces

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

#### Basis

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

#### Orthonormal sets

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

#### Relationships between orthonormal sets, subspaces, and basis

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

### The zero vector

#### Zero vector

A **zero vector** is the vector whose all components are zero.

- In $\mathbb{R}^2$ → $(0, 0)$
- In $\mathbb{R}^3$ → $(0, 0, 0)$
- In general, in $\mathbb{R}^n$ → $(0, 0, 0, \dots, 0)$

It is usually denoted as $\mathbf{0}$ or $\vec{0}$.

**Mathematically:** If $v = (v_1, v_2, \dots, v_n)$, then

$$v = 0 \iff v_1 = v_2 = \dots = v_n = 0$$

#### Properties

1. **Additive Identity:** For any vector $v$, $\ v + 0 = v$. The zero vector acts like "0" does for real numbers.
2. **Scalar Multiplication:** For any scalar $c$, $\ c \cdot 0 = 0$.
3. **Zero Magnitude:** The zero vector has length (or magnitude) 0: $\ \|0\| = 0$.
4. **Not Directional:** Unlike other vectors, the zero vector has no direction, only a magnitude of zero.
5. **Belongs to Every Subspace:** The zero vector is always part of every subspace, because it satisfies closure under addition and scalar multiplication.

#### Examples

- In 2D: $(0, 0)$
- In 3D: $(0, 0, 0)$
- In 4D: $(0, 0, 0, 0)$

In each case, it's the "neutral" element for vector addition.

#### Geometric Meaning

It's the point at the origin of the coordinate system — where all components are zero.

In diagrams, it's represented by a dot at the origin (not an arrow), since it has no direction and zero length.

> **Summary:** The zero vector is the additive identity in vector spaces, has zero magnitude, and is contained in every subspace.

> [!abstract] ⁂
> The **zero vector** $\mathbf{0}$ has every component equal to 0. It is the identity for vector addition ($\mathbf{v} + \mathbf{0} = \mathbf{v}$), it belongs to every subspace, and it has no direction. Because of that, any set of vectors that contains $\mathbf{0}$ is linearly dependent (see [[Span and rank#Span, rank and linear independence|Span, rank and linear independence]]).

## Related

- [[Theory 01a - Proofs for note 1#2. Bearing (initial compass direction)|Bearing (initial compass direction)]]
