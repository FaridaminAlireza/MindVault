---
type: concept
subject: Geometry processing
---
# Area of a parametric surface

Index: [[Applied mathematics/Geometry processing/index|Geometry processing]]

![[surface_patch_area.png|660]]
*Figure: Area of a parametric surface: a small rectangle du × dv in the parameter domain maps to a nearly flat patch spanned by xᵤ du and xᵥ dv, whose area is the cross-product length |xᵤ × xᵥ| du dv = √(EG − F²) du dv, with E, F, G from the first fundamental form.*

## Key idea

### Surface area from a parameterization

Suppose a surface is parameterized by $x = x(u,v)$. The two tangent vectors are

$$x_u = \frac{\partial x}{\partial u}, \qquad x_v = \frac{\partial x}{\partial v}$$

#### 1. The first fundamental form

The fundamental form is

$$I = \begin{bmatrix} E & F \\ F & G \end{bmatrix}$$

where $E = x_u\cdot x_u$, $F = x_u\cdot x_v$, $G = x_v\cdot x_v$. So $I$ contains the lengths and angle information of the two tangent directions.

#### 2. Area of a small surface patch

A small parameter-space rectangle has area $du\,dv$. On the surface, it becomes approximately a parallelogram spanned by $x_u\,du$ and $x_v\,dv$. Its area is therefore

$$dA = \|x_u \times x_v\|\,du\,dv$$

#### 3. Calculate the cross-product magnitude

Use

$$\|a \times b\|^2 = \|a\|^2\|b\|^2 - (a\cdot b)^2$$

Therefore,

$$\|x_u \times x_v\|^2 = \|x_u\|^2\|x_v\|^2 - (x_u\cdot x_v)^2$$

Using $E$, $F$, $G$:

$$\|x_u \times x_v\|^2 = EG - F^2$$

Therefore, $\|x_u \times x_v\| = \sqrt{EG - F^2}$ and

$$dA = \sqrt{EG - F^2}\,du\,dv$$

#### 4. Why does det(I) appear?

The determinant of the fundamental form is

$$\det(I) = \begin{vmatrix} E & F \\ F & G \end{vmatrix} = EG - F^2$$

Therefore,

$$dA = \sqrt{\det(I)}\,du\,dv$$

So the total surface area is

$$A = \iint \sqrt{\det(I)}\,du\,dv$$

which is the same as

$$A = \iint \sqrt{EG - F^2}\,du\,dv$$

#### 5. Main idea

The parameter-space area is $du\,dv$. The factor $\sqrt{\det(I)}$ converts this parameter-space area into actual surface area. So:

```
parameter area
      ↓
    du dv
      ↓
multiply by sqrt(det(I))
      ↓
surface area dA
```

> **In short:** $\sqrt{\det(I)}$ is the local area-scaling factor of the parameterization.

---

#### More details

A surface is parameterized by $x(u,v)$. Consider a very small rectangle in parameter space with side lengths $du$ and $dv$, so its area is $du\,dv$.

- If we move a tiny amount $du$ in the u-direction while keeping $v$ fixed, the surface point changes approximately by $x_u\,du$, where $x_u = \partial x/\partial u$.
- Similarly, moving a tiny amount $dv$ in the v-direction changes the surface point approximately by $x_v\,dv$, where $x_v = \partial x/\partial v$.

Therefore, the small parameter-space rectangle is mapped onto a tiny surface patch that is approximately a parallelogram spanned by the vectors $x_u\,du$ and $x_v\,dv$.

The area of a parallelogram spanned by two vectors $a$ and $b$ is $\|a \times b\|$, because $\|a \times b\| = \|a\|\,\|b\|\sin\theta$, which equals base × height. Applying this to the surface patch gives

$$dA = \|(x_u\,du) \times (x_v\,dv)\|.$$

Using the property $(ca) \times (db) = cd(a \times b)$ where $c$ and $d$ are constants, we obtain

$$dA = \|x_u \times x_v\|\,du\,dv.$$

Thus, $\|x_u \times x_v\|$ measures how much the parameter-space area is stretched when mapped onto the surface, and is called the **area scaling factor** (or Jacobian factor) of the parameterization. Therefore, the area element of the surface is $dA = \|x_u \times x_v\|\,du\,dv$.

---

#### Parameters vs coordinates

