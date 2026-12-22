---
type: concept
subject: Geometry processing
---
# Trilinear interpolation

Index: [[Applied mathematics/Geometry processing/index|Geometry processing]]

> [!abstract] ⁂
> When a function is known only at the 8 corners of a box (a voxel), **trilinear interpolation** estimates it at any point inside by doing ordinary linear interpolation three times: along $x$, then $y$, then $z$. It is the 3D version of [[Bilinear interpolation]] and is used to sample volume data, e.g. in [[Marching cubes#Marching cubes - method|marching cubes]] and [[Distance fields]]. Prerequisite: 1D linear interpolation.

![[trilinear.png|460]]
*Figure: Trilinear interpolation inside a voxel: interpolate along x on the four x-edges (red points), then along y between those pairs (green points), then once along z to reach p. Seven linear interpolations in all, using the 8 corner values.*

## Key idea

### 1. Motivation

Suppose we know values of a function only at the eight corners of a rectangular box (a voxel in 3D space). For example:

- Temperature at the corners of a cube
- Density values in a CT scan
- Color values inside a 3D texture
- Signed distance values in a volumetric grid

We want to estimate the function value at an arbitrary point inside the box. The simplest method is **trilinear interpolation**. The name comes from: linear in $x$, linear in $y$, linear in $z$. It is the 3D extension of:

- Linear interpolation (1D)
- Bilinear interpolation (2D)

---

### 2. Geometry

Consider a box $(x_0,y_0,z_0) \to (x_1,y_1,z_1)$ with function values known at all eight corners. Corner notation:

| | |
|---|---|
| $f_{000} = f(x_0,y_0,z_0)$ | $f_{001} = f(x_0,y_0,z_1)$ |
| $f_{100} = f(x_1,y_0,z_0)$ | $f_{101} = f(x_1,y_0,z_1)$ |
| $f_{010} = f(x_0,y_1,z_0)$ | $f_{011} = f(x_0,y_1,z_1)$ |
| $f_{110} = f(x_1,y_1,z_0)$ | $f_{111} = f(x_1,y_1,z_1)$ |

We want $f(x,y,z)$ for a point inside the box.

---

### 3. Normalized coordinates

Define local coordinates:

$$u = \frac{x - x_0}{x_1 - x_0}, \qquad v = \frac{y - y_0}{y_1 - y_0}, \qquad w = \frac{z - z_0}{z_1 - z_0}$$

Then $0 \le u,v,w \le 1$. **Interpretation:** $u$ = relative position in x direction, $v$ = relative position in y direction, $w$ = relative position in z direction. For example: $u = 0.3$ means 30% from $x_0$ toward $x_1$.

---

### 4. Reminder: 1D linear interpolation

Suppose we know $f_0$ and $f_1$ at the ends of an interval. Then

$$f(u) = (1-u)f_0 + uf_1$$

Check: $u = 0$ gives $f_0$; $u = 1$ gives $f_1$. This is a weighted average. The weights $(1-u)$, $u$ sum to 1.

### 5. Step 1: Interpolate along x

| Edge | Interpolated value |
|---|---|
| $z=z_0$, $y=y_0$ | $c_{00} = (1-u)f_{000} + uf_{100}$ |
| $z=z_0$, $y=y_1$ | $c_{10} = (1-u)f_{010} + uf_{110}$ |
| $z=z_1$, $y=y_0$ | $c_{01} = (1-u)f_{001} + uf_{101}$ |
| $z=z_1$, $y=y_1$ | $c_{11} = (1-u)f_{011} + uf_{111}$ |

We now have four interpolated values.

---

### 6. Step 2: Interpolate along y

Interpolate between $c_{00}$ and $c_{10}$: $d_0 = (1-v)c_{00} + vc_{10}$

Interpolate between $c_{01}$ and $c_{11}$: $d_1 = (1-v)c_{01} + vc_{11}$

Now only two values remain.

### 7. Step 3: Interpolate along z

Finally:

$$f(u,v,w) = (1-w)d_0 + wd_1$$

This is the trilinear interpolated value.

---

### 8. Expanding the formula

Substitute $d_0$ and $d_1$. Then substitute $c$-values. After expansion:

$$\begin{aligned}
f(u,v,w) = {} & (1-u)(1-v)(1-w)f_{000} + u(1-v)(1-w)f_{100} \\
& + (1-u)v(1-w)f_{010} + uv(1-w)f_{110} \\
& + (1-u)(1-v)w\,f_{001} + u(1-v)w\,f_{101} \\
& + (1-u)vw\,f_{011} + uvw\,f_{111}
\end{aligned}$$

This is the standard trilinear interpolation formula.

---

### 9. Basis functions

The eight weights are:

| | |
|---|---|
| $N_{000} = (1-u)(1-v)(1-w)$ | $N_{001} = (1-u)(1-v)w$ |
| $N_{100} = u(1-v)(1-w)$ | $N_{101} = u(1-v)w$ |
| $N_{010} = (1-u)v(1-w)$ | $N_{011} = (1-u)vw$ |
| $N_{110} = uv(1-w)$ | $N_{111} = uvw$ |

Thus

$$f(u,v,w) = \sum N_{ijk}\,f_{ijk}$$

These are called the **trilinear basis functions**.

### 10. Why do the weights sum to one?

Add all eight basis functions:

$$[(1-u)+u]\,[(1-v)+v]\,[(1-w)+w] = 1\cdot1\cdot1 = 1$$

Therefore

$$\sum N_{ijk} = 1$$

This property is called the **partition of unity**. Consequences:

- weighted average
- no artificial scaling
- constant functions reproduced exactly

---

### 12. Why is it called "trilinear"?

Fix $y$ and $z$. Then $v$ and $w$ become constants. The formula becomes $f(u) = A + Bu$, which is linear in $u$. Similarly:

- fixing $x$ and $z$ gives a linear function in $v$
- fixing $x$ and $y$ gives a linear function in $w$

Hence the function is linear in each variable separately. Therefore it is called trilinear.

### 13. Polynomial form

After collecting terms:

$$f(u,v,w) = a_0 + a_1u + a_2v + a_3w + a_4uv + a_5uw + a_6vw + a_7uvw$$

Notice: $u^2$, $v^2$, $w^2$ do not appear. The highest-order term is $uvw$.

---

### 15. Geometric interpretation

Each corner pulls the result according to its distance. A corner near the query point receives a larger weight. A corner far away receives a smaller weight. For example, $N_{000} = (1-u)(1-v)(1-w)$ becomes large when the point is close to corner $(0,0,0)$.

Thus trilinear interpolation computes a distance-based weighted average of the eight corner values.

---

### 16. Error behavior

Trilinear interpolation exactly reproduces:

- constant functions
- linear functions
- functions of the form $a_0+a_1x+a_2y+a_3z+a_4xy+a_5xz+a_6yz+a_7xyz$

Errors arise when the true function contains $x^2$, $y^2$, $z^2$ or higher-order terms. Therefore accuracy improves as the grid cells become smaller.

---

### 17. Applications

| Field | Uses |
|---|---|
| Computer graphics | volume rendering · voxel grids · 3D textures |
| Medical imaging | CT volumes · MRI volumes |
| Scientific computing | scalar fields · finite-volume data |
| Geometry processing | signed distance fields · level-set methods · volumetric meshes |
| Machine learning | neural field sampling · 3D feature grids |

## Example

### 14. Numerical example

Consider a unit cube. Corner values:

| $f_{000}$ | $f_{100}$ | $f_{010}$ | $f_{110}$ | $f_{001}$ | $f_{101}$ | $f_{011}$ | $f_{111}$ |
|---|---|---|---|---|---|---|---|
| 0 | 10 | 20 | 30 | 40 | 50 | 60 | 70 |

Find the value at $(u,v,w) = (0.5,0.5,0.5)$, the center of the cube. Every basis function equals $(0.5)(0.5)(0.5) = 0.125$. Therefore

$$f = 0.125(0+10+20+30+40+50+60+70) = 0.125(280) = 35$$

The interpolated value at the center is $f = 35$, which is simply the average of the eight corners.

## Proof / derivation

### 11. Proof of exact corner reproduction

Consider corner $(u,v,w) = (0,0,0)$. Then $N_{000} = 1$ and all other basis functions = 0. Therefore $f(0,0,0) = f_{000}$. Similarly:

$$f(1,0,0) = f_{100},\ f(0,1,0) = f_{010},\ f(1,1,0) = f_{110},\ f(0,0,1) = f_{001},\ f(1,0,1) = f_{101},\ f(0,1,1) = f_{011},\ f(1,1,1) = f_{111}$$

Thus every corner value is reproduced exactly. This is the **interpolation property**.
