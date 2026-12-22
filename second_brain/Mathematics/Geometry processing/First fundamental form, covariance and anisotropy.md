---
type: concept
level: 3-advanced
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_area_of_surface.py
part_of: "[[Area of a parametric surface]]"
tags: [math/geometry-processing, level/3-advanced]
---
# First fundamental form, covariance and anisotropy

Part 2 of [[Area of a parametric surface]] · Map: [[Geometry processing (map)]]

> [!abstract] Overview *(added)*
> The [[First fundamental form]] $I = \begin{bmatrix} E & F \\ F & G \end{bmatrix}$ is a symmetric positive definite matrix, just like a covariance matrix, and can be read the same way: its eigenvectors give the directions in which the parameterization stretches most and least, and its eigenvalues give how much. Equal eigenvalues mean the map stretches all directions equally (isotropic, i.e. conformal); unequal ones mean anisotropy. Prerequisites: [[Covariance and covariance matrices]], [[Eigenvalues and the spectral theorem]].

## 1. First fundamental form

For a surface parametrization $x(u,v)$, the tangent vectors are $x_u$ and $x_v$. The first fundamental form is

$$I = \begin{bmatrix} E & F \\ F & G \end{bmatrix}$$

where

$$E = x_u\cdot x_u, \qquad F = x_u\cdot x_v, \qquad G = x_v\cdot x_v.$$

For a parameter-space displacement $d = [du, dv]^T$, the squared surface length is

$$ds^2 = d^T I\,d.$$

So $I$ tells us how the surface converts parameter-space movements into actual distances on the surface.

## 2. Similarity to a covariance matrix

A covariance matrix has the form

$$C = \begin{bmatrix} \sigma_x^2 & \sigma_{xy} \\ \sigma_{xy} & \sigma_y^2 \end{bmatrix}.$$

For a direction $d$, $d^T C\,d$ gives the variance in that direction. Similarly, $d^T I\,d$ gives the squared surface length produced by that direction. Therefore, they have a very similar mathematical role:

| | Covariance matrix | First fundamental form |
|---|---|---|
| Describes | data spread | surface stretching |
| Eigenvectors | principal spread directions | principal stretching directions |
| Eigenvalues | variances in those directions | squared stretching factors |

## 3. Eigenvectors of I

Suppose $I e_i = \lambda_i e_i$. Then $e_i$ is a direction in parameter space. It is a principal direction of surface stretching. If we move in direction $e_i$, the surface does not mix this direction with another principal direction.

For a unit eigenvector,

$$ds^2 = e_i^T I\,e_i = \lambda_i.$$

Therefore, $ds = \sqrt{\lambda_i}$. So $\sqrt{\lambda_i}$ is the actual stretching factor.

## 4. Eigenvalues of I

The eigenvalue $\lambda_i$ represents the squared stretching in its eigenvector direction. For example, $\lambda_1 = 9$, $\lambda_2 = 1$. Then $\sqrt{\lambda_1} = 3$, $\sqrt{\lambda_2} = 1$. Therefore:

- direction $e_1$ is stretched by factor 3.
- direction $e_2$ is stretched by factor 1.

## 5. Geometric picture

Imagine a small circle in parameter space. The surface mapping transforms this tiny circle approximately into an ellipse. The ellipse's principal directions are the eigenvectors of $I$. Its axis lengths are proportional to $\sqrt{\lambda_1}$ and $\sqrt{\lambda_2}$.

Thus: circle → ellipse. The more different the two eigenvalues are, the more elongated the ellipse becomes.

## 6. Isotropy

A metric is **isotropic** when stretching is the same in every direction. This means $\lambda_1 = \lambda_2$. Equivalently,

$$I = \lambda I_2.$$

A small circle remains a circle, up to uniform scaling. No direction is preferred.

## 7. Anisotropy

A metric is **anisotropic** when stretching depends on direction. This means $\lambda_1 \ne \lambda_2$. A small circle becomes an ellipse. Different directions are stretched by different amounts.

For example, $\lambda_1 = 100$, $\lambda_2 = 1$. The corresponding stretching factors are 10 and 1. So one direction is stretched ten times more than the other.

## 8. Measuring anisotropy

A simple anisotropy ratio is

$$\lambda_{\max} / \lambda_{\min}.$$

- If $\lambda_{\max}/\lambda_{\min} = 1$, the metric is isotropic.
- If it is greater than 1, the metric is anisotropic.

The larger the ratio, the stronger the directional difference.

## Main idea

The covariance matrix describes directional variation in data. The first fundamental form describes directional stretching of a surface. In both cases:

- eigenvectors → important/principal directions
- eigenvalues → amount of variation or stretching in those directions

For $I$ specifically:

| | |
|---|---|
| eigenvalue $\lambda$ | squared stretching |
| $\sqrt\lambda$ | stretching |
| unequal eigenvalues | anisotropy |
| equal eigenvalues | isotropy |

← [[Surface area from a parameterization]] · [[Area element from the first fundamental form]] →

## Topics

[[Covariance]] · [[Eigenvalues and eigenvectors]] · [[Fundamental forms]] · [[Parametric curves and surfaces]] · [[Variance and standard deviation (topic)]]

## See also (other sources)

- [[PCA = eigen-decomposition of the covariance]]
- [[PCA (principal component analysis)]]
