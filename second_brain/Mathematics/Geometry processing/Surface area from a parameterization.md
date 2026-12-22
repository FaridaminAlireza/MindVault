---
type: concept
level: 2-core
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_area_of_surface.py
part_of: "[[Area of a parametric surface]]"
tags: [math/geometry-processing, level/2-core]
---
# Surface area from a parameterization

Part 1 of [[Area of a parametric surface]] · Map: [[Geometry processing (map)]]


Suppose a surface is parameterized by $x = x(u,v)$. The two tangent vectors are

$$x_u = \frac{\partial x}{\partial u}, \qquad x_v = \frac{\partial x}{\partial v}$$

## 1. The first fundamental form

The fundamental form is

$$I = \begin{bmatrix} E & F \\ F & G \end{bmatrix}$$

where $E = x_u\cdot x_u$, $F = x_u\cdot x_v$, $G = x_v\cdot x_v$. So $I$ contains the lengths and angle information of the two tangent directions.

## 2. Area of a small surface patch

A small parameter-space rectangle has area $du\,dv$. On the surface, it becomes approximately a parallelogram spanned by $x_u\,du$ and $x_v\,dv$. Its area is therefore

$$dA = \|x_u \times x_v\|\,du\,dv$$

## 3. Calculate the cross-product magnitude

Use

$$\|a \times b\|^2 = \|a\|^2\|b\|^2 - (a\cdot b)^2$$

Therefore,

$$\|x_u \times x_v\|^2 = \|x_u\|^2\|x_v\|^2 - (x_u\cdot x_v)^2$$

Using $E$, $F$, $G$:

$$\|x_u \times x_v\|^2 = EG - F^2$$

Therefore, $\|x_u \times x_v\| = \sqrt{EG - F^2}$ and

$$dA = \sqrt{EG - F^2}\,du\,dv$$

## 4. Why does det(I) appear?

The determinant of the fundamental form is

$$\det(I) = \begin{vmatrix} E & F \\ F & G \end{vmatrix} = EG - F^2$$

Therefore,

$$dA = \sqrt{\det(I)}\,du\,dv$$

So the total surface area is

$$A = \iint \sqrt{\det(I)}\,du\,dv$$

which is the same as

$$A = \iint \sqrt{EG - F^2}\,du\,dv$$

## 5. Main idea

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

## More details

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

## Parameters vs coordinates

A surface parameterization is a mapping $x(u,v)$ from a 2D parameter domain to a surface in 3D space. The parameters of the surface are exactly $u$ and $v$; there is no separate set of "actual surface parameters." The role of $u$ and $v$ is to identify points on the surface, while $x(u,v)$ gives the corresponding position in 3D space.

- **For example**, $x(u,v) = (u, v, u^2 + v^2)$ maps each parameter pair $(u,v)$ to a point with Cartesian coordinates $(x,y,z) = (u, v, u^2 + v^2)$, producing a paraboloid surface.
- **Similarly**, a sphere can be parameterized by $x(u,v) = (r\sin u\cos v,\ r\sin u\sin v,\ r\cos u)$, where $u$ and $v$ are the surface parameters and the resulting point has Cartesian coordinates $(x,y,z)$.

Thus, $(u,v)$ are coordinates in the parameter domain, while $(x,y,z)$ are coordinates in 3D space. The surface itself is the collection of all points $x(u,v)$ as $u$ and $v$ vary over the domain.

> **In short:** $u$ and $v$ tell us which point on the surface we are referring to, and $x(u,v)$ tells us where that point is located in 3D space.

[[First fundamental form, covariance and anisotropy]] →

## Topics

[[Fundamental forms]] · [[Parametric curves and surfaces]]
