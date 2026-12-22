---
type: concept
subject: Geometry processing
---
# Conformality condition

Index: [[Applied mathematics/Geometry processing/index|Geometry processing]]

*Understanding the conformality condition*

![[conformal_map.png|640]]
*Figure: A conformal map, w = z²: straight grid lines become curves, but wherever they cross they still meet at right angles. Locally the map is a rotation plus a uniform scaling by f′(z) = 2z, which is exactly what the Cauchy–Riemann equations require.*

## Key idea

### 1. The main idea

We have a map from a surface in 3D to a flat region in 2D.

- The original surface is called $S$.
- The flat region is called $\Omega$.
- Each point on $S$ gets coordinates $(u, v)$ in $\Omega$.
- The functions $u$ and $v$ describe these coordinates.

Compare two kinds of gradients:

1. Gradients of the map from $S$ to $\Omega$.
2. Gradients of the inverse map from $\Omega$ to $S$.

These gradients are related, but they describe different things.

### 2. What are iso-u and iso-v lines?

- An **iso-u line** contains points with the same $u$-value.
- An **iso-v line** contains points with the same $v$-value.

For example, imagine ordinary Cartesian coordinates. Iso-u lines are vertical lines. Iso-v lines are horizontal lines.

- [Drawing a line](https://images.openai.com/static-rsc-4/IzwI9kmAGlRZtJOOJuwTEl1E6X_iOnkBglQ34RMVqH35L-EQKds2ZUjQWuhWpzsNYmGd_9m2et_2HOw_KbgLlV1C3a0u50wvKbwRJucZFbFp0n7Vl4d_EFSNmd8nVEcy1wjS4OxTu_79vyZgH9DrdwuXNAa0Y_C9XVePG6Y2pAE?purpose=inline)
- [Contour](https://images.openai.com/static-rsc-4/edOyzLor7xWIwuVYDNdmzwOYtTCbwQcyOfGuegpRoA4dB-I2fL6ejthrBoqeFxOOwqI481GlOm5duWUCA9SJzTpZLLxFLNsofizjXGQvixzdL9WtKDDpGMmyJHHwt793WgrNWOwj6_QgwKW34srYSaCocBxEMWRw1XeZlARGdcs?purpose=inline)
- [Engineering Math | ShareTechnote](https://images.openai.com/static-rsc-4/XCQYwEZpJgip1ZofGxm6Tik3gG3awe0UdtgZ32l77eebu5v923IXT6_RM3gij28a_iKns60V6EvsguHGOUoz-hqKUMfIXtjNhdTIE0zHbK-dQZdNPH7scGzT3Xm4YKWwEdvLoyNlHnK8Ah3GDjsTZSO9QWMeEX_YavUALBQizgE?purpose=inline)

The same idea applies to coordinates on a surface. An iso-u line follows the surface while keeping $u$ constant. An iso-v line follows the surface while keeping $v$ constant.

### 3. Why is the gradient perpendicular to iso-lines?

Consider the function $u$. Along an iso-u line, the value of $u$ does not change. Therefore, moving along that line produces zero change in $u$. The gradient points in the direction of the greatest increase in $u$. Consequently, the gradient is perpendicular to the iso-u line. Similarly:

- $\nabla u$ is perpendicular to iso-u lines.
- $\nabla v$ is perpendicular to iso-v lines.

This is a general property of gradients, not just conformal maps.

### 4. Compare gradients associated with opposite directions of the mapping

**Case A: Mapping the surface to the plane.** We start on the surface $S$ and map it to $\Omega$. The functions $u$ and $v$ describe the planar coordinates. Their gradients on the surface, $\nabla u$ and $\nabla v$, point perpendicular to their respective iso-lines.

**Case B: Mapping the plane back to the surface.** Now consider the inverse map, from $\Omega$ to $S$. The derivatives of this inverse map describe how planar coordinate directions stretch and turn as they are transferred to the surface. These are not the same gradient vectors as in Case A.

The corresponding directions are related differently: a coordinate direction can be tangent to an iso-line, whereas the gradient of the coordinate function is perpendicular to it.

> **Important:** The gradient of a coordinate function is not itself the tangent direction of its iso-line.

### 5. Why the inverse norm?

The gradient norm is the inverse of the corresponding norm computed earlier. The reason is that a map and its inverse undo each other's stretching. Imagine a direction that is stretched by a factor of 3. The inverse map compresses that direction by a factor of 1/3. More generally:

- Forward map: stretching factor $s$.
- Inverse map: stretching factor $1/s$.

For a conformal map, the stretching is locally equal in every direction. The inverse map is also conformal because it preserves the same angles.

> The inverse map is conformal because angle preservation works in both directions. The gradient equation ($\nabla v = n \times \nabla u$) expresses the local orthogonality and equal scaling of the inverse coordinates, using the surface normal to define the 90-degree rotation.

### 6. Understanding the equation ∇v = n × ∇u

$$\nabla v = n \times \nabla u$$

Here:

- $\nabla u$ is the gradient of $u$.
- $\nabla v$ is the gradient of $v$.
- $n$ is the unit normal to the surface.
- $\times$ means the cross product.

The equation says that $\nabla v$ is obtained by rotating $\nabla u$ by 90 degrees in the tangent plane, with the rotation direction determined by $n$.

- [Home](https://images.openai.com/static-rsc-4/wQU8O4YI4kIsT3o5rFFLcftR-11cS9O_y709Q3t_15I4SIhD31SmPkBlNzBS0OnRaxP359kSJqTx0XW46FAdplQ1THCX5tJlMRAXL2DMVC5KSopELp9Ga6HdrxZK2s_SVbvyQLvpdxcdXrA4hUeVm0xnMGWsLEklLKNRmw0LCmk?purpose=inline)
- [3D Shape Modeling for Cell Nuclear Morphological Analysis and Classification | Scientific Reports](https://images.openai.com/static-rsc-4/y0jbF0NnRu_kZ9ZeZidI8gwxOZteCWI0p-a4triwiN1Q8a_Bs409dd_Dq3JEAmw1jQJ9kaokjOh_Zo-UDdVZKjybit7WZAvggZdwBYerzbEYzx4XbmqDcnARV2MxHvlv8maZglgEZucSzTuzyARjvJT4VPfwArEEbsHpamXoZ7k?purpose=inline)
- [Understanding the Jacobian Matrix](https://images.openai.com/static-rsc-4/TiAMtfxjtnoOYa_O1pk6jD5El18-f5giELu2rM4Fe77YQ1BwCdO4-jZ2Sjuzr_Bw7GnmDU8HaQKZjjAgPd_9RUZogpDbO1DRNJDVKoROllsDxzW5EfImchKNfx4ohFkx9q4lFOpSzmAaDBOYEz6lPygY9fJvS0iYnkqh1GM8fC8?purpose=inline)

**Why does the cross product produce a 90-degree rotation?** The gradient $\nabla u$ lies in the tangent plane. The normal vector $n$ is perpendicular to that plane. Taking their cross product gives a vector that:

1. Lies in the tangent plane.
2. Is perpendicular to $\nabla u$.
3. Has the same length as $\nabla u$, because $n$ is a unit vector.

Therefore, the equation guarantees that the two gradients are perpendicular and have equal magnitudes. In other words:

- $\nabla u$ and $\nabla v$ are perpendicular.
- Their lengths are equal.
- Their directions are related by a 90-degree rotation.

These are the local geometric conditions for conformality, assuming the gradients are nonzero and the orientation is consistent.

### 7. Why is this conformality?

A conformal map preserves angles locally. For the coordinate directions, this means that the two coordinate directions remain perpendicular. The equal gradient magnitudes also ensure that the coordinate directions have consistent local scaling.

The equation combines these properties into one compact condition: $\nabla v = n \times \nabla u$. The chosen sign corresponds to a particular surface orientation. Reversing the orientation changes the sign.

So if you know $\nabla u$ at a point, you can calculate $\nabla v$ at that same point using $\nabla v = n \times \nabla u$. Here, $n$ is the surface's unit normal at that point. So, if you know:

- $\nabla u$ at $(x_1, y_1)$
- The unit normal $n$ at that point

you can calculate $\nabla v$ at that same point.

---

Therefore:

- The two gradient vectors meet at 90 degrees.
- They have equal magnitudes.
- The coordinate directions form an orthogonal, equally scaled coordinate system.

These are the key local geometric properties associated with conformal coordinates.

### 8. Final summary

> The central idea is that the equation describes two coordinate gradients that are perpendicular, equally scaled, and consistently oriented on the surface.

### Review of definitions

1. **Iso-u line:** A line where $u$ stays constant. Example: $x + 2y = 5$, so $u = 5$.
2. **Gradient:** The direction in which $u$ increases most rapidly. Example: For $u(x,y) = x + 2y$, gradient = $(1, 2)$.
3. **Direction vector:** A vector describing movement along a line. Example: From $(1, 2)$ to $(3, 1)$, the movement is $(2, -1)$. Both points satisfy $x + 2y = 5$.
4. **Perpendicularity:** The gradient is perpendicular to the iso-u line because moving along it produces zero change in $u$. Example: Gradient $(1, 2)$ and direction vector $(2, -1)$ have dot product $(2) + 2(-1) = 0$. Therefore, they are perpendicular.