A surface parameterization is a mapping $x(u,v)$ from a 2D parameter domain to a surface in 3D space. The parameters of the surface are exactly $u$ and $v$; there is no separate set of "actual surface parameters." The role of $u$ and $v$ is to identify points on the surface, while $x(u,v)$ gives the corresponding position in 3D space.

- **For example**, $x(u,v) = (u, v, u^2 + v^2)$ maps each parameter pair $(u,v)$ to a point with Cartesian coordinates $(x,y,z) = (u, v, u^2 + v^2)$, producing a paraboloid surface.
- **Similarly**, a sphere can be parameterized by $x(u,v) = (r\sin u\cos v,\ r\sin u\sin v,\ r\cos u)$, where $u$ and $v$ are the surface parameters and the resulting point has Cartesian coordinates $(x,y,z)$.

Thus, $(u,v)$ are coordinates in the parameter domain, while $(x,y,z)$ are coordinates in 3D space. The surface itself is the collection of all points $x(u,v)$ as $u$ and $v$ vary over the domain.

> **In short:** $u$ and $v$ tell us which point on the surface we are referring to, and $x(u,v)$ tells us where that point is located in 3D space.

### First fundamental form, covariance and anisotropy

#### 1. First fundamental form

For a surface parametrization $x(u,v)$, the tangent vectors are $x_u$ and $x_v$. The first fundamental form is

$$I = \begin{bmatrix} E & F \\ F & G \end{bmatrix}$$

where

$$E = x_u\cdot x_u, \qquad F = x_u\cdot x_v, \qquad G = x_v\cdot x_v.$$

For a parameter-space displacement $d = [du, dv]^T$, the squared surface length is

$$ds^2 = d^T I\,d.$$

So $I$ tells us how the surface converts parameter-space movements into actual distances on the surface.

#### 2. Similarity to a covariance matrix

A covariance matrix has the form

$$C = \begin{bmatrix} \sigma_x^2 & \sigma_{xy} \\ \sigma_{xy} & \sigma_y^2 \end{bmatrix}.$$

For a direction $d$, $d^T C\,d$ gives the variance in that direction. Similarly, $d^T I\,d$ gives the squared surface length produced by that direction. Therefore, they have a very similar mathematical role:

| | Covariance matrix | First fundamental form |
|---|---|---|
| Describes | data spread | surface stretching |
| Eigenvectors | principal spread directions | principal stretching directions |
| Eigenvalues | variances in those directions | squared stretching factors |

#### 3. Eigenvectors of I

Suppose $I e_i = \lambda_i e_i$. Then $e_i$ is a direction in parameter space. It is a principal direction of surface stretching. If we move in direction $e_i$, the surface does not mix this direction with another principal direction.

For a unit eigenvector,

$$ds^2 = e_i^T I\,e_i = \lambda_i.$$

Therefore, $ds = \sqrt{\lambda_i}$. So $\sqrt{\lambda_i}$ is the actual stretching factor.

#### 4. Eigenvalues of I

The eigenvalue $\lambda_i$ represents the squared stretching in its eigenvector direction. For example, $\lambda_1 = 9$, $\lambda_2 = 1$. Then $\sqrt{\lambda_1} = 3$, $\sqrt{\lambda_2} = 1$. Therefore:

- direction $e_1$ is stretched by factor 3.
- direction $e_2$ is stretched by factor 1.

#### 5. Geometric picture

Imagine a small circle in parameter space. The surface mapping transforms this tiny circle approximately into an ellipse. The ellipse's principal directions are the eigenvectors of $I$. Its axis lengths are proportional to $\sqrt{\lambda_1}$ and $\sqrt{\lambda_2}$.

Thus: circle → ellipse. The more different the two eigenvalues are, the more elongated the ellipse becomes.

#### 6. Isotropy

A metric is **isotropic** when stretching is the same in every direction. This means $\lambda_1 = \lambda_2$. Equivalently,

$$I = \lambda I_2.$$

A small circle remains a circle, up to uniform scaling. No direction is preferred.

#### 7. Anisotropy

A metric is **anisotropic** when stretching depends on direction. This means $\lambda_1 \ne \lambda_2$. A small circle becomes an ellipse. Different directions are stretched by different amounts.

For example, $\lambda_1 = 100$, $\lambda_2 = 1$. The corresponding stretching factors are 10 and 1. So one direction is stretched ten times more than the other.

