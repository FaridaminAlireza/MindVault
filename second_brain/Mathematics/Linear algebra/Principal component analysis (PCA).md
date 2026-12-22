---
type: concept
level: 3-advanced
subject: Linear algebra
source: mathematical_concepts/linalg_PCA.py
tags: [math/linear-algebra, level/3-advanced]
---
# Principal component analysis (PCA)

Map: [[Linear algebra (map)]] · Source: `mathematical_concepts/linalg_PCA.py`

![[pca.png|560]]
*Figure: PCA on a correlated 2D cloud: the principal components are the eigenvectors of the covariance matrix (arrows of length 2√λ); PC1 points along the largest spread and the two new axes are uncorrelated.*


> It chooses them because eigenvectors are the directions where the covariance matrix acts as a pure scaling, and the extreme values of the variance occur exactly in those directions.

## Introduction

The goal of PCA (Principal Component Analysis), also called the Hotelling Transform in many image processing books, is to find a new coordinate system that describes the variation in data more naturally.

The key idea is:

- Original variables may be correlated.
- PCA finds new axes where the variables become uncorrelated.
- The first new axis captures the largest variation.
- The second new axis captures the next largest variation.
- And so on.

Geometrically, PCA rotates the coordinate system so that it aligns with the natural shape of the data cloud.

---

## 1. Data as observations and variables

Suppose we have 6 observations of 3 variables:

```
Observation 1: (x1, x2, x3)
Observation 2: (x1, x2, x3)
...
Observation 6: (x1, x2, x3)
```

Think of each observation as a point in 3D space. If we plot all observations, they form a cloud of points.

PCA tries to answer: *"What directions best describe the spread of this cloud?"*

### Center the data

First compute the mean: $m_x$ = average of all observations. Then subtract the mean from every observation:

$$x_{\text{centered}} = (x - m_x)$$

This moves the cloud so that its center is located at the origin.

**Without centering:**

- The covariance matrix contains information about location and spread.
- PCA can become influenced by where the cloud sits relative to the origin.

**With centering:**

- The covariance matrix only measures variation around the center.
- PCA focuses on the shape of the cloud.

> **A useful interpretation:** Centering moves the coordinate system so that the origin sits at the center of mass of the data.

---

## 2. Building the covariance matrix

Covariance matrix:

$$C_x = E[(x - m_x)(x - m_x)^T]$$

For 3 variables:

$$C_x = \begin{bmatrix}
\operatorname{var}(x_1) & \operatorname{cov}(x_1,x_2) & \operatorname{cov}(x_1,x_3) \\
\operatorname{cov}(x_2,x_1) & \operatorname{var}(x_2) & \operatorname{cov}(x_2,x_3) \\
\operatorname{cov}(x_3,x_1) & \operatorname{cov}(x_3,x_2) & \operatorname{var}(x_3)
\end{bmatrix}$$

**Interpretation:**

- **Diagonal entries** $\operatorname{var}(x_1), \operatorname{var}(x_2), \operatorname{var}(x_3)$: these measure how much each variable varies.
- **Off-diagonal entries** $\operatorname{cov}(x_1,x_2), \operatorname{cov}(x_1,x_3), \operatorname{cov}(x_2,x_3)$: these measure how two variables vary together.

For example, to get $\operatorname{cov}(x_1,x_2)$, look at the six pairs:

```
(x1 observation 1, x2 observation 1)
(x1 observation 2, x2 observation 2)
...
(x1 observation 6, x2 observation 6)
```

So the six observations provide the data used to calculate the covariance.

**Dimensions after the matrix multiplication:**

| | |
|---|---|
| $X_c$ | $6 \times 3$ |
| $X_c^T$ | $3 \times 6$ |
| $X_c^T X_c$ | $(3 \times 6)(6 \times 3)$ |
| $C_x = \frac{1}{N} X_c^T X_c$ | $3 \times 3$ |

### Why covariance looks like dot products

The covariance matrix is built from $(x - m_x)(x - m_x)^T$. It can be viewed as a type of averaged dot-product relationship between variables.

---

## 3. Eigenvectors and eigenvalues

Next solve:

$$C_x e_i = \lambda_i e_i$$

where $e_i$ = eigenvector, $\lambda_i$ = eigenvalue.

**Interpretation:**

- An eigenvector is a direction.
- An eigenvalue tells how much variance exists along that direction.

For an eigenvector, the covariance matrix does not change its direction. It only scales it:

$$e_i \longrightarrow \lambda_i e_i$$

### Why eigenvectors are orthogonal

The covariance matrix is symmetric: $C_x = C_x^T$

A fundamental theorem says: A real symmetric matrix has:

- Real eigenvalues
- Orthogonal eigenvectors

Therefore: $e_i^T e_j = 0$ when $i \ne j$, and $e_i^T e_i = 1$ after normalization.

So PCA axes are perpendicular to one another.

---

## 4. Building the matrix E

Place eigenvectors as columns:

$$E = [e_1\ e_2\ e_3]$$

ordered from largest eigenvalue to smallest: $\lambda_1 \ge \lambda_2 \ge \lambda_3$

The first column corresponds to the direction with the largest variance.

---

## 5. Building the Hotelling transform

The book defines $A = E^T$, which means the eigenvectors are placed as rows:

$$A = \begin{bmatrix} e_1^T \\ e_2^T \\ e_3^T \end{bmatrix}$$

The PCA transformation is:

$$y = A(x - m_x) \qquad \text{or} \qquad y = E^T(x - m_x)$$

### What does y represent?

The transformed vector:

