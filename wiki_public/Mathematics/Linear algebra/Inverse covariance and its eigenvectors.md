---
type: concept
level: 3-advanced
subject: Linear algebra
source: mathematical_concepts/linalg_stochastic_mahalanobis_dist.py
part_of: "[[Mahalanobis distance]]"
tags: [math/linear-algebra, level/3-advanced]
---
# Inverse covariance and its eigenvectors

Part 6 of [[Mahalanobis distance]] · Map: [[Linear algebra (map)]]


$\Sigma^{-1}$ is directly related to the eigenvalues and eigenvectors of $\Sigma$, and this connection is very important to understand how Mahalanobis distance measures distance in multivariate space. Let me break it down step by step in a simple, intuitive way.

## 1) Eigen-decomposition of $\Sigma$

Any symmetric positive definite covariance matrix $\Sigma$ can be decomposed as:

$$\Sigma = Q \Lambda Q^T$$

where:

- $Q$ is an orthogonal matrix whose columns are the eigenvectors of $\Sigma$
- $\Lambda = \operatorname{diag}(\lambda_1, \lambda_2, \dots, \lambda_n)$ is a diagonal matrix of eigenvalues ($\lambda_i > 0$)
- Geometrically: eigenvectors show the principal directions of variance, eigenvalues show the amount of variance along each direction

## 2) Expressing $\Sigma^{-1}$ using eigenvectors and eigenvalues

Since $\Sigma$ is SPD, its inverse can be written as:

$$\Sigma^{-1} = Q \Lambda^{-1} Q^T$$

where $\Lambda^{-1} = \operatorname{diag}(1/\lambda_1, 1/\lambda_2, \dots, 1/\lambda_n)$.

**Implications:**

- The eigenvectors of $\Sigma^{-1}$ are the same as $\Sigma$
- The eigenvalues of $\Sigma^{-1}$ are the reciprocals of the eigenvalues of $\Sigma$

## 3) Why this matters for Mahalanobis distance

Mahalanobis distance:

$$d^2 = (x - \mu)^T \Sigma^{-1} (x - \mu)$$

Using eigen-decomposition:

1. Let $\delta = x - \mu$
2. Transform into eigenvector coordinates: $y = Q^T \delta$
3. Then
   $$d^2 = \delta^T Q \Lambda^{-1} Q^T \delta = y^T \Lambda^{-1} y = \sum_{i=1}^n \frac{y_i^2}{\lambda_i}$$

**Interpretation:**

- Project $\delta$ along principal axes (eigenvectors)
- Scale by $1/\lambda_i$ (inverse variance along that axis)
- Directions with high variance (large $\lambda_i$) → contribute less
- Directions with low variance (small $\lambda_i$) → contribute more

This is exactly why Mahalanobis distance is scale- and correlation-aware.

## 4) Geometric intuition

1. $\Sigma$ defines a multivariate ellipse (or ellipsoid in higher dimensions) of constant density around $\mu$
2. Eigenvectors: directions of the ellipsoid's axes
3. Eigenvalues: lengths of the axes ($\sqrt{\lambda_i}$)
4. $\Sigma^{-1}$ "inverts" the ellipse: long axes contribute less, short axes contribute more
5. Mahalanobis distance measures distance in this transformed space, effectively "whitening" the data

## 5) Quick numeric example

Let $\Sigma = \begin{bmatrix} 4 & 0 \\ 0 & 1 \end{bmatrix}$

- Eigenvectors: standard axes
- Eigenvalues: $\lambda_1=4$, $\lambda_2=1$
- $\Sigma^{-1} = \begin{bmatrix} 1/4 & 0 \\ 0 & 1/1 \end{bmatrix} = \begin{bmatrix} 0.25 & 0 \\ 0 & 1 \end{bmatrix}$

Point $\delta = [2,1]$:

$$d^2 = \delta^T \Sigma^{-1} \delta = 2^2 \cdot 0.25 + 1^2 \cdot 1 = 1 + 1 = 2$$

- Along axis 1 (variance=4), deviation 2 contributes only 1 (downweighted)
- Along axis 2 (variance=1), deviation 1 contributes 1 (full)

## Summary

1. $\Sigma^{-1}$ shares eigenvectors with $\Sigma$; eigenvalues are reciprocals
2. Mahalanobis distance projects $\delta$ along principal axes and scales by 1/variance along each axis
3. This is why the distance accounts for variance and correlation naturally
4. Intuitively: $\Sigma^{-1}$ "reshapes" space so that Euclidean distance in whitened coordinates = Mahalanobis distance

← [[What eigen-decomposition means]] · [[Mahalanobis distance in 2D with correlation]] →

## Topics

[[Covariance]] · [[Eigenvalues and eigenvectors]] · [[Mahalanobis distance (topic)]] · [[Variance and standard deviation (topic)]]

## See also (other sources)

- [[PCA = eigen-decomposition of the covariance]]
- [[PCA (principal component analysis)]]
