---
type: concept
subject: Geometry processing
---
# Linear interpolation on a triangle

Index: [[Applied mathematics/Geometry processing/index|Geometry processing]]

## Key idea

### Barycentric linear interpolation on a triangle

![[barycentric.png|560]]
*Figure: Barycentric coordinates of P: each weight is the area of the sub-triangle opposite that vertex divided by the whole area (blue for A, red for B, green for C); they sum to 1 and interpolate any vertex value linearly: f(P) = λ_A f(A) + λ_B f(B) + λ_C f(C).*

> [!warning] ⁂ !
> Section 10 says $\nabla\varphi_i = (0, 1/3)$ (correct, since $\varphi_i = y/3$), but the matrix example gives $(0, -1/3)$: with $i = (0,3)$, $j = (0,0)$, $k = (4,0)$ the vertices are clockwise, so $2A$ from the formula is $-12$. The matrix formula needs counter-clockwise vertex order (or the signed area).

*Triangle linear interpolation: basis functions and gradients*

#### 1. What are we trying to calculate?

A triangle has three vertices: $i$, $j$, and $k$. Each vertex may have a known value. For example, these values might be temperatures. We want to estimate the value anywhere inside the triangle, not only at its vertices. Linear interpolation provides this estimate.

#### 2. Why define basis functions?

We define one basis function for each vertex.

- $\varphi_i$ represents the contribution associated with vertex $i$.
- $\varphi_j$ represents the contribution associated with vertex $j$.
- $\varphi_k$ represents the contribution associated with vertex $k$.

Each basis function has a special property:

| At vertex | $\varphi_i$ | $\varphi_j$ | $\varphi_k$ |
|---|---|---|---|
| $i$ | 1 | 0 | 0 |
| $j$ | 0 | 1 | 0 |
| $k$ | 0 | 0 | 1 |

These properties let us reconstruct values inside the triangle from the values at its vertices. For example, suppose the vertex values are: value at $i$ = 10, value at $j$ = 20, value at $k$ = 30. The interpolated value is:

$$f(x,y) = 10\,\varphi_i + 20\,\varphi_j + 30\,\varphi_k$$

At vertex $i$, the basis functions are 1, 0, and 0. So the formula returns 10, as required. At interior points, the three basis functions determine how much each vertex contributes. For linear interpolation inside a triangle:

$$\varphi_i + \varphi_j + \varphi_k = 1$$

#### 3. What does one basis function mean?

Focus on $\varphi_i$, the basis function for vertex $i$.

- At vertex $i$: $\varphi_i = 1$
- At vertices $j$ and $k$: $\varphi_i = 0$
- Along the opposite edge $jk$: $\varphi_i = 0$ everywhere on that edge
- Moving from edge $jk$ toward vertex $i$: $\varphi_i$ increases from 0 to 1

Because the function is linear, the increase is uniform in the perpendicular direction.

#### 4. What are level lines?

A level line connects points where a function has the same value. For $\varphi_i$, examples include $\varphi_i = 0$, $\varphi_i = 0.5$, $\varphi_i = 0.8$.

- The line where $\varphi_i = 0$ is the opposite edge $jk$.
- The line where $\varphi_i = 0.5$ lies halfway between edge $jk$ and vertex $i$, measured perpendicularly.
- The line where $\varphi_i = 0.8$ lies closer to vertex $i$.

These are imaginary lines used to understand how the function changes. They are not extra edges in the triangle mesh. For a linear basis function, its level lines are parallel to the opposite edge $jk$.

#### 5. Why is the gradient perpendicular to level lines?

Along a level line, the function value stays constant. Across the level lines, the function value changes. The gradient points in the direction of the greatest increase in the function. Therefore, the gradient is perpendicular to the level lines.

Since the level lines of $\varphi_i$ are parallel to edge $jk$, $\nabla\varphi_i$ is perpendicular to $jk$. The same reasoning applies to all three vertices:

- $\nabla\varphi_i$ is perpendicular to edge $jk$
- $\nabla\varphi_j$ is perpendicular to edge $ik$
- $\nabla\varphi_k$ is perpendicular to edge $ij$

#### 6. The gradient vector for φᵢ

The formula is:

$$\nabla\varphi_i = \frac{1}{2A_T}\,(Y_j - Y_k,\ X_k - X_j)$$

Here: $A_T$ is the triangle's area; $X_j, Y_j$ are the coordinates of vertex $j$; $X_k, Y_k$ are the coordinates of vertex $k$.

