---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/7_statistical_classification.md
part_of: "[[Theory 07 - Statistical classification]]"
tags: [stork-project/theory, level/2-core]
---
# PCA (principal component analysis)

From [[Theory 07 - Statistical classification]] (section: 6. PCA (principal component analysis))

Standardise features (mean 0, sd 1), form the covariance (= correlation)
matrix $C = \frac{1}{N-1}Z^\top Z$, and solve
$$
C\,\mathbf v_j = \lambda_{\text{eig},j} \mathbf v_j
$$
The eigenvectors $\mathbf v_j$ are the principal directions (**loadings**); the
eigenvalues $\lambda_{\text{eig},j}$ are the variance along them; explained variance
$= \lambda_{\text{eig},j} / \sum_l \lambda_{\text{eig},l}$.
Here: PC1 (70.6 %) loads on all of log step, log window step and straightness
= **overall movement intensity**; PC2 (24.5 %) is mostly straightness =
**straight vs tortuous** at a given intensity. Why standardise: otherwise the
feature with the largest units dominates.

## Topics

[[Behaviour classification]] · [[Covariance]] · [[Eigenvalues and eigenvectors]] · [[Principal component analysis]] · [[Variance and standard deviation (topic)]]

## See also (other sources)

- [[Principal component analysis (PCA)]]
- [[Covariance - definition and matrices]]
- [[Determinant - geometric interpretation]]
