---
type: concept
level: 1-foundation
subject: Linear algebra
source: mathematical_concepts/linalg_dot_and_cross_products.py
tags: [math/linear-algebra, level/1-foundation]
---
# Dot and cross products

Map: [[Linear algebra (map)]] · Source: `mathematical_concepts/linalg_dot_and_cross_products.py`

![[dot_projection.png|560]]
*Figure: The dot product measures alignment: a·b equals the length of a's projection onto b times |b|; it is 0 when the vectors are perpendicular.*


*Vector Operations: Dot Product and Cross Product*

## 1. Vector Basics

A vector represents a quantity that has both magnitude and direction. Let:

$$A = [A_x, A_y, A_z], \qquad B = [B_x, B_y, B_z]$$

---

## 2. Dot Product (Scalar Product)

**Definition:** The dot product measures how much one vector extends in the direction of another.

$$A \cdot B = |A||B|\cos\theta$$

**Component Formula:**

$$A \cdot B = A_xB_x + A_yB_y + A_zB_z$$

**Example:** $A = [3, 4, 0]$, $B = [4, 0, 0]$

- $A \cdot B = 3\cdot4 + 4\cdot0 + 0\cdot0 = 12$
- $|A| = 5$, $|B| = 4$
- $\cos\theta = 12 / (5\cdot4) = 0.6$ → $\theta = 53.13°$

> **Geometrical Meaning:** The dot product represents the projection of $A$ on $B$.

### Proof of Dot Product Formula

From the Law of Cosines in a triangle formed by $A$, $B$, and $A-B$:

$$|A - B|^2 = |A|^2 + |B|^2 - 2|A||B|\cos\theta$$

**Or Alternative (algebraic) derivation using the dot product.** Start with the vector expression:

$$|A - B|^2 = (A - B) \cdot (A - B)$$

Expand the dot product (note that dot product is commutative):

$$|A - B|^2 = A \cdot A + B \cdot B - 2A \cdot B$$

Since the dot product of two vectors satisfies $A \cdot B = |A||B|\cos\theta$, we can substitute:

$$|A - B|^2 = |A|^2 + |B|^2 - 2|A||B|\cos\theta$$

Expanding the left-hand side using components:

$$
\begin{aligned}
|A - B|^2 &= (A_x - B_x)^2 + (A_y - B_y)^2 + (A_z - B_z)^2 \\
&= |A|^2 + |B|^2 - 2(A_xB_x + A_yB_y + A_zB_z)
\end{aligned}
$$

Comparing both expressions:

$$A_xB_x + A_yB_y + A_zB_z = |A||B|\cos\theta$$

> Hence, the component definition matches the geometric one.

### Applications of Dot Product

- Finding angle between two vectors
- Work $= F \cdot d$
- Projection of one vector onto another
- Lighting and shading in computer graphics

---

## 3. Cross Product (Vector Product)

**Definition:** The cross product produces a vector perpendicular to both $A$ and $B$.

$$A \times B = |A||B|\sin\theta\ \hat{n}$$

(where $\hat{n}$ is the unit vector perpendicular to both $A$ and $B$)

**Component Formula:**

$$A \times B = [(A_yB_z - A_zB_y),\ (A_zB_x - A_xB_z),\ (A_xB_y - A_yB_x)]$$

$$B \times A = -(A \times B)$$

**Example:** $A = [3, 4, 0]$, $B = [4, 0, 0]$

- $A \times B = [0, 0, -16]$
- $|A \times B| = 16 = |A||B|\sin\theta$ → $\sin\theta = 0.8$ → $\theta = 53.13°$

Direction is determined by the right-hand rule.

### Proof of Cross Product Formula

Let $A = (A_x, A_y, A_z)$ and $B = (B_x, B_y, B_z)$. Define unit vectors $i, j, k$. The determinant form is:

$$A \times B = \begin{vmatrix} i & j & k \\ A_x & A_y & A_z \\ B_x & B_y & B_z \end{vmatrix}$$

Expanding this determinant gives:

$$A \times B = (A_yB_z - A_zB_y)i - (A_xB_z - A_zB_x)j + (A_xB_y - A_yB_x)k$$

**Proof that the result is perpendicular to both A and B:**

$$(A \times B) \cdot A = 0 \quad \text{and} \quad (A \times B) \cdot B = 0$$

Substitute components:

$$(A \times B) \cdot A = (A_yB_z - A_zB_y)A_x - (A_xB_z - A_zB_x)A_y + (A_xB_y - A_yB_x)A_z = 0$$

Hence, $A \times B \perp A$ and $B$.

### Applications of Cross Product

- **Torque:** $\tau = r \times F$
- **Angular momentum:** $L = r \times p$
- Finding normal vector to a surface
- Computing area of a parallelogram: $|A \times B|$
- Determining rotation direction (right-hand rule)

---

## Explanation of |a| sin(θ) |b| = area of parallelogram

Consider two vectors (or sides of a triangle) with magnitudes $a$ and $b$, and the included angle between them being $\theta$.

The area ($A$) of the triangle formed by these two sides is given by:

$$A = \tfrac{1}{2}\, a\, b \sin\theta$$

Now, if we consider the parallelogram formed by the same two sides, its area is twice that of the triangle:

$$\text{Area of parallelogram} = 2A = a\, b \sin\theta$$

> Hence, the product $a \sin\theta\, b$ represents the area of the parallelogram formed by the two vectors — while $\tfrac12 ab\sin\theta$ represents the area of the triangle enclosed by them.

---

## Proof of the Cross Product Formula by Intuition

The cross product of two vectors $A$ and $B$, denoted $A \times B$, gives a new vector that:

- Is perpendicular (orthogonal) to both $A$ and $B$
- Has a magnitude equal to the area of the parallelogram formed by $A$ and $B$
- Has a direction determined by the right-hand rule

Think of placing both vectors tail-to-tail in 3D space. If you sweep your right hand's fingers from $A$ to $B$, your thumb points in the direction of $A \times B$.

The magnitude of this vector is:

$$|A \times B| = |A||B|\sin\theta$$

where $\theta$ is the angle between $A$ and $B$. This is because the area of the parallelogram formed by $A$ and $B$ equals base × height $= |A| \times (|B|\sin\theta)$.

> Thus, the cross product is a vector that encodes both the area and the orientation of the plane defined by $A$ and $B$.

### Magnitude Check

From geometry, the magnitude should be $|A \times B| = |A||B|\sin\theta$. To confirm, compute the squared magnitude using components:

$$|A \times B|^2 = (A_yB_z - A_zB_y)^2 + (A_zB_x - A_xB_z)^2 + (A_xB_y - A_yB_x)^2$$

It can be shown (after simplification) that:

$$
\begin{aligned}
|A \times B|^2 &= |A|^2|B|^2 - (A \cdot B)^2 \\
&= |A|^2|B|^2(1 - \cos^2\theta) \\
&= |A|^2|B|^2\sin^2\theta
\end{aligned}
$$

Hence:

$$|A \times B| = |A||B|\sin\theta$$

This confirms that both the magnitude and direction are correct.

---

## Intuition Behind the Determinant Form of the Cross Product

### 1. Background

Before the formal vector notation we use today, mathematicians and physicists (like Hamilton, Grassmann, and Gibbs in the 19th century) were exploring how to represent rotations, areas, and orientations in three-dimensional space using algebraic tools.

They already knew two fundamental geometric facts:

1. The dot product gives a scalar (magnitude-related measure of alignment).
2. The cross product should give a vector perpendicular to both inputs, with a magnitude representing area.

The challenge was: how to find a formula that computes such a perpendicular vector directly from the components of $A$ and $B$.

### The Geometric Requirement

Let vectors $A = (A_x, A_y, A_z)$, $B = (B_x, B_y, B_z)$. We want a vector $C = (C_x, C_y, C_z)$ such that:

- $C \perp A$ → $A \cdot C = 0$
- $C \perp B$ → $B \cdot C = 0$
- $|C| = |A||B|\sin\theta$

This means $C$ must be perpendicular to both $A$ and $B$ and lie along the line normal to the plane containing them.

### Why using the Determinant Form?

The determinant is a natural mathematical object that encodes orientation, area, and volume.

- **In 2D:** The determinant of two vectors gives the signed area of the parallelogram they form.
- **In 3D:** The determinant of three vectors gives the signed volume of the parallelepiped they form.

### Constructing the Cross Product from Projections

Consider the three coordinate planes:

- On the YZ-plane: the projected area has value $(A_yB_z - A_zB_y)$
- On the ZX-plane: the projected area has value $(A_zB_x - A_xB_z)$
- On the XY-plane: the projected area has value $(A_xB_y - A_yB_x)$

These are precisely the components of the cross product! (Each component is perpendicular to a coordinate plane (xy, yz, zx))

So, the vector

$$A \times B = (A_yB_z - A_zB_y,\ A_zB_x - A_xB_z,\ A_xB_y - A_yB_x)$$

collects all three projected, signed areas into a single vector.

### Expressing It Compactly — The Determinant Notation

$$A \times B = \begin{vmatrix} i & j & k \\ A_x & A_y & A_z \\ B_x & B_y & B_z \end{vmatrix}$$

---

## How the Cross Product Leads to Volume

### 1. Cross Product as Projected Areas

The cross product of two vectors $A$ and $B$ is:

$$A \times B = (A_yB_z - A_zB_y,\ A_zB_x - A_xB_z,\ A_xB_y - A_yB_x)$$

Each component corresponds to an area of the projection of the parallelogram onto a coordinate plane:

| Component | Value | Projected onto |
|---|---|---|
| $x$ | $A_yB_z - A_zB_y$ | $yz$-plane |
| $y$ | $A_zB_x - A_xB_z$ | $xz$-plane |
| $z$ | $A_xB_y - A_yB_x$ | $xy$-plane |

So geometrically, each component is a projected area of the parallelogram spanned by $A$ and $B$ onto the corresponding plane. The vector $A \times B$ itself points perpendicular to the parallelogram and has magnitude equal to the total area.

### 2. From Area to Volume: Scalar Triple Product

To get the volume of a parallelepiped defined by vectors $(A, B, C)$, we use the scalar triple product:

$$V = |A \cdot (B \times C)|$$

First, $B \times C$ gives a vector perpendicular to the base (spanned by $B$ and $C$) with magnitude equal to the base area. Then, dotting it with $A$ projects $A$ onto the perpendicular direction, effectively giving the height of the parallelepiped relative to that base. Multiplying the base area by this height gives the volume.

### 3. Connecting Projected Areas to Volume

If we expand $A \cdot (B \times C)$ in coordinates:

$$A \cdot (B \times C) = A_x(B_yC_z - B_zC_y) + A_y(B_zC_x - B_xC_z) + A_z(B_xC_y - B_yC_x)$$

- Notice that $(B_yC_z - B_zC_y)$, $(B_zC_x - B_xC_z)$, $(B_xC_y - B_yC_x)$ are exactly the projected areas of $B \times C$ onto the $yz$, $xz$, $xy$ planes.
- The dot product multiplies each projected area by the corresponding component of $A$, summing their contributions.
- This weighted sum gives the total volume of the parallelepiped.

## Topics

[[Cross product]] · [[Determinant]] · [[Dot product]] · [[Rotation]]
