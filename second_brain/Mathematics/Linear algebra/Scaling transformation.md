---
type: concept
level: 1-foundation
subject: Linear algebra
source: mathematical_concepts/linalg_transformations.py
part_of: "[[Linear transformations - scaling and rotation]]"
tags: [math/linear-algebra, level/1-foundation]
---
# Scaling transformation

Part 1 of [[Linear transformations - scaling and rotation]] · Map: [[Linear algebra (map)]]

![[scale_rotate.png|560]]
*Figure: A shape under a scaling matrix (stretches x by 1.8, shrinks y to 0.6, area × 1.08 = det) and under a rotation matrix (angles and lengths kept, det = 1).*

> [!abstract] Overview *(added)*
> The basic 2D linear transformations and their matrices: **scaling** (stretch along the axes), **rotation**, **shear**, **reflection**, and their combinations by matrix multiplication. Each is defined by where it sends the two basis vectors, which become the matrix's columns. Related: [[Matrices as transformations]], [[Linear transformations - scaling and rotation]].

## 1. Scaling Transformation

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

## 2. Rotation Transformation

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

### Complete version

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

## 3. Shear Transformation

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

## 4. Reflection Transformation

Reflection flips vectors across a line or axis. Matrix forms in 2D:

| About x-axis | About y-axis | About $y=x$ |
|---|---|---|
| $\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$ | $\begin{bmatrix} -1 & 0 \\ 0 & 1 \end{bmatrix}$ | $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ |

**Example:** Reflect $(3,4)$ across x-axis:

$$\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix} \begin{bmatrix} 3 \\ 4 \end{bmatrix} = [3,-4]$$

---

## 5. Combined Transformation

Multiple transformations can be combined by multiplying matrices. **Order matters.**

**Example:** Scale → Rotate → Shear:

$$T = H R S$$

Apply $T$ to vector $v$ to perform all three in sequence.

---

## 6. Key Insights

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

[[Rotation in 3D and higher dimensions]] →

## Topics

[[Determinant]] · [[Eigenvalues and eigenvectors]] · [[Rotation]]
