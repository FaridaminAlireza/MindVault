---
type: concept
subject: Linear algebra
---
# Determinant of a 3x3 matrix

Index: [[Mathematics/Linear algebra/index|Linear algebra]]

*Determinant in 3D and Its Geometric Meaning*

![[det3_volume.png|460]]
*Figure: The 3×3 determinant as volume: the parallelepiped spanned by A, B and C has volume |det[A B C]| = |A · (B × C)| (5.63 here). The sign of the determinant tells whether A, B, C form a right-handed set; zero means the vectors lie in one plane.*

## Key idea

### 1. Setup: Three vectors in 3D

Let three vectors in 3D be:

$$A = (A_x, A_y, A_z), \quad B = (B_x, B_y, B_z), \quad C = (C_x, C_y, C_z)$$

We want the volume of the parallelepiped formed by these three vectors.

---

### 2. Volume of a parallelepiped

The geometric formula for volume: **Volume = base area × height**

- Take $B \times C$ as the base parallelogram (spanned by $B$ and $C$)
- Area of base = $|B \times C|$
- Height = projection of $A$ along the perpendicular to the base = $|A| \cos(\theta)$, where $\theta$ is the angle between $A$ and $B \times C$

So:

$$\text{Volume} = |A \cdot (B \times C)|$$

This is the **scalar triple product**, which gives a scalar.

- Positive value → right-handed orientation of $(A, B, C)$
- Negative value → left-handed orientation

---

### 3. Determinant as the Algebraic Tool

The scalar triple product can be written as a determinant:

$$A \cdot (B \times C) = \begin{vmatrix} A_x & A_y & A_z \\ B_x & B_y & B_z \\ C_x & C_y & C_z \end{vmatrix}$$

**Why?**

1. $B \times C$ = vector perpendicular to both $B$ and $C$, with components:
   $$B \times C = (B_y C_z - B_z C_y,\ B_z C_x - B_x C_z,\ B_x C_y - B_y C_x)$$
2. Dot:
   $$A \cdot (B \times C) = A_x(B_y C_z - B_z C_y) + A_y(B_z C_x - B_x C_z) + A_z(B_x C_y - B_y C_x)$$

- This is exactly the expansion of the 3×3 determinant along the first row
- Therefore, the determinant encodes volume and orientation

---

### 4. Geometric interpretation

- **Magnitude:** |determinant| = volume of parallelepiped spanned by $A, B, C$
- **Sign:** orientation (right-handed vs left-handed)
- **Zero determinant:** vectors are coplanar (linearly dependent) → volume = 0

This is analogous to 2D:

- 2×2 determinant = signed area of parallelogram
- 3×3 determinant = signed volume of parallelepiped

---

### 5. Generalization to $n$ dimensions

Let $n$ vectors in $n$-dimensional space: $v_1, v_2, \dots, v_n$. Form an $n \times n$ matrix where each row (or column) is a vector. Then:

- The determinant of this $n \times n$ matrix gives the signed $n$-dimensional hypervolume of the parallelepiped spanned by the vectors.
- Properties preserved:
  1. Zero determinant → vectors are linearly dependent
  2. Sign of determinant → orientation of the $n$-dimensional system
  3. Scaling a vector → scales volume linearly

**Example:**

| Dimension | Determinant |
|---|---|
| 2D ($n=2$) | signed area |
| 3D ($n=3$) | signed volume |
| 4D ($n=4$) | 4D hypervolume |

---

### 6. Connection to Cross Product

- In 3D, the cross product gives a vector perpendicular to two vectors with magnitude equal to the area of the base parallelogram.
- Dotting this with a third vector gives the volume → exactly the determinant.
- So, the determinant in 3D naturally combines the concepts of:
  - perpendicularity (via cross product)
  - area (base)
  - height projection (third vector)

---

### 7. Summary

- Determinants in 2D, 3D, and nD encode magnitude (area/volume) and orientation.
- 2D: 2×2 determinant → signed area of parallelogram
- 3D: 3×3 determinant → signed volume of parallelepiped
- nD: $n \times n$ determinant → signed hypervolume of $n$-dimensional parallelepiped
