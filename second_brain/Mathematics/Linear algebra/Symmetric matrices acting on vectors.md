---
type: concept
level: 3-advanced
subject: Linear algebra
source: mathematical_concepts/linalg_stochastic_mahalanobis_dist.py
part_of: "[[Mahalanobis distance]]"
tags: [math/linear-algebra, level/3-advanced]
---
# Symmetric matrices acting on vectors

Part 4 of [[Mahalanobis distance]] · Map: [[Linear algebra (map)]]


*What happens when a symmetric matrix $\Sigma$ acts on a general vector $v$ by decomposing $v$ into eigenvector components, scaling each component, and recombining.*

## Chosen matrices and vector

$$\Sigma = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}, \qquad v = \begin{bmatrix} 3 \\ 1 \end{bmatrix}$$

$\Sigma$ is symmetric. We will:

1. find eigenvectors and eigenvalues of $\Sigma$
2. express $v$ in the eigenvector basis (find coefficients)
3. scale each coefficient by its eigenvalue
4. recombine to get $\Sigma v$
5. verify by direct multiplication

## 1. Eigen-decomposition (analytical)

Solve $\det(\Sigma - \lambda I) = 0$:

$$\begin{vmatrix} 2-\lambda & 1 \\ 1 & 2-\lambda \end{vmatrix} = (2-\lambda)^2 - 1 = \lambda^2 - 4\lambda + 3 = 0$$

Roots: $\lambda = 3, 1$

- Eigenvalue $\lambda_1 = 3$ → eigenvector $e_1$ proportional to $[1, 1]$
- Eigenvalue $\lambda_2 = 1$ → eigenvector $e_2$ proportional to $[1, -1]$

Normalize to unit length:

$$e_1 = \tfrac{1}{\sqrt{2}} [1, 1]^T, \qquad e_2 = \tfrac{1}{\sqrt{2}} [1, -1]^T$$

So $Q = [\, e_1 \mid e_2 \,] = \frac{1}{\sqrt{2}} \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$, $\ \Lambda = \operatorname{diag}(3, 1)$

## 2. Project $v$ onto eigenvectors (compute coefficients)

$$c = Q^T v \quad \text{(coordinates of } v \text{ in eigenbasis)}$$

- Compute $c_1 = e_1^T v = \frac{1}{\sqrt{2}} (3 + 1) = 4 / \sqrt{2} = 2\sqrt{2}$
- Compute $c_2 = e_2^T v = \frac{1}{\sqrt{2}} (3 - 1) = 2 / \sqrt{2} = \sqrt{2}$

So

$$v = c_1 e_1 + c_2 e_2 = (2\sqrt{2})\, e_1 + (\sqrt{2})\, e_2$$

(You can verify by recombining: $(2\sqrt{2})\cdot\frac{1}{\sqrt{2}}[1,1] + (\sqrt{2})\cdot\frac{1}{\sqrt{2}}[1,-1] = 2[1,1] + 1[1,-1] = [3,1] = v$.)

## 3. Apply $\Sigma$ to $v$ via eigencomponents (scale each component)

$$\Sigma v = c_1 \lambda_1 e_1 + c_2 \lambda_2 e_2$$

Compute scalar multiples:

- $c_1 \lambda_1 = (2\sqrt{2}) \cdot 3 = 6\sqrt{2}$
- $c_2 \lambda_2 = (\sqrt{2}) \cdot 1 = \sqrt{2}$

Now multiply by $e_1, e_2$:

- $c_1\lambda_1 e_1 = 6\sqrt{2} \cdot \frac{1}{\sqrt{2}} [1, 1] = 6 [1, 1]$
- $c_2\lambda_2 e_2 = \sqrt{2} \cdot \frac{1}{\sqrt{2}} [1, -1] = 1 [1, -1]$

Sum:

$$\Sigma v = [6, 6] + [1, -1] = [7, 5]$$

## 4. Direct matrix multiplication (verification)

$$\Sigma v = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix} \begin{bmatrix} 3 \\ 1 \end{bmatrix} = \begin{bmatrix} 2\cdot3 + 1\cdot1 \\ 1\cdot3 + 2\cdot1 \end{bmatrix} = \begin{bmatrix} 7 \\ 5 \end{bmatrix}$$

Matches the result from eigen-decomposition: $[7, 5]$.

## 5. Interpretation / takeaways

- **Decomposition view:** $\Sigma$ acts by (i) projecting $v$ onto principal directions (eigenvectors), (ii) scaling each projection by the corresponding eigenvalue (amount of stretch), (iii) recombining.
- **Numerically:** $v$ had large component along $e_1$ ($c_1 = 2\sqrt{2}$) and smaller along $e_2$ ($c_2 = \sqrt{2}$). Since $\lambda_1 = 3$ (larger), the $e_1$-component got amplified more ($6\sqrt{2}$ before re-normalizing), producing the final $\Sigma v = [7,5]$.
- **Geometric intuition:** $\Sigma$ stretches the space most along $e_1$ (direction $[1,1]$), so a vector with large projection on $[1,1]$ gets stretched a lot in that direction.
- This example shows explicitly "what happens when $\Sigma$ acts on a general vector": it doesn't simply scale the vector uniformly — it scales different directional components differently.

← [[SPD matrices and vectors]] · [[What eigen-decomposition means]] →

## Topics

[[Eigenvalues and eigenvectors]] · [[Mahalanobis distance (topic)]]
