---
type: concept
level: 1-foundation
subject: Linear algebra
source: mathematical_concepts/linalg_determinant_2d.py
tags: [math/linear-algebra, level/1-foundation]
---
# Determinant of a 2x2 matrix

Map: [[Linear algebra (map)]] · Source: `mathematical_concepts/linalg_determinant_2d.py`

> [!abstract] Overview *(added)*
> For $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$, $\det A = ad - bc$. This note proves that $\lvert ad - bc \rvert$ is the **area of the parallelogram** spanned by the two column vectors, starting from area $= \lvert u \rvert \lvert v \rvert \sin\theta$. The sign tells whether the second vector is counter-clockwise (positive) or clockwise (negative) from the first. Next: [[Determinant of a 3x3 matrix]].

## Why the 2D Determinant Gives the Parallelogram Area

Consider two 2D vectors:

$$u = (u_x, u_y), \qquad v = (v_x, v_y)$$

We want the area of the parallelogram spanned by $u$ and $v$.

### Step 1: Area formula for a parallelogram

The area of a parallelogram is: **Area = base × height**

- Choose $u$ as the base vector.
- Height = perpendicular distance from the tip of $v$ to the line along $u$.

Let $\theta$ = angle between $u$ and $v$. Then:

$$\text{Height} = |v| \sin(\theta)$$

So:

$$\text{Area} = |u| \times \text{Height} = |u| \times |v| \sin(\theta)$$

### Step 2: Express $|u|$, $|v|$, and $\sin(\theta)$ in components

- The magnitude of $u$: $|u| = \sqrt{u_x^2 + u_y^2}$
- The magnitude of $v$: $|v| = \sqrt{v_x^2 + v_y^2}$

From the dot product formula:

$$u \cdot v = |u||v| \cos(\theta) \;\Rightarrow\; \cos(\theta) = \frac{u_x v_x + u_y v_y}{|u||v|}$$

Then $\sin^2(\theta) = 1 - \cos^2(\theta)$ gives:

$$\sin^2(\theta) = 1 - \frac{(u_x v_x + u_y v_y)^2}{|u|^2 |v|^2} = \frac{|u|^2 |v|^2 - (u_x v_x + u_y v_y)^2}{|u|^2 |v|^2}$$

$$\sin(\theta) = \frac{\sqrt{|u|^2 |v|^2 - (u_x v_x + u_y v_y)^2}}{|u||v|}$$

### Step 3: Area = $|u||v| \sin(\theta)$

Substitute $\sin(\theta)$ in the area formula:

$$\text{Area} = |u| |v| \sin(\theta) = |u| |v| \times \frac{\sqrt{|u|^2 |v|^2 - (u_x v_x + u_y v_y)^2}}{|u||v|} = \sqrt{|u|^2 |v|^2 - (u_x v_x + u_y v_y)^2}$$

### Step 4: Expand $|u|^2 |v|^2 - (u \cdot v)^2$

Compute:

$$|u|^2 |v|^2 = (u_x^2 + u_y^2)(v_x^2 + v_y^2) = u_x^2 v_x^2 + u_x^2 v_y^2 + u_y^2 v_x^2 + u_y^2 v_y^2$$

$$(u \cdot v)^2 = (u_x v_x + u_y v_y)^2 = u_x^2 v_x^2 + 2 u_x u_y v_x v_y + u_y^2 v_y^2$$

Subtract:

$$|u|^2 |v|^2 - (u \cdot v)^2 = (u_x^2 v_y^2 + u_y^2 v_x^2) - 2 u_x u_y v_x v_y = (u_x v_y - u_y v_x)^2$$

### Step 5: Take the square root

$$\text{Area} = \sqrt{(u_x v_y - u_y v_x)^2} = |u_x v_y - u_y v_x|$$

This is exactly the **determinant of the 2×2 matrix**:

$$\begin{vmatrix} u_x & v_x \\ u_y & v_y \end{vmatrix} = u_x v_y - u_y v_x$$

### Step 6: Sign of the determinant

- Positive determinant → $v$ is counterclockwise from $u$ (right-hand orientation in 2D)
- Negative determinant → $v$ is clockwise from $u$

Thus, the determinant encodes both area (magnitude) and orientation (sign). The formula Area = $|u_x v_y - u_y v_x|$ comes naturally from projecting $v$ perpendicular to $u$ and using base × height. It also explains why the determinant gives the signed area of the parallelogram spanned by two 2D vectors.

## Topics

[[Determinant]]
