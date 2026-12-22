---
type: concept
subject: Linear algebra
---
# QR decomposition

Index: [[Mathematics/Linear algebra/index|Linear algebra index]]

## Key idea

### QR factorization

> [!warning] ⁂ !
> Cost of Householder QR for a dense $m \times n$ matrix: about $2mn^2 - \tfrac{2}{3}n^3$ flops, not $\tfrac{2}{3}mn^2$.

*QR factorization (orthogonalization)*

#### Prerequisites

1. **Basic linear algebra:** Vectors, inner product, norm, linear independence, span, subspaces, orthonormal bases.
2. **Matrix algebra:** Matrix multiplication, transpose, invertibility, rank.
3. **Concepts:**
   - Orthogonal (or unitary) matrices $Q$ where $Q^TQ = I$.
   - Triangular matrices.
   - Projection onto subspaces.
4. **Optional but useful:** Numerical conditioning, rounding errors, and algorithmic stability.

---

#### What is QR factorization

QR (or orthogonal) factorization expresses a matrix $A$ ($m \times n$, with $m \ge n$) as:

$$A = QR$$

where:

- $Q$ is an $m \times n$ matrix with orthonormal columns ($Q^TQ = I$),
- $R$ is an $n \times n$ upper triangular matrix.

Intuitively, QR expresses the columns of $A$ as linear combinations of an orthonormal basis (the columns of $Q$).

---

#### Methods for QR factorization

| Method | Notes |
|---|---|
| 1. Classical Gram–Schmidt (CGS) | Sequential orthonormalization of columns. Simple but numerically unstable. |
| 2. Modified Gram–Schmidt (MGS) | Reordered form of CGS. More numerically stable. |
| 3. Householder Reflections | Uses orthogonal reflectors to zero subdiagonal entries. Numerically stable and efficient for dense matrices. |
| 4. Givens Rotations | Uses plane rotations to zero specific elements. Useful for sparse matrices or incremental updates. |
| 5. Pivoted QR | Adds column swaps to improve stability and reveal rank. |

---

#### Gram–Schmidt construction

Let $A = [a_1\ a_2\ \dots\ a_n]$ have linearly independent columns. We construct orthonormal vectors $q_1, \dots, q_n$ and $R$ (upper triangular).

```
Input: A (m x n) with columns a1,...,an
Output: Q (m x n) with orthonormal columns, R (n x n) upper triangular

for j = 1 to n:
    v = a_j                      # copy of j-th column
    for i = 1 to j-1:
        r[i,j] = q_i^T * a_j     # projection coefficient
        v = v - r[i,j] * q_i
    end
    r[j,j] = norm(v)             # positive scalar (assume v != 0)
    q_j = v / r[j,j]
end

Return Q = [q_1 ... q_n], R = [r[i,j]]
```

Then:

$$A = QR$$

where $Q = [q_1\ \dots\ q_n]$ and $R$ contains the $r_{i,j}$. Since $q_i$ are orthonormal, $Q^TQ = I$ and $R$ is upper triangular.

> **Uniqueness:** If $R$ has positive diagonal entries, the factorization is unique.

---

#### Householder approach (alternative proof)

Each step constructs a Householder matrix

$$H_k = I - 2\frac{vv^T}{v^Tv}$$

to zero all entries below the diagonal in column $k$. After $p$ steps:

$$H_p \cdots H_1 A = R$$

Let $Q = H_1 \cdots H_p$ (orthogonal product). Then:

$$A = QR$$

#### Key properties

1. $Q$ is orthogonal ⇒ $Q^TQ = I$.
2. $R$ is upper triangular.
3. Columns of $A$ are linear combinations of orthonormal columns of $Q$.
4. Orthogonal transformations preserve norms: $\|Qx\| = \|x\|$ for all $x$.

---

#### Least squares application

**Problem:** minimize $\|Ax - b\|_2$

If $A = QR$ (thin form):

$$\|Ax - b\| = \|QRx - b\| = \|Rx - Q^Tb\|.$$

**Solution:** Solve $Rx = Q^Tb$ ($R$ is upper triangular).

This avoids forming $A^TA$ (which is numerically unstable).

---

#### Numerical stability

- **CGS:** Unstable for nearly dependent columns.
- **MGS:** Better stability.
- **Householder:** Most stable (preferred in practice).
- QR avoids squaring the condition number (unlike $A^TA$).

---

#### Worked example (3×2 matrix)

Let:

$$A = \begin{bmatrix} 1 & 1 \\ 1 & 0 \\ 0 & 1 \end{bmatrix}$$

Columns: $a_1 = [1,1,0]^T$, $a_2 = [1,0,1]^T$

**Step 1:**

- $v_1 = a_1$
- $r_{11} = \|v_1\| = \sqrt{2}$
- $q_1 = [1/\sqrt{2},\ 1/\sqrt{2},\ 0]^T$

