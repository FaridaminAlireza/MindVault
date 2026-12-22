---
type: concept
level: 2-core
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_triangluar_linear_interpolation.py
part_of: "[[Linear interpolation on a triangle]]"
tags: [math/geometry-processing, level/2-core]
---
# Gradient in a triangle

Part 2 of [[Linear interpolation on a triangle]] · Map: [[Geometry processing (map)]]

> [!abstract] Overview *(added)*
> On a triangle mesh, a function is stored as values at the vertices and interpolated linearly inside each triangle, so its gradient is constant per triangle. That gradient is a weighted sum of the gradients of the three **hat (basis) functions**, one per vertex. This note shows why one function has one gradient while the three basis functions have three different gradients, and why a basis gradient has magnitude $1/h$ (one over the triangle's height). The full derivation is in [[Conformal maps and the gradient in a triangle]]; see also [[Barycentric linear interpolation on a triangle]].

## 1. Same function, same gradient

Suppose the vertex values are $u_i = 5$, $u_j = 2$, $u_k = 8$. These values define one function, $u$. Inside the triangle, $u$ is linear. Therefore, its gradient is constant.

| Location | Gradient of $u$ |
|---|---|
| Near edge $ij$ | $G$ |
| Near edge $jk$ | $G$ |
| Near edge $ki$ | $G$ |

$G$ represents the same gradient vector. The gradient does not change position within this triangle.

## 2. Different basis functions, different gradients

Each basis function has different vertex values:

| Basis function | Vertex values |
|---|---|
| $\varphi_i$ | $(1, 0, 0)$ |
| $\varphi_j$ | $(0, 1, 0)$ |
| $\varphi_k$ | $(0, 0, 1)$ |

Each basis function defines a different function. Their gradients are generally different.

- Gradient of $\varphi_i$: perpendicular to opposite edge $jk$.
- Gradient of $\varphi_j$: perpendicular to opposite edge $ki$.
- Gradient of $\varphi_k$: perpendicular to opposite edge $ij$.

Each function changes in a different direction. Therefore, their gradients are different.

## 3. How are these gradients connected?

The interpolated function combines the basis functions:

$$u = u_i\,\varphi_i + u_j\,\varphi_j + u_k\,\varphi_k$$

Its gradient combines their gradients:

$$\nabla u = u_i\,\nabla\varphi_i + u_j\,\nabla\varphi_j + u_k\,\nabla\varphi_k$$

The vertex values determine each contribution. The resulting gradient remains constant throughout the triangle.

## 4. Main takeaway

- Each basis function has its own gradient.
- Each basis-function gradient is constant.
- Their combination gives the gradient of $u$.
- The gradient of $u$ is also constant.
- These different gradients are not necessarily equal.

---

## Gradient magnitude 1/h

The expression $(1 - 0)/h$ is the rate of change between two extreme points.

1. At one edge, $\varphi_i = 0$.
2. At the opposite vertex, $\varphi_i = 1$.
3. The perpendicular distance between them is $h$.

Therefore:

$$\text{Rate of change} = \frac{1 - 0}{h} = \frac1h$$

**Why is this the gradient magnitude?** The gradient measures the local rate of change in the direction of steepest increase. Here, $\varphi_i$ is linear inside the triangle. Therefore, its rate of change is constant. Consequently, the rate between the two extreme points equals the local gradient magnitude:

$$|\nabla\varphi_i| = \frac1h$$

**The distinction:**

- **Rate of change:** change in function value divided by distance.
- **Gradient:** vector describing the direction and rate of steepest increase.
- **Gradient magnitude:** the size of that rate.

In this particular case, the gradient points perpendicular to the opposite edge.

← [[Barycentric linear interpolation on a triangle]]

## Topics

[[Gradient]] · [[Interpolation]]
