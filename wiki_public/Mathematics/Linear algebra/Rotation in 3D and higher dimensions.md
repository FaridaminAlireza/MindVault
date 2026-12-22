---
type: concept
level: 2-core
subject: Linear algebra
source: mathematical_concepts/linalg_transformations.py
part_of: "[[Linear transformations - scaling and rotation]]"
tags: [math/linear-algebra, level/2-core]
---
# Rotation in 3D and higher dimensions

Part 2 of [[Linear transformations - scaling and rotation]] · Map: [[Linear algebra (map)]]


Rotation in 3D and higher dimensions is much richer and a bit trickier than in 2D.

## Rotation in 2D (for comparison)

In 2D, rotation is simple:

- There is only one axis of rotation (the origin)
- There is only one angle that determines rotation

→ Any rotation is fully described by a single number: $\theta$

Rotation matrix (2×2):

$$\begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$$

---

## Rotation in 3D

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

## Rotation in 4D (and higher dimensions)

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

## Summary

| Dimension | What defines rotation? | Degrees of freedom |
|---|---|---|
| 2D | Only angle $\theta$ | 1 |
| 3D | Axis + angle | 3 |
| 4D | Several planes (each with angle) | 6 |
| nD | Multiple planes | $n(n-1)/2$ |

---

## Key insights

- ✔ In 2D → rotation in 1 plane
- ✔ In 3D → rotation about 1 axis (equivalently: rotation in a plane perpendicular to the axis)
- ✔ In 4D+ → rotation can occur in multiple independent planes at once

**Example phenomenon in 4D:** A shape can rotate without anything that looks like "turning" to a 3D observer — one part of rotation can cancel another from 3D view.

---

**Learn more?**

- Rodrigues' formula derivation
- Why gimbal lock happens in 3D but not in 4D
- Connection to Special Orthogonal Groups $SO(n)$

← [[Scaling transformation]] · [[Rodrigues' rotation formula]] →

## Topics

[[Rotation]]