The vector in the numerator is $v = (Y_j - Y_k,\ X_k - X_j)$. This vector is perpendicular to edge $jk$. Why? The edge vector from $k$ to $j$ is $e = (X_j - X_k,\ Y_j - Y_k)$. The dot product of $e$ and $v$ is zero:

$$(X_j - X_k)(Y_j - Y_k) + (Y_j - Y_k)(X_k - X_j) = 0$$

The two terms cancel, so the vectors are perpendicular.

#### 7. The numerator's length is the opposite edge length

The magnitude of $v$ is:

$$|v| = \sqrt{(Y_j - Y_k)^2 + (X_k - X_j)^2}$$

This is exactly the length of edge $jk$. Call that edge length $b$. So the numerator vector has two useful properties:

- Its direction is perpendicular to edge $jk$.
- Its length is the length $b$ of edge $jk$.

So to get the unitless gradient, we need to: (1) divide $(Y_j - Y_k,\ X_k - X_j)$ by $b$; (2) divide by $h$.

#### 8. Find the gradient magnitude

Let $h$ be the perpendicular height from vertex $i$ to the opposite edge $jk$. The basis function changes from 0 to 1 over this perpendicular distance $h$. So its rate of change is:

$$\frac{\text{change in } \varphi_i}{\text{distance}} = \frac{1 - 0}{h}$$

Therefore: $|\nabla\varphi_i| = 1/h$. The gradient magnitude equals 1/height.

The triangle area formula is $A_T = \tfrac12 bh$. Multiply by 2: $2A_T = bh$. Rearrange: $h = 2A_T/b$. Take the reciprocal: $1/h = b/(2A_T)$. Therefore:

$$|\nabla\varphi_i| = \frac{b}{2A_T} = \frac1h$$

This explains why twice the area appears in the denominator of the gradient formula.

Since $b$ is the length of $(Y_j - Y_k,\ X_k - X_j)$, we also need to divide by $b$ to make a unit normal. Therefore $b$ in $b/(2A_T)$ will be cancelled out, and we get the denominator $1/(2A_T)$.

#### 10. A numerical example

Suppose the triangle has vertices $j = (0,0)$, $k = (4,0)$, $i = (0,3)$.

- The opposite edge $jk$ is horizontal. Its length is $b = 4$.
- The perpendicular height is $h = 3$.
- The area is $A_T = \tfrac12(4)(3) = 6$. Therefore $2A_T = 12$.

The basis function $\varphi_i$ changes from 0 to 1 over a perpendicular distance of 3. So its gradient magnitude is $|\nabla\varphi_i| = 1/3$. Using the edge-length formula gives the same result:

$$|\nabla\varphi_i| = \frac{b}{2A_T} = \frac{4}{12} = \frac13$$

For this particular triangle, the gradient points straight upward, so: $\nabla\varphi_i = (0, 1/3)$.

#### 11. Where the matrix comes from

Each basis-function gradient is calculated from the coordinates of the opposite edge.

| Vertex | Opposite edge | Gradient |
|---|---|---|
| $i$ | $jk$ | $\nabla\varphi_i = \frac{1}{2A_T}(Y_j - Y_k,\ X_k - X_j)$ |
| $j$ | $ik$ | $\nabla\varphi_j = \frac{1}{2A_T}(Y_k - Y_i,\ X_i - X_k)$ |
| $k$ | $ij$ | $\nabla\varphi_k = \frac{1}{2A_T}(Y_i - Y_j,\ X_j - X_i)$ |

The exact row/column arrangement depends on the convention used for the gradient matrix. The geometric pattern remains the same:

- Use the opposite edge's coordinate differences.
- Rotate those differences to get a perpendicular vector.
- Divide by twice the triangle's area.

The gradient matrix encodes these directions and magnitudes using the triangle's coordinates:

$$\nabla u = \frac{1}{2A}\begin{bmatrix} Y_j - Y_k & Y_k - Y_i & Y_i - Y_j \\ X_k - X_j & X_i - X_k & X_j - X_i \end{bmatrix}\begin{bmatrix} u_i \\ u_j \\ u_k \end{bmatrix}$$

**Example.** Consider $i = (0, 3)$, $j = (0, 0)$, $k = (4, 0)$. The triangle's area is 6. Therefore, $2A = 12$. Suppose the vertex values are $u_i = 1$, $u_j = 0$, $u_k = 0$.

$$\nabla u = \frac{1}{12}\begin{bmatrix} 0 - 0 & 0 - 3 & 3 - 0 \\ 0 - 4 & 0 - 0 & 0 - 0 \end{bmatrix}\begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}$$

Only the first column contributes, because $u_i = 1$ and the others are zero. Therefore:

$$\nabla u = \frac{1}{12}\begin{bmatrix} 0 \\ -4 \end{bmatrix} = \begin{bmatrix} 0 \\ -1/3 \end{bmatrix}$$

**Geometric meaning:**

- The gradient points downward.
- It is perpendicular to edge $jk$.
- Its magnitude is 1/3.
- The function changes by 1 over height 3.

We chose these values ($u_i = 1$, $u_j = 0$, $u_k = 0$) to isolate the contribution of vertex $i$ and understand its gradient.

> **Important:** These values are not mandatory. They are a convenient choice for studying one basis function at a time. To get the gradient at a point inside the triangle, we use the values at all three vertices.

> **Important:** For a linear function over a triangle, the gradient is constant everywhere inside that triangle. So we do not need to specify an interior point to calculate it. The matrix calculates the gradient throughout the triangle, using the three vertex values.

#### 13. An example of interpolation

The formula:

$$u(x,y) = u_i\,\varphi_i(x,y) + u_j\,\varphi_j(x,y) + u_k\,\varphi_k(x,y)$$

Here: $u_i, u_j, u_k$ are the known vertex values; $\varphi_i, \varphi_j, \varphi_k$ are the basis functions; $x, y$ are the coordinates of the point. Each basis function determines how much its vertex contributes to the interpolated value.

**Example.** Use our triangle: $i = (0, 3)$ with $u_i = 5$; $j = (0, 0)$ with $u_j = 2$; $k = (4, 0)$ with $u_k = 8$. We want the value at point $P = (1, 1)$. The basis functions are:

$$\varphi_i(x,y) = \frac{y}{3}, \qquad \varphi_k(x,y) = \frac{x}{4}, \qquad \varphi_j(x,y) = 1 - \frac{y}{3} - \frac{x}{4}$$

At $P = (1, 1)$: $\varphi_i = 1/3$, $\varphi_k = 1/4$, $\varphi_j = 1 - 1/3 - 1/4 = 5/12$. The weights add up to 1: $1/3 + 1/4 + 5/12 = 1$.

Calculate the interpolated value:

$$u(P) = 5\cdot\tfrac13 + 2\cdot\tfrac{5}{12} + 8\cdot\tfrac14 = \tfrac53 + \tfrac56 + 2 = 4.5$$

Therefore: $u(1,1) = 4.5$.

**The intuition:** The point receives contributions from all three vertices.

- Vertex $i$ contributes $5 \times 1/3$.
- Vertex $j$ contributes $2 \times 5/12$.
- Vertex $k$ contributes $8 \times 1/4$.

We add these contributions to estimate the value at point $P$.

> **Remember:** The gradient tells us how the value changes. Interpolation tells us the value at a point.

### Gradient in a triangle

> [!abstract] ⁂
> On a triangle mesh, a function is stored as values at the vertices and interpolated linearly inside each triangle, so its gradient is constant per triangle. That gradient is a weighted sum of the gradients of the three **hat (basis) functions**, one per vertex. This note shows why one function has one gradient while the three basis functions have three different gradients, and why a basis gradient has magnitude $1/h$ (one over the triangle's height). The full derivation is in [[Conformal maps#Conformal maps and the gradient in a triangle|Conformal maps and the gradient in a triangle]]; see also [[Linear interpolation on a triangle#Barycentric linear interpolation on a triangle|Barycentric linear interpolation on a triangle]].

#### 1. Same function, same gradient

Suppose the vertex values are $u_i = 5$, $u_j = 2$, $u_k = 8$. These values define one function, $u$. Inside the triangle, $u$ is linear. Therefore, its gradient is constant.

| Location | Gradient of $u$ |
|---|---|
| Near edge $ij$ | $G$ |
| Near edge $jk$ | $G$ |
| Near edge $ki$ | $G$ |

$G$ represents the same gradient vector. The gradient does not change position within this triangle.

#### 2. Different basis functions, different gradients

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

#### 3. How are these gradients connected?

The interpolated function combines the basis functions:

$$u = u_i\,\varphi_i + u_j\,\varphi_j + u_k\,\varphi_k$$

Its gradient combines their gradients:

$$\nabla u = u_i\,\nabla\varphi_i + u_j\,\nabla\varphi_j + u_k\,\nabla\varphi_k$$

The vertex values determine each contribution. The resulting gradient remains constant throughout the triangle.

#### 4. Main takeaway

- Each basis function has its own gradient.
- Each basis-function gradient is constant.
- Their combination gives the gradient of $u$.
- The gradient of $u$ is also constant.
- These different gradients are not necessarily equal.

---

#### Gradient magnitude 1/h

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
