---
type: concept
level: 2-core
subject: Linear algebra
source: mathematical_concepts/linalg_stochastic_mahalanobis_dist.py
part_of: "[[Mahalanobis distance]]"
tags: [math/linear-algebra, level/2-core]
---
# What eigen-decomposition means

Part 5 of [[Mahalanobis distance]] · Map: [[Linear algebra (map)]]

> [!abstract] Overview *(added)*
> For a symmetric matrix such as a covariance matrix, $\Sigma = Q\Lambda Q^\top$: the columns of $Q$ are orthogonal directions (eigenvectors) and $\Lambda$ holds how much $\Sigma$ stretches along each (eigenvalues). This note reads that formula geometrically — what $\Sigma$ does to a unit vector, to a general vector, and to a whole cloud of data — which is the basis of [[Principal component analysis (PCA)]] and the [[Mahalanobis distance]].

## 1. What eigen-decomposition *means*

For a symmetric matrix like a covariance matrix $\Sigma$, eigen-decomposition says:

$$\Sigma = Q \Lambda Q^T$$

Where:

- $Q$ = matrix whose columns are eigenvectors
- $\Lambda$ = diagonal matrix of eigenvalues
- $Q^T$ = inverse of $Q$ (because $Q$ is orthogonal)

This decomposition says:

> The matrix $\Sigma$ acts on space by stretching along special directions (eigenvectors), with stretch amounts (eigenvalues).

---

## 2. What happens when $\Sigma$ acts on a *unit vector*?

Take a unit vector $u$. Applying $\Sigma$ gives: $\Sigma u$

If $u$ happens to be an eigenvector, then:

$$\Sigma u = \lambda u$$

Meaning:

- $\Sigma$ does not rotate $u$
- It only stretches it by $\lambda$
- That direction is special because it remains on the same line

That's what eigenvectors *are*:

> Directions that $\Sigma$ scales but does not rotate.

---

## 3. What happens when $\Sigma$ acts on a *general vector*?

A general vector $v$ is *not* an eigenvector. But $v$ can be expressed as a combination of eigenvectors:

$$v = c_1 e_1 + c_2 e_2 + \dots + c_n e_n$$

Then:

$$\Sigma v = c_1 \lambda_1 e_1 + c_2 \lambda_2 e_2 + \dots$$

Meaning:

- $\Sigma$ decomposes $v$ into its eigenvector components
- Then scales each component separately
- And adds them back

So $\Sigma$ acting on a vector = stretch along eigen-directions + recombination.

---

## 4. What does eigen-decomposition mean when applied to a *matrix*?

When we say: $\Sigma = Q \Lambda Q^T$, we are saying:

> $\Sigma$ can be viewed as:
> 1. Rotate space so axes line up with eigenvectors (apply $Q^T$)
> 2. Scale each axis independently (apply diagonal $\Lambda$)
> 3. Rotate back to original coordinate system (apply $Q$)

This is the geometric meaning when applied to the whole matrix.

**In steps:**

1. $Q^T$ rotates your coordinate system to eigenvector coordinates
2. $\Lambda$ stretches space along each axis by $\lambda_1, \lambda_2, \dots$
3. $Q$ rotates back to original space

So $\Sigma$ is a combination of **rotation → scaling → rotation back**.

---

## 5. Why this matters (especially for Mahalanobis distance)

Mahalanobis distance uses $\Sigma^{-1}$:

$$\Sigma^{-1} = Q \Lambda^{-1} Q^T$$

This means:

1. Rotate $\delta$ $(x-\mu)$ into eigenvector space
2. Scale each component by 1 / eigenvalue (inverse variance)
3. Rotate back
4. Compute Euclidean length

So eigen-decomposition explains:

- Why Mahalanobis distance weights directions differently
- Why correlated directions contribute less
- Why low-variance directions contribute more

Because it's computing distance after whitening the space.

---

## 6. Shorter intuition

- **Eigenvectors** ≈ directions where $\Sigma$ acts "cleanly" (just scaling, no rotation)
- **Eigenvalues** ≈ amount of stretching
- **Eigen-decomposition** of $\Sigma$ = a recipe for understanding its entire geometric effect

The decomposition isn't only about unit vectors — it describes how $\Sigma$ transforms all vectors by breaking the transformation into simpler parts.

← [[Symmetric matrices acting on vectors]] · [[Inverse covariance and its eigenvectors]] →

## Topics

[[Covariance]] · [[Eigenvalues and eigenvectors]] · [[Mahalanobis distance (topic)]] · [[Rotation]] · [[Variance and standard deviation (topic)]]

## See also (other sources)

- [[PCA = eigen-decomposition of the covariance]]
- [[PCA (principal component analysis)]]