**Step 2:**

- $r_{12} = q_1^T a_2 = 1/\sqrt{2}$
- $v_2 = a_2 - r_{12} q_1 = [1,0,1] - (1/\sqrt{2})[1/\sqrt{2}, 1/\sqrt{2}, 0] = [0.5, -0.5, 1]$
- $r_{22} = \|v_2\| = \sqrt{3/2}$
- $q_2 = v_2 / r_{22} \approx [0.408, -0.408, 0.816]$

**Final:**

$$Q \approx \begin{bmatrix} 0.707 & 0.408 \\ 0.707 & -0.408 \\ 0 & 0.816 \end{bmatrix}, \qquad R \approx \begin{bmatrix} 1.414 & 0.707 \\ 0 & 1.225 \end{bmatrix}$$

**Check:** $QR \approx A$

---

#### Householder method (outline)

Each Householder reflection $H = I - 2vv^T / (v^Tv)$ zeroes entries below diagonal. Repeat for each column → $A$ transformed to $R$. Product of all $H$ gives orthogonal $Q$ such that $A = QR$.

---

#### Applications of QR factorization

1. **Linear least squares problems** — Stable solution using $Rx = Q^Tb$.
2. **Solving linear systems (square A)** — Use $Rx = Q^Tb$ instead of LU when orthogonality matters.
3. **Eigenvalue computations** — QR algorithm for eigenvalues uses repeated QR factorizations.
4. **Basis construction** — Build orthonormal bases for subspaces (e.g., Krylov, Arnoldi).
5. **Rank detection** — QR with column pivoting reveals numerical rank.
6. **PCA and data analysis** — Used to orthogonalize data before SVD or for low-rank approximations.
7. **Control and signal processing** — Recursive least squares, adaptive filtering.
8. **Computer graphics and robotics** — Re-orthogonalization of coordinate frames.

---

#### Numerical complexity

For dense $m \times n$ ($m \ge n$): $\sim \frac{2}{3} m n^2$ operations. Economy form (thin $Q$, $n \times n$ $R$) saves time and memory.

---

#### Practical notes

- Use Householder QR for general dense problems.
- Use Givens for sparse or incremental systems.
- For rank-deficient matrices, use QR with column pivoting.
- In code: most libraries (NumPy, LAPACK, MATLAB) implement optimized QR routines.

---

#### Intuitive insight

> QR is the process of transforming your coordinate system into an orthonormal one.
>
> - **Gram–Schmidt:** subtract off projections to make each vector orthogonal to the previous ones.
> - **Householder:** reflect the space to eliminate unwanted components in one shot.
>
> QR is fundamental in numerical linear algebra because orthogonal transformations preserve length and are numerically stable.

### Gram–Schmidt process as orthogonalization

The Gram–Schmidt process is fundamentally a method to produce an orthonormal basis of the column space of a matrix.

#### 1. Orthonormal basis → $Q$

Each column of $Q$ is a unit vector $q_j$ that is orthogonal to all the previous $q_i$ ($i<j$). So $Q$ stores the orthonormal basis of the column space of $A$.

#### 2. Projections → $R$

Each entry $r_{ij} = q_i^T a_j$ is essentially the projection of $a_j$ onto the already computed orthonormal vectors. So $R$ stores the "recipe" for reconstructing the original columns from the orthonormal basis.

It is upper-triangular because when computing $q_j$, we only need projections onto $q_1 \dots q_j$.

#### 3. Geometric intuition

- Step by step, you take a vector $a_j$, remove all components along the previously built orthonormal vectors (those subtractions are encoded in $R$), and normalize the residual to get the new orthonormal vector $q_j$.
- Hence, $Q$ contains the basis, $R$ contains the coordinates of the original vectors in that basis.

**So in short:**

- $Q$ = orthonormal basis
- $R$ = projections / coefficients that reconstruct the original matrix: $A = Q R$.

#### QR decomposition

- In QR decomposition, we treat each **column of A** as a vector.
- Gram–Schmidt (or any QR method) constructs an orthonormal basis of the **column space** of $A$.
- $Q$ contains columns that are orthonormal vectors, and $R$ stores coefficients (projections) needed to reconstruct the original columns.
- Geometrically, we are projecting **columns** onto orthonormal directions.

#### LU decomposition

- LU decomposition is conceptually **row-oriented**.
- It uses Gaussian elimination to transform $A$ into an upper-triangular matrix $U$.
- Each **row of A** is expressed in terms of previous rows using multipliers stored in $L$.
- Geometrically, we are eliminating entries **row by row**.

> **Intuition:**
> - QR → "orthonormalize the columns" → think column vectors
> - LU → "eliminate entries row by row" → think row operations

## Related

- [[Theory 06a - Proofs for note 6#0. Prerequisites (review)|Prerequisites for proofs 6a]]
