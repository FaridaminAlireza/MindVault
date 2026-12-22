---
type: concept
subject: Linear algebra
---
# Linear transformations: scaling and rotation

Index: [[Mathematics/Linear algebra/index|Linear algebra index]]

## Key idea

### Scaling transformation

![[scale_rotate.png|560]]
*Figure: A shape under a scaling matrix (stretches x by 1.8, shrinks y to 0.6, area × 1.08 = det) and under a rotation matrix (angles and lengths kept, det = 1).*

> [!abstract] ⁂
> The basic 2D linear transformations and their matrices: **scaling** (stretch along the axes), **rotation**, **shear**, **reflection**, and their combinations by matrix multiplication. Each is defined by where it sends the two basis vectors, which become the matrix's columns. Related: [[Matrices as transformations]], [[Linear transformations - scaling and rotation]].

#### 1. Scaling Transformation

Scaling changes the size of a vector along each axis.

**Matrix form in 2D:**

$$S = \begin{bmatrix} s_x & 0 \\ 0 & s_y \end{bmatrix}$$

where $s_x, s_y$ are scaling factors along $x$ and $y$.

**Transformation:**

$$\begin{bmatrix} x' \\ y' \end{bmatrix} = \begin{bmatrix} s_x & 0 \\ 0 & s_y \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} s_x x \\ s_y y \end{bmatrix}$$

**Proof / Reasoning:**

- Each coordinate is multiplied by a constant scaling factor.
- If $s_x > 1$ or $s_y > 1$, it stretches along that axis; if $0 < s_x < 1$, it shrinks.

**Example:** Scale by 2 along $x$ and 0.5 along $y$: $S = \begin{bmatrix} 2 & 0 \\ 0 & 0.5 \end{bmatrix}$. Apply to vector $[3, 4]$:

$$[2\cdot3,\ 0.5\cdot4] = [6, 2]$$

---

#### 2. Rotation Transformation

Rotation rotates a vector by an angle $\theta$ counterclockwise about the origin.

**Matrix form in 2D:**

$$R(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$$

**Transformation:**

$$\begin{bmatrix} x' \\ y' \end{bmatrix} = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} x\cos\theta - y\sin\theta \\ x\sin\theta + y\cos\theta \end{bmatrix}$$

**Proof / Reasoning:**

- Express vector in polar coordinates: $x = r\cos\varphi$, $y = r\sin\varphi$.
- Rotating by $\theta$:
  - $x' = r\cos(\varphi + \theta) = x\cos\theta - y\sin\theta$
  - $y' = r\sin(\varphi + \theta) = x\sin\theta + y\cos\theta$

##### Complete version

We start with a 2D point $(x, y)$. Any point in 2D can be expressed in polar form:

$$x = r \cos\varphi, \qquad y = r \sin\varphi$$

where

- $r$ is the magnitude (distance from origin): $r = \sqrt{x^2 + y^2}$
- $\varphi$ is the angle the vector makes with the positive x-axis

Now we rotate this vector by an angle $\theta$. A rotation adds angle $\theta$ to $\varphi$: **New angle = $\varphi + \theta$**. So after rotation:

$$x' = r \cos(\varphi + \theta), \qquad y' = r \sin(\varphi + \theta)$$

Now apply angle sum identities from trigonometry:

$$\cos(A + B) = \cos A\cos B - \sin A\sin B, \qquad \sin(A + B) = \sin A\cos B + \cos A\sin B$$

Let $A = \varphi$, $B = \theta$:

$$\cos(\varphi + \theta) = \cos\varphi\cos\theta - \sin\varphi\sin\theta, \qquad \sin(\varphi + \theta) = \sin\varphi\cos\theta + \cos\varphi\sin\theta$$

Substitute back $x = r\cos\varphi$ and $y = r\sin\varphi$:

$$
\begin{aligned}
x' &= r [\cos\varphi\cos\theta - \sin\varphi\sin\theta] = (r\cos\varphi)\cos\theta - (r\sin\varphi)\sin\theta = x\cos\theta - y\sin\theta \\
y' &= r [\sin\varphi\cos\theta + \cos\varphi\sin\theta] = (r\sin\varphi)\cos\theta + (r\cos\varphi)\sin\theta = x\sin\theta + y\cos\theta
\end{aligned}
$$

**Final result:**

$$x' = x\cos\theta - y\sin\theta, \qquad y' = x\sin\theta + y\cos\theta$$

**Meaning:** A rotation in the plane can be expressed entirely using $x$ and $y$ without needing $r$ or $\varphi$ after substitution. This gives us the rotation matrix:

$$\begin{bmatrix} x' \\ y' \end{bmatrix} = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix}$$

**Example:** Rotate $(1,0)$ by 90 degrees ($\pi/2$ radians):

$$R(\pi/2) = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}, \qquad \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix} \begin{bmatrix} 1 \\ 0 \end{bmatrix} = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$$

---

#### 3. Shear Transformation

Shear slants the shape along one axis while keeping the other fixed.

**Horizontal shear** ($x$ changes with $y$):

$$H = \begin{bmatrix} 1 & k_x \\ 0 & 1 \end{bmatrix}, \qquad x' = x + k_x y, \quad y' = y$$

**Vertical shear** ($y$ changes with $x$):

$$V = \begin{bmatrix} 1 & 0 \\ k_y & 1 \end{bmatrix}, \qquad x' = x, \quad y' = y + k_y x$$

**Proof / Reasoning:**

- Shear shifts one coordinate linearly with respect to the other.
- Determinant of shear matrix is 1, so area is preserved but angles change.

**Example:** Horizontal shear with $k_x = 2$ on $(1,2)$:

$$\begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix} \begin{bmatrix} 1 \\ 2 \end{bmatrix} = [1+2\cdot2,\ 2] = [5,2]$$

---

#### 4. Reflection Transformation

Reflection flips vectors across a line or axis. Matrix forms in 2D:

| About x-axis | About y-axis | About $y=x$ |
|---|---|---|
| $\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$ | $\begin{bmatrix} -1 & 0 \\ 0 & 1 \end{bmatrix}$ | $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ |

**Example:** Reflect $(3,4)$ across x-axis:

$$\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix} \begin{bmatrix} 3 \\ 4 \end{bmatrix} = [3,-4]$$

---

#### 5. Combined Transformation

Multiple transformations can be combined by multiplying matrices. **Order matters.**

**Example:** Scale → Rotate → Shear:

$$T = H R S$$

Apply $T$ to vector $v$ to perform all three in sequence.

---

#### 6. Key Insights

1. **Determinant** of transformation matrix tells area/volume change:
   - $|\det| > 1$ → stretches
   - $|\det| < 1$ → shrinks
   - $|\det| = 1$ → preserves area (rotation, shear, reflection)
2. **Eigenvectors and eigenvalues:**
   - Directions only scaled, not rotated.
   - Scaling matrix eigenvectors are along axes.
3. **Geometric meaning:**
   - Scaling → stretch/shrink
   - Rotation → spin around origin
   - Shear → slant shape while preserving area
   - Reflection → mirror image

### Rotation in 3D and higher dimensions

Rotation in 3D and higher dimensions is much richer and a bit trickier than in 2D.

#### Rotation in 2D (for comparison)

In 2D, rotation is simple:

- There is only one axis of rotation (the origin)
- There is only one angle that determines rotation

→ Any rotation is fully described by a single number: $\theta$

Rotation matrix (2×2):

$$\begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$$

---

#### Rotation in 3D

In 3D:

- Rotation does not happen around the origin alone
- It happens about an axis (a line through the origin)
- You still have a single angle $\theta$

→ Rotation is determined by: (a) the axis of rotation (unit vector $u$), (b) the angle $\theta$.