$$y = \begin{bmatrix} y_1 \\ y_2 \\ y_3 \end{bmatrix}$$

Each component is:

$$y_1 = e_1^T(x - m_x), \quad y_2 = e_2^T(x - m_x), \quad y_3 = e_3^T(x - m_x)$$

**Interpretation:** Each y-value is a projection onto an eigenvector direction. Geometrically:

- $y_1$ = distance from the mean along principal axis 1
- $y_2$ = distance from the mean along principal axis 2
- $y_3$ = distance from the mean along principal axis 3

### Geometric interpretation

**Before PCA:**

- The cloud may be tilted.
- The coordinate axes do not match the cloud.

**After PCA:**

- The coordinate system rotates.
- The new axes align with the cloud.

> The cloud itself does not move. Only the coordinate system changes.

- PC1 points along the direction of largest spread.
- PC2 points along the second-largest spread.
- PC3 points along the third-largest spread.

---

## 6. Covariance of the transformed data

The covariance of $y$ is:

$$C_y = E[(y - m_y)(y - m_y)^T]$$

Since $y$ is centered: $m_y = 0$. Therefore:

$$C_y = E[yy^T]$$

Substituting $y = A(x - m_x)$ gives:

$$C_y = A C_x A^T$$

This is the general covariance transformation formula.

---

## 7. The key PCA derivation

### Why matrix multiplication acts on each column

Suppose $E = [e_1\ e_2\ e_3]$. Then $C_x E$ means:

$$C_x E = [C_x e_1\ \ C_x e_2\ \ C_x e_3]$$

This follows directly from the definition of matrix multiplication. The matrix acts separately on each column.

### Putting it together

Because each column is an eigenvector:

$$C_x e_1 = \lambda_1 e_1, \quad C_x e_2 = \lambda_2 e_2, \quad C_x e_3 = \lambda_3 e_3$$

Therefore:

$$C_x E = E\Lambda, \qquad \Lambda = \begin{bmatrix} \lambda_1 & 0 & 0 \\ 0 & \lambda_2 & 0 \\ 0 & 0 & \lambda_3 \end{bmatrix}$$

Now $C_y = E^T C_x E$. Substitute $C_x E = E\Lambda$, giving:

$$C_y = E^T E \Lambda$$

Since eigenvectors are orthonormal: $E^T E = I$. Therefore:

$$C_y = \Lambda$$

> This is the central result of PCA.

### Why the off-diagonals become zero

After PCA:

$$C_y = \begin{bmatrix} \lambda_1 & 0 & 0 \\ 0 & \lambda_2 & 0 \\ 0 & 0 & \lambda_3 \end{bmatrix}$$

The off-diagonal entries are covariances. Therefore:

$$\operatorname{cov}(y_1,y_2) = 0, \quad \operatorname{cov}(y_1,y_3) = 0, \quad \operatorname{cov}(y_2,y_3) = 0$$

The transformed variables are uncorrelated.

> This does NOT happen merely because the axes are orthogonal. It happens because:
> 1. The axes are eigenvectors of the covariance matrix.
> 2. The eigenvectors are orthogonal.
>
> Both facts are required.

---

## 8. What the eigenvalues mean in PCA

After transformation:

$$\operatorname{var}(y_1) = \lambda_1, \quad \operatorname{var}(y_2) = \lambda_2, \quad \operatorname{var}(y_3) = \lambda_3$$

sweet :-) →

> **Thus:** Each eigenvalue equals the variance along its corresponding principal axis.

This is one of the most important interpretations in PCA.

---

## 9. Dimensionality reduction

Suppose: $\lambda_1 = 100$, $\lambda_2 = 20$, $\lambda_3 = 1$

Almost all variation exists in the first two directions. The third direction contributes very little.

We may keep $y_1$, $y_2$ and discard $y_3$. This reduces dimensionality while preserving most information.

---

## 10. Reconstruction

The forward transform is:

$$y = E^T(x - m_x)$$

The inverse transform is:

$$x = m_x + Ey$$

If only the first $k$ components are kept:

$$x_{\text{approx}} = m_x + \sum_{i=1}^{k} y_i e_i$$

Thus the original data can be approximated using only the most important principal directions.

---

## 11. PCA for images

Suppose we have 6 registered images. For each pixel location:

$$x = \begin{bmatrix} I_1(r,c) \\ I_2(r,c) \\ \vdots \\ I_6(r,c) \end{bmatrix}$$

Apply PCA, $y = A(x - m_x)$, which gives $[y_1, y_2, \dots, y_6]^T$ for that pixel. Now repeat for every pixel location.

### Principal component images

The first component image is formed by collecting all $y_1$ values. For every pixel: store $y_1(r,c)$ and reshape into image form.

Similarly:

- Component Image 2 uses all $y_2$ values.
- Component Image 3 uses all $y_3$ values.
- etc.

Thus: 6 original images become 6 principal component images.

Typically:

- Component 1 contains most information.
- Later components contain progressively less variance.
- The last components often contain mostly noise.

---

## 12. The most important point

> PCA finds a new orthogonal coordinate system, centered at the data mean, in which:
>
> - The covariance matrix becomes diagonal.
> - The transformed variables become uncorrelated.
> - Each eigenvalue equals the variance along its eigenvector.
> - The first few principal directions contain most of the information in the data.

## Topics

[[Covariance]] · [[Eigenvalues and eigenvectors]] · [[Orthogonality]] · [[Principal component analysis]] · [[Variance and standard deviation (topic)]]

## See also (other sources)

- [[PCA = eigen-decomposition of the covariance]]
- [[PCA (principal component analysis)]]