#### 8. Measuring anisotropy

A simple anisotropy ratio is

$$\lambda_{\max} / \lambda_{\min}.$$

- If $\lambda_{\max}/\lambda_{\min} = 1$, the metric is isotropic.
- If it is greater than 1, the metric is anisotropic.

The larger the ratio, the stronger the directional difference.

#### Main idea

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

### Area element from the first fundamental form

We start with the first fundamental form:

$$I = \begin{bmatrix} E & F \\ F & G \end{bmatrix}$$

We want to find its eigenvalues $\sigma_1$ and $\sigma_2$.

#### 1. Start from the eigenvalue equation

$$Iv = \sigma v$$

Move everything to one side: $(I - \sigma I_2)v = 0$. For a nonzero eigenvector $v$ to exist,

$$\det(I - \sigma I_2) = 0.$$

Here $I_2$ is the 2×2 identity matrix. Therefore,

$$\det\begin{bmatrix} E-\sigma & F \\ F & G-\sigma \end{bmatrix} = 0$$

#### 2. Calculate the determinant

$$(E-\sigma)(G-\sigma) - F^2 = 0$$

Expand the product:

$$EG - E\sigma - G\sigma + \sigma^2 - F^2 = 0$$

Rearrange:

$$\sigma^2 - (E+G)\sigma + EG - F^2 = 0$$

So we have a quadratic equation in $\sigma$:

$$\sigma^2 - (E+G)\sigma + (EG-F^2) = 0$$

#### 3. Apply the quadratic formula

For $a\sigma^2 + b\sigma + c = 0$, the solutions are

$$\sigma = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}.$$

Here, $a = 1$, $b = -(E+G)$, $c = EG-F^2$. Therefore,

$$\sigma = \frac{(E+G) \pm \sqrt{(E+G)^2 - 4(EG-F^2)}}{2}$$

#### 4. Simplify the expression inside the square root

Expand: $(E+G)^2 = E^2 + 2EG + G^2$. Therefore,

$$(E+G)^2 - 4(EG-F^2) = E^2 + 2EG + G^2 - 4EG + 4F^2 = E^2 - 2EG + G^2 + 4F^2$$

Notice that $E^2 - 2EG + G^2 = (E-G)^2$. Therefore,

$$(E+G)^2 - 4(EG-F^2) = (E-G)^2 + 4F^2.$$

#### 5. Substitute this back

We obtain

$$\sigma = \frac{(E+G) \pm \sqrt{(E-G)^2 + 4F^2}}{2}.$$

Separate the two solutions:

$$\sigma_1 = \tfrac12(E+G) + \tfrac12\sqrt{(E-G)^2 + 4F^2}$$

$$\sigma_2 = \tfrac12(E+G) - \tfrac12\sqrt{(E-G)^2 + 4F^2}$$

Equivalently,

$$\sigma_1 = \frac{E+G}{2} + \frac{\sqrt{(E-G)^2 + 4F^2}}{2}, \qquad \sigma_2 = \frac{E+G}{2} - \frac{\sqrt{(E-G)^2 + 4F^2}}{2}$$

These are the two eigenvalues of the first fundamental form $I$.

> **Important:** the square root applies to the entire expression $(E-G)^2 + 4F^2$. Also, these $\sigma_1$ and $\sigma_2$ are the eigenvalues of $I$, so the corresponding principal stretching factors are $\sqrt{\sigma_1}$ and $\sqrt{\sigma_2}$.

> [!abstract] ⁂
> The [[First fundamental form]] $I = \begin{bmatrix} E & F \\ F & G \end{bmatrix}$ is a symmetric positive definite matrix, just like a covariance matrix, and can be read the same way: its eigenvectors give the directions in which the parameterization stretches most and least, and its eigenvalues give how much. Equal eigenvalues mean the map stretches all directions equally (isotropic, i.e. conformal); unequal ones mean anisotropy. Prerequisites: [[Covariance and covariance matrices]], [[Eigenvalues and the spectral theorem]].

## Related

- [[Theory 07a - Proofs for note 7#10. PCA = eigen-decomposition of the covariance|PCA = eigen-decomposition of the covariance]]
- [[Theory 07 - Statistical classification#6. PCA (principal component analysis)|PCA (principal component analysis)]]