This leads to multiple valid rotation matrices in 3D. Example: rotation around the Z-axis; similarly, around the X or Y axes:

| Rotation around the Z-axis | Rotate around X-axis | Rotate around Y-axis |
|---|---|---|
| $\begin{bmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix}$ | $\begin{bmatrix} 1 & 0 & 0 \\ 0 & \cos\theta & -\sin\theta \\ 0 & \sin\theta & \cos\theta \end{bmatrix}$ | $\begin{bmatrix} \cos\theta & 0 & \sin\theta \\ 0 & 1 & 0 \\ -\sin\theta & 0 & \cos\theta \end{bmatrix}$ |

More generally, rotation about any axis $u = (u_x, u_y, u_z)$ uses **Rodrigues' rotation formula** (3×3 matrix).

**Key idea:**

- There is no single universal rotation matrix in 3D like in 2D
- The space of rotations in 3D is much larger — described by $SO(3)$ (3 degrees of freedom)

---

#### Rotation in 4D (and higher dimensions)

Things become even more interesting. In 4D:

- Rotation does not happen around a line
- It happens inside a plane (2D subspace)
- You must choose which plane to rotate in

Examples of planes: x-y plane, x-z plane, y-w plane, etc…

Each plane gets its own independent rotation angle.

**Example:** Rotation in the x-y plane (4×4 matrix):

$$\begin{bmatrix} \cos\theta & -\sin\theta & 0 & 0 \\ \sin\theta & \cos\theta & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}$$

But we could also rotate in another plane simultaneously, e.g., z-w plane:

$$\begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & \cos\varphi & -\sin\varphi \\ 0 & 0 & \sin\varphi & \cos\varphi \end{bmatrix}$$

This means a 4D object can rotate in two planes at once. Example: It may spin one way in x-y and a different way in z-w.

In $n$ dimensions ($n > 2$):

- Rotations always occur in planes
- Number of independent rotation planes = $n(n-1)/2$

→ That's the number of degrees of freedom for rotation in nD

---

#### Summary

| Dimension | What defines rotation? | Degrees of freedom |
|---|---|---|
| 2D | Only angle $\theta$ | 1 |
| 3D | Axis + angle | 3 |
| 4D | Several planes (each with angle) | 6 |
| nD | Multiple planes | $n(n-1)/2$ |

---

#### Key insights

- ✔ In 2D → rotation in 1 plane
- ✔ In 3D → rotation about 1 axis (equivalently: rotation in a plane perpendicular to the axis)
- ✔ In 4D+ → rotation can occur in multiple independent planes at once

**Example phenomenon in 4D:** A shape can rotate without anything that looks like "turning" to a 3D observer — one part of rotation can cancel another from 3D view.

---

**Learn more?**

- Rodrigues' formula derivation
- Why gimbal lock happens in 3D but not in 4D
- Connection to Special Orthogonal Groups $SO(n)$

### Rodrigues' rotation formula

*Derivation of Rodrigues' Rotation Formula and how 3D rotations are constructed from the idea of 2D rotations around coordinate axes.*

#### Part 1 — Rotation in 2D (the seed idea)

In 2D, rotation of a vector $(x, y)$ by angle $\theta$ around the origin:

$$\begin{bmatrix} x' \\ y' \end{bmatrix} = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix}$$

This rotates in the x–y plane, which is equivalent to a 3D rotation around the z-axis.

Extend the 2×2 matrix to 3×3 (preserve $z$):

$$\begin{bmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix}$$

This is the rotation around z-axis.

> So: 2D rotation is the blueprint for all 3D rotations.

#### Part 2 — Rotation in 3D about a coordinate axis

We can similarly rotate around $x$ or $y$ by rotating the planes:

**1. Rotate around x-axis** → rotate the y–z plane:

$$\begin{bmatrix} 1 & 0 & 0 \\ 0 & \cos\theta & -\sin\theta \\ 0 & \sin\theta & \cos\theta \end{bmatrix}$$

