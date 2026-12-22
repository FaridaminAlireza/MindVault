---
type: concept
level: 2-core
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_area_of_surface.py
part_of: "[[Area of a parametric surface]]"
tags: [math/geometry-processing, level/2-core]
---
# Area element from the first fundamental form

Part 3 of [[Area of a parametric surface]] · Map: [[Geometry processing (map)]]


We start with the first fundamental form:

$$I = \begin{bmatrix} E & F \\ F & G \end{bmatrix}$$

We want to find its eigenvalues $\sigma_1$ and $\sigma_2$.

## 1. Start from the eigenvalue equation

$$Iv = \sigma v$$

Move everything to one side: $(I - \sigma I_2)v = 0$. For a nonzero eigenvector $v$ to exist,

$$\det(I - \sigma I_2) = 0.$$

Here $I_2$ is the 2×2 identity matrix. Therefore,

$$\det\begin{bmatrix} E-\sigma & F \\ F & G-\sigma \end{bmatrix} = 0$$

## 2. Calculate the determinant

$$(E-\sigma)(G-\sigma) - F^2 = 0$$

Expand the product:

$$EG - E\sigma - G\sigma + \sigma^2 - F^2 = 0$$

Rearrange:

$$\sigma^2 - (E+G)\sigma + EG - F^2 = 0$$

So we have a quadratic equation in $\sigma$:

$$\sigma^2 - (E+G)\sigma + (EG-F^2) = 0$$

## 3. Apply the quadratic formula

For $a\sigma^2 + b\sigma + c = 0$, the solutions are

$$\sigma = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}.$$

Here, $a = 1$, $b = -(E+G)$, $c = EG-F^2$. Therefore,

$$\sigma = \frac{(E+G) \pm \sqrt{(E+G)^2 - 4(EG-F^2)}}{2}$$

## 4. Simplify the expression inside the square root

Expand: $(E+G)^2 = E^2 + 2EG + G^2$. Therefore,

$$(E+G)^2 - 4(EG-F^2) = E^2 + 2EG + G^2 - 4EG + 4F^2 = E^2 - 2EG + G^2 + 4F^2$$

Notice that $E^2 - 2EG + G^2 = (E-G)^2$. Therefore,

$$(E+G)^2 - 4(EG-F^2) = (E-G)^2 + 4F^2.$$

## 5. Substitute this back

We obtain

$$\sigma = \frac{(E+G) \pm \sqrt{(E-G)^2 + 4F^2}}{2}.$$

Separate the two solutions:

$$\sigma_1 = \tfrac12(E+G) + \tfrac12\sqrt{(E-G)^2 + 4F^2}$$

$$\sigma_2 = \tfrac12(E+G) - \tfrac12\sqrt{(E-G)^2 + 4F^2}$$

Equivalently,

$$\sigma_1 = \frac{E+G}{2} + \frac{\sqrt{(E-G)^2 + 4F^2}}{2}, \qquad \sigma_2 = \frac{E+G}{2} - \frac{\sqrt{(E-G)^2 + 4F^2}}{2}$$

These are the two eigenvalues of the first fundamental form $I$.

> **Important:** the square root applies to the entire expression $(E-G)^2 + 4F^2$. Also, these $\sigma_1$ and $\sigma_2$ are the eigenvalues of $I$, so the corresponding principal stretching factors are $\sqrt{\sigma_1}$ and $\sqrt{\sigma_2}$.

← [[First fundamental form, covariance and anisotropy]]

## Topics

[[Eigenvalues and eigenvectors]] · [[Fundamental forms]] · [[Parametric curves and surfaces]]
