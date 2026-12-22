---
type: concept
level: 1-foundation
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_plane_formula.py
tags: [math/geometry-processing, level/1-foundation]
---
# Plane formula

Map: [[Geometry processing (map)]] · Source: `mathematical_concepts/polygon_mesh_processing_plane_formula.py`

> [!abstract] Overview *(added)*
> A plane in 3D is the set of points $\mathbf{x}$ whose offset from a known point $\mathbf{p}$ is perpendicular to a normal vector $\mathbf{n}$:
>
> $$\mathbf{n} \cdot (\mathbf{x} - \mathbf{p}) = 0 \quad\Longleftrightarrow\quad ax + by + cz = d, \qquad \mathbf{n} = (a, b, c),\; d = \mathbf{n} \cdot \mathbf{p}$$
>
> The **tangent plane** to a surface $z = f(x, y)$ at $(x_0, y_0)$ is $z = f(x_0,y_0) + f_x(x_0,y_0)(x - x_0) + f_y(x_0,y_0)(y - y_0)$; for an implicit surface $F(x,y,z) = 0$ the normal is $\nabla F$. See the linked reference, [[Hyperplanes]] and [[Surface tangent]].

**Reference:** [CLP-4 Vector Calculus — 3.2 Tangent Planes (LibreTexts)](https://math.libretexts.org/Bookshelves/Calculus/CLP-4_Vector_Calculus_%28Feldman_Rechnitzer_and_Yeager%29/03%3A_Surface_Integrals/3.02%3A_Tangent_Planes?utm_source=chatgpt.com)