**2. Rotate around y-axis** → rotate the z–x plane:

$$\begin{bmatrix} \cos\theta & 0 & \sin\theta \\ 0 & 1 & 0 \\ -\sin\theta & 0 & \cos\theta \end{bmatrix}$$

So we now know:

> Any rotation in 3D around a coordinate axis is just a 2D rotation in a perpendicular plane.

##### But this is not enough

We need to rotate around any arbitrary axis, not just $x, y, z$. To do that, we need a formula that works for any unit vector axis $u = (u_x, u_y, u_z)$.

This leads us to Rodrigues' Rotation Formula.

#### Part 3 — Geometric decomposition of a vector v

Let:

- $u$ = axis of rotation (unit vector, $|u| = 1$)
- $v$ = vector we want to rotate
- $\theta$ = rotation angle

We decompose $v$ into parts parallel and perpendicular to $u$:

1. **Parallel component:** $v_{\parallel} = (u \cdot v)\, u$
2. **Perpendicular component:** $v_{\perp} = v - v_{\parallel}$
3. **A third direction perpendicular to both:** $v_{\times} = u \times v$

These three vectors are mutually perpendicular.

**Important geometric facts:**

- Rotating $v$ around $u$ does not change the parallel part.
- Only $v_{\perp}$ rotates in the plane perpendicular to $u$.
- $v_{\times}$ gives the 90°-rotated direction inside that plane.

So rotation must look like:

$$R(u,\theta)v = v_{\parallel}\ (\text{unchanged}) + (v_{\perp}\cos\theta) + (v_{\times}\sin\theta)$$

> This is the core idea of Rodrigues' formula.

Only $v_{\perp}$ participates in the rotation, and this rotation is a 2D rotation inside the plane perpendicular to $u$. So $v_{\perp}$ is rotated just like a 2D vector:

$$x' = x\cos\theta - y\sin\theta, \qquad y' = x\sin\theta + y\cos\theta$$

This same pattern MUST appear in 3D rotations — because inside the perpendicular plane, the rotation is literally a 2D rotation. That's why $\cos\theta$ and $\sin\theta$ appear.

**Cross product behaves like a 90° rotation inside that plane.** For example, with the z-axis rotation:

- z-axis $= (0, 0, 1)$
- $v_{\perp} = (x, y, 0)$
- $u \times v_{\perp} = (0,0,1) \times (x,y,0) = (-y, x, 0)$

But $(-y, x)$ is the 90° rotation of $(x,y)$ in the xy-plane. So:

- $v_{\perp}$ plays the role of "x-axis direction in the plane"
- $v_{\times}$ plays the role of "y-axis direction in the plane" (90° shift)

In every plane, for every axis $u$, the cross product $u \times v_{\perp}$ produces the direction that is exactly 90° ahead of $v_{\perp}$ with respect to the rotation direction. Therefore:

- $v_{\perp}$ = "cos basis direction"
- $v_{\times}$ = "sin basis direction" (90° shifted)

Just like in 2D rotations ($x' = x\cos\theta - y\sin\theta$, $y' = x\sin\theta + y\cos\theta$), we need two perpendicular directions in the plane. $v_{\perp}$ and $v_{\times}$ ARE those two directions.

---

Great — you understand the 2D rotation formula and the idea that `v_perp` and `v_cross` are two perpendicular directions in the plane. Now the remaining question is:

> **How exactly do these two ideas connect? How do we replace the 2D basis vectors $(i, j)$ with the 3D basis vectors $(v_{\perp}, v_{\times})$?**

##### 0. Recall: 2D rotation uses two perpendicular directions

In 2D, the standard basis is $e_1 = (1, 0)$, $e_2 = (0, 1)$. These are:

- perpendicular
- unit length
- span the xy-plane

Rotate a vector $v = x\,e_1 + y\,e_2$. Rotation gives:

$$R(v) = x\cos\theta\, e_1 + x\sin\theta\, e_2 + y(-\sin\theta)\, e_1 + y\cos\theta\, e_2$$

Or grouped:

$$R(v) = (x\cos\theta - y\sin\theta)\,e_1 + (x\sin\theta + y\cos\theta)\,e_2$$

##### 1. In 3D, rotation still happens in a 2D plane

When rotating a vector $v$ in 3D around an axis $u$, the motion still happens **in a 2D plane** — the plane perpendicular to $u$.

So inside that plane, you again need:

- a first perpendicular direction
- a second perpendicular direction rotated 90° from the first

In the xy-plane we used $(1,0)$ and $(0,1)$. But in a general plane, those directions are not convenient. Instead we use:

- $e_1' = v_{\perp}$ (the component of $v$ inside the plane)
- $e_2' = v_{\times} = u \times v_{\perp}$ (the 90°-rotated version)

These two form an orthogonal basis **for the rotation plane**. So think of them as the new "i and j" inside this plane.

##### 2. How exactly we change from (e₁, e₂) → (v_perp, v_cross)

Let's imagine we take the 2D formula:

$$x' = x\cos\theta - y\sin\theta, \qquad y' = x\sin\theta + y\cos\theta$$

This works when:

- $x$ is the coordinate along the first direction
- $y$ is the coordinate along the second direction

But in a general 3D plane, the first direction is $v_{\perp}$ (the direction currently pointing to $v$) and the second direction (90° advanced direction) is $v_{\times} = u \times v_{\perp}$.

So we now think:

- $x$ = coefficient of $v$ in the $v_{\perp}$ direction
- $y$ = coefficient of $v$ in the $v_{\times}$ direction

But because we constructed $v_{\perp}$ = projection of $v$, $v_{\times} = u \times v_{\perp}$, and $v$ has **no component along $v_{\times}$ before rotation**, we only have:

$$x = |v_{\perp}|, \qquad y = 0$$

This means $v$ looks like:

$$v = (|v_{\perp}| \text{ along } e_1') + (0 \text{ along } e_2')$$

where $e_1'$ = unit vector parallel to $v_{\perp}$, $e_2'$ = unit vector parallel to $v_{\times}$.

Now, apply the 2D rotation inside that plane. After rotation:

- component along $e_1'$ $= |v_{\perp}|\cos\theta$
- component along $e_2'$ $= |v_{\perp}|\sin\theta$

Now convert back from components to vectors:

- component along $e_1'$ → $v_{\perp}\cos\theta$
- component along $e_2'$ → $v_{\times}\sin\theta$

That's where these terms come from.

##### 3. Putting it all together

Start with $v$. Decompose:

$$v = v_{\parallel} + v_{\perp}$$

Rotate only the perpendicular part: you take the perpendicular plane and treat it like a 2D plane. In that plane:

- $v_{\perp}$ is your "x direction"
- $v_{\times}$ is your "y direction"
- original vector has coordinates $(|v_{\perp}|, 0)$

After 2D rotation by $\theta$:

$$(\text{new}_x, \text{new}_y) = (|v_{\perp}|\cos\theta,\ |v_{\perp}|\sin\theta)$$

Convert back to vectors:

- new $v_{\perp}$ $= v_{\perp}\cos\theta$
- new $v_{\times}$ $= v_{\times}\sin\theta$

Add the unchanged parallel part:

$$R(v) = v_{\parallel} + v_{\perp}\cos\theta + v_{\times}\sin\theta$$

##### 4. Analogy — rotating the basis vectors

| In 2D | In 3D plane |
|---|---|
| $e_1 \to e_1\cos\theta + e_2\sin\theta$ | $e_1' \to e_1'\cos\theta + e_2'\sin\theta$ |
| $e_2 \to -e_1\sin\theta + e_2\cos\theta$ | $e_2' \to -e_1'\sin\theta + e_2'\cos\theta$ |

Now assign:

