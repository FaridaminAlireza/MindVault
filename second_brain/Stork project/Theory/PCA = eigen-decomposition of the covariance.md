---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/7a_proofs_statistics.md
part_of: "[[Theory 07a - Proofs for note 7]]"
tags: [stork-project/theory, level/2-core]
---
# PCA = eigen-decomposition of the covariance

From [[Theory 07a - Proofs for note 7]] (section: 10. PCA = eigen-decomposition of the covariance)

**Set-up.** $Z$ = data matrix ($n$ rows, standardised features as columns, each
column mean 0). Covariance $C = \frac{1}{n-1}Z^\top Z$ (symmetric).
**Step 1: variance along a direction.** Projecting each row onto a unit vector
$\mathbf w$ gives scores $Z\mathbf w$ (mean 0). Their variance:
$\operatorname{Var}(Z\mathbf w) = \frac{1}{n-1}(Z\mathbf w)^\top(Z\mathbf w) = \mathbf w^\top\Big(\frac{1}{n-1}Z^\top Z\Big)\mathbf w = \mathbf w^\top C\mathbf w$.
**Step 2: maximise it subject to $\mathbf w^\top\mathbf w = 1$.** Gradients: $\nabla(\mathbf w^\top C\mathbf w) = 2C\mathbf w$
(because $C$ is symmetric), $\nabla(\mathbf w^\top\mathbf w) = 2\mathbf w$. Lagrange: $2C\mathbf w = \lambda_{\text{eig}}\cdot2\mathbf w$, so
$$C\mathbf w = \lambda_{\text{eig}}\mathbf w:$$
$\mathbf w$ must be an eigenvector of $C$.
**Step 3: which one.** For such a $\mathbf w$, $\mathbf w^\top C\mathbf w = \mathbf w^\top(\lambda_{\text{eig}}\mathbf w) = \lambda_{\text{eig}}\mathbf w^\top\mathbf w = \lambda_{\text{eig}}$: the
variance equals the eigenvalue. So the best direction (PC1) is the
eigenvector with the **largest** eigenvalue. PC2 maximises the same subject to
also being perpendicular to PC1 → the next eigenvector, and so on. ∎

**Explained variance.** The eigenvalues sum to the trace of $C$ (sum of its
diagonal). Standardised features have variance 1, so the diagonal is all 1s
and $\operatorname{trace}(C)$ = number of features = 3 here. PC1's share is $\lambda_{\text{eig},1}/3$:
70.6 % + 24.5 % + 4.9 % = 100 %.
**Check:** two standardised features with correlation 0.8, $C = \begin{pmatrix}1&0.8\\0.8&1\end{pmatrix}$:
eigenvalues 1.8 and 0.2 (sum 2 = trace), eigenvectors $\frac{1}{\sqrt2}(1, 1)$ and $\frac{1}{\sqrt2}(-1, 1)$;
PC1 explains $1.8/2 = 90$ %.

## Topics

[[Covariance]] · [[Eigenvalues and eigenvectors]] · [[Principal component analysis]] · [[Variance and standard deviation (topic)]]

## See also (other sources)

- [[Principal component analysis (PCA)]]
- [[Covariance - definition and matrices]]
- [[Determinant - geometric interpretation]]