$$e_1' = v_{\perp} / |v_{\perp}|, \qquad e_2' = v_{\times} / |v_{\times}|$$

Then reconstruct the vector in that plane.

##### 5. Summary (very simple version)

1. Rotation in 3D still happens in a 2D plane.
2. That plane has its own "x-axis" $= v_{\perp}$.
3. It has its own "y-axis" $= v_{\times} = u \times v_{\perp}$.
4. Inside that plane, we apply the *ordinary* 2D rotation formula.
5. Then we convert back from $(x', y')$ to the actual vector:
   $$\text{new } v = v_{\parallel} + x' e_1' + y' e_2'$$

which becomes:

$$R(v) = v_{\parallel} + v_{\perp}\cos\theta + v_{\times}\sin\theta.$$

#### Part 4 — Cleaning up the formula

We substitute:

$$v_{\parallel} = (u \cdot v)u, \qquad v_{\perp} = v - (u \cdot v)u, \qquad v_{\times} = u \times v$$

Plug them into:

$$R(v) = v_{\parallel} + \cos\theta\, v_{\perp} + \sin\theta\, v_{\times}$$

Expand:

$$R(v) = (u \cdot v)u + \cos\theta\,[v - (u \cdot v)u] + \sin\theta\,(u \times v)$$

Distribute $\cos\theta$:

$$R(v) = (u \cdot v)u + \cos\theta\, v - \cos\theta\,(u \cdot v)u + \sin\theta\,(u \times v)$$

Group terms:

$$R(v) = \cos\theta\, v + \sin\theta\,(u \times v) + (1 - \cos\theta)(u \cdot v)u$$

> This is the vector form of Rodrigues' rotation formula.

---

#### Part 5 — Matrix form (the famous formula)

We now rewrite the vector expression using matrices.

1. Write $u = (u_x, u_y, u_z)$.
2. Define the "cross product matrix":
   $$[u]_\times = \begin{bmatrix} 0 & -u_z & u_y \\ u_z & 0 & -u_x \\ -u_y & u_x & 0 \end{bmatrix}$$
   such that $[u]_\times v = u \times v$.
3. Also, define $uu^T$ (outer product):
   $$uu^T = \begin{bmatrix} u_xu_x & u_xu_y & u_xu_z \\ u_yu_x & u_yu_y & u_yu_z \\ u_zu_x & u_zu_y & u_zu_z \end{bmatrix}$$
4. Combine terms from:
   $$R(v) = \cos\theta\, I v + \sin\theta\, [u]_\times v + (1 - \cos\theta)(uu^T)v$$

Factor out $v$:

$$R = \cos\theta\, I + \sin\theta\, [u]_\times + (1 - \cos\theta)\, uu^T$$

> This is the matrix form of Rodrigues' rotation formula.

---

#### Part 6 — Intuition summary

Rodrigues' formula comes from:

1. Breaking $v$ into: parallel, perpendicular, cross-product directions
2. Rotating the perpendicular plane using the 2D rotation formula
3. Reassembling the components
4. Rewriting everything as matrices

So the process generalizes:

> 2D rotation → rotation around z → rotation around any coordinate axis → rotation around any unit vector axis $u$

This is why Rodrigues' formula is the universal 3D rotation formula.

---

#### Part 7 — Final formulas

**Vector form:**

$$R(u,\theta)v = v\cos\theta + (u \times v)\sin\theta + u\,(u \cdot v)(1 - \cos\theta)$$

**Matrix form:**

$$R = \cos\theta\, I + \sin\theta\, [u]_\times + (1 - \cos\theta)\,(uu^T)$$

Raw text:

```
R(u,θ)v = v*cosθ + (u×v)*sinθ + u*(u⋅v)*(1 − cosθ)
R = cosθ*I + sinθ*[u]_x + (1−cosθ)*(u*u^T)
```

##### Learn more?

- why quaternions encode the same rotation
- how to derive rotation matrices from quaternion multiplication
- how to combine rotations cleanly without gimbal lock
