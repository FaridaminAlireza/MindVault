---
type: concept
level: 3-advanced
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_surface_curvature.py
tags: [math/geometry-processing, level/3-advanced]
---
# Surface curvature

Map: [[Geometry processing (map)]] · Source: `mathematical_concepts/polygon_mesh_processing_surface_curvature.py`


*Surface curvature, normal curvature, and the second fundamental form*

## 1. The basic idea: what is surface curvature?

For a curve, curvature measures how quickly its direction changes as we move along it. For example:

- A straight line has curvature 0.
- A circle of radius $R$ has curvature $1/R$.
- A small-radius circle bends more sharply than a large-radius circle.

For a surface, the idea is similar, but there is an additional difficulty: a surface has many possible directions in which we can move. Imagine standing at a point on a curved surface. You could walk forward, sideways, or diagonally. The surface may bend differently in each direction.

Therefore, to understand the curvature of a surface at a point, we first study the curvature of curves that lie on the surface. This leads to the concept of **NORMAL CURVATURE**.

## 2. Describing a surface mathematically

Let a surface be represented by a parametrization:

$$x(u,v) = \big(x(u,v),\ y(u,v),\ z(u,v)\big)$$

Here: $u$ and $v$ are parameters; $x(u,v)$ gives the 3D position of a point on the surface. For example, changing $u$ while keeping $v$ fixed traces a curve on the surface.

The first partial derivatives are:

$$x_u = \frac{\partial x}{\partial u}, \qquad x_v = \frac{\partial x}{\partial v}$$

These are tangent vectors to the surface. At a particular point $p$, $x_u$ and $x_v$ span the tangent plane, provided they are linearly independent. The cross product gives a vector perpendicular to the tangent plane: $x_u \times x_v$. We normalize it to obtain the unit surface normal:

$$n = \frac{x_u \times x_v}{\|x_u \times x_v\|}$$

The vector $n$ is important because normal curvature measures how much a surface bends in a particular tangent direction, relative to this normal.

## 3. What is normal curvature?

At a point $p$ on a surface, choose a unit tangent direction $t$. Imagine intersecting the surface with a plane that contains:

- The tangent direction $t$, where the tangent vector $t$ is a linear combination of $x_u$ and $x_v$: $t = a\,x_u + b\,x_v$
- The surface normal $n$.

This plane cuts the surface along a curve. The curvature of this curve at $p$, with a sign determined by the chosen normal, is called the **NORMAL CURVATURE** in direction $t$. We denote it by $k_n(t)$.

**Why do we need the normal direction?** Because the surface bends in 3D space. The change in the curve's direction has a component that points toward or away from the surface normal. The normal curvature captures this bending.

Different tangent directions can produce different normal curvatures. For example:

- On a sphere, every tangent direction has the same normal curvature magnitude.
- On a cylinder, the circumferential direction bends, while the direction along the cylinder's axis is straight.
- On a saddle surface, some directions bend upward and others downward, relative to a chosen normal.

**Example:** At a point on the cylinder, consider two directions.

- **Direction A: around the cylinder.** The intersection curve is a circle of radius $R$. Its curvature magnitude is $1/R$. With the outward surface normal, its signed normal curvature is $-1/R$ under our convention.
- **Direction B: along the cylinder's axis.** The intersection curve is a straight line. Its curvature is zero, so its normal curvature is also zero.

Thus, at the same point on the same surface, different directions produce different normal curvatures.

> **Important distinction:** Normal curvature is not the same as the full curvature of every possible curve drawn on the surface. A curve can also bend within the tangent plane. Normal curvature measures only the surface-normal component of its curvature vector.

## 4. Deriving normal curvature step by step

We will derive a formula for normal curvature using a surface parametrization.

**Step 1: Define a curve on the surface.** Let a curve on the surface be described by

$$c(s) = x(u(s), v(s))$$

Here $s$ is the curve's parameter. We can choose $s$ to be arc length, which means the curve's speed is 1.

**Step 2: Differentiate the curve.** Using the chain rule:

$$c'(s) = x_u\frac{du}{ds} + x_v\frac{dv}{ds}$$

Define $a = du/ds$, $b = dv/ds$. Then $c' = a\,x_u + b\,x_v$. This is the tangent vector to the curve. Because $s$ is arc length, $\|c'\| = 1$. So $c'$ is a unit tangent vector. We denote it by $t$.

**Step 3: Differentiate again.** Differentiate $c' = x_u\,u' + x_v\,v'$ with respect to $s$. Using the product rule and chain rule:

$$c'' = x_{uu}(u')^2 + 2x_{uv}\,u'v' + x_{vv}(v')^2 + x_u\,u'' + x_v\,v''$$

Equivalently, using $a$ and $b$:

$$c'' = x_{uu}\,a^2 + 2x_{uv}\,ab + x_{vv}\,b^2 + x_u\,u'' + x_v\,v''$$

The first three terms involve second derivatives of the surface. The last two involve changes in the parameters' velocities along the curve.

**Step 4: Relate the curve's curvature to its second derivative.** Because $s$ is arc length, the curvature vector of the curve is $c''(s)$. Its magnitude is the curve's curvature: $k = \|c''\|$. The signed component of this vector along the surface normal is:

$$k_n = c''\cdot n$$

Here the dot product extracts the component in the normal direction.

**Step 5: Take the dot product with n.** Substitute the expression for $c''$ into $k_n = n\cdot c''$. Distribute the dot product:

$$k_n = (n\cdot x_{uu})a^2 + 2(n\cdot x_{uv})ab + (n\cdot x_{vv})b^2 + (n\cdot x_u)u'' + (n\cdot x_v)v''$$

But $x_u$ and $x_v$ are tangent to the surface, whereas $n$ is perpendicular to the tangent plane. Therefore $n\cdot x_u = 0$, $n\cdot x_v = 0$. The last two terms vanish. We obtain:

$$k_n = (n\cdot x_{uu})a^2 + 2(n\cdot x_{uv})ab + (n\cdot x_{vv})b^2$$

This is the fundamental formula for normal curvature.

## 5. What is the second fundamental form?

Look at the three coefficients in the formula we just derived: $n\cdot x_{uu}$, $n\cdot x_{uv}$, $n\cdot x_{vv}$. We give them special names:

$$e = n\cdot x_{uu}, \qquad f = n\cdot x_{uv}, \qquad g = n\cdot x_{vv}$$

These are the coefficients of the **SECOND FUNDAMENTAL FORM**. The second fundamental form is written as:

$$\mathrm{II} = e\,du^2 + 2f\,du\,dv + g\,dv^2$$

For a tangent direction with parameter components $a$ and $b$, we evaluate it as:

$$\mathrm{II}(t,t) = e\,a^2 + 2f\,ab + g\,b^2$$

Therefore, the normal curvature formula becomes $k_n = \mathrm{II}(t,t)$, provided $t$ is a unit tangent vector and $a = du/ds$, $b = dv/ds$.

More generally, for a tangent vector that is not a unit vector, we must divide by its squared length:

$$k_n(t) = \frac{\mathrm{II}(t,t)}{\mathrm{I}(t,t)}$$

where I is the first fundamental form. The first fundamental form measures squared tangent length:

$$\mathrm{I}(t,t) = \|a\,x_u + b\,x_v\|^2$$

Expanding the squared norm gives:

$$\mathrm{I}(t,t) = E\,a^2 + 2F\,ab + G\,b^2$$

where $E = x_u\cdot x_u$, $F = x_u\cdot x_v$, $G = x_v\cdot x_v$. Thus the general formula is:

$$k_n(t) = \frac{e\,a^2 + 2f\,ab + g\,b^2}{E\,a^2 + 2F\,ab + G\,b^2}$$

This formula is valid for any nonzero tangent direction, with the sign convention determined by $n$.

## 6. Why do second derivatives appear in the second fundamental form?

The first derivatives $x_u$ and $x_v$ describe the tangent plane and how the surface changes locally. The second derivatives describe how those tangent vectors change as we move across the surface. For example, $x_{uu} = \partial^2x/\partial u^2$ describes how $x_u$ changes when $u$ changes.

But $x_{uu}$ is not necessarily perpendicular to the surface. It may contain both tangent and normal components. Taking the dot product with $n$ extracts only its normal component: $e = n\cdot x_{uu}$. Similarly: $f = n\cdot x_{uv}$, $g = n\cdot x_{vv}$.

These coefficients capture how the surface's tangent directions change in the normal direction. That is why the second fundamental form describes bending, while the first fundamental form describes lengths and angles.

## 7. How does the second fundamental form relate to surface curvature?

A surface does not have just one curvature at a point. Its normal curvature depends on the chosen tangent direction. However, two special directions give the maximum and minimum normal curvatures. These are called **PRINCIPAL DIRECTIONS**. The corresponding curvatures are called **PRINCIPAL CURVATURES**: $k_1$ and $k_2$.

They are the largest and smallest signed normal curvatures, respectively, when the surface normal and sign convention are fixed. At a regular surface point, the principal directions are perpendicular in the tangent plane. The two principal curvatures summarize the local bending of the surface.

For a sphere of radius $R$, with outward normal and the convention used above: $k_1 = -1/R$, $k_2 = -1/R$. The negative sign occurs because the sphere's curvature vector points inward, opposite to its outward normal.

> Some textbooks define the shape operator with the opposite sign, producing positive principal curvatures for an outward-oriented sphere. Always check the convention being used.

## 8. Gaussian curvature and mean curvature

Two important quantities summarize the principal curvatures.

**A. Gaussian curvature**

$$K = k_1k_2$$

It is the product of the principal curvatures.

- $K > 0$: both principal curvatures have the same sign, as on a sphere.
- $K < 0$: the principal curvatures have opposite signs, as on a saddle.
- $K = 0$: at least one principal curvature is zero, as on a cylinder.

**B. Mean curvature**

$$H = \frac{k_1 + k_2}{2}$$

Mean curvature measures the average of the two principal curvatures. A minimal surface has $H = 0$. This does not necessarily mean the surface is flat. A saddle can have equal and opposite principal curvatures, giving zero mean curvature.

The principal curvatures can be calculated from the coefficients of the fundamental forms:

$$K = \frac{eg - f^2}{EG - F^2}, \qquad H = \frac{eG - 2fF + gE}{2(EG - F^2)}$$

These formulas assume the same normal-curvature sign convention used above.

## 9. The complete logical connection

The concepts fit together in this order:

1. Parametrize the surface using $x(u,v)$.
2. Calculate the tangent vectors $x_u$ and $x_v$.
3. Calculate the unit normal $n$.
4. Choose a tangent direction $t$.
5. Follow a curve on the surface in that direction.
6. Differentiate the curve twice to obtain its curvature vector $c''$.
7. Project $c''$ onto the surface normal using $c''\cdot n$.
8. The result is the normal curvature $k_n$.
9. Expanding this expression produces the coefficients $e$, $f$, and $g$.
10. Those coefficients define the second fundamental form II.
11. Evaluating II relative to the first fundamental form I gives the normal curvature in any direction.
12. Finding the extreme normal curvatures gives the principal curvatures $k_1$ and $k_2$.
13. Their product gives Gaussian curvature $K$, and their average gives mean curvature $H$.

> **In one sentence:** The first fundamental form tells us how to measure directions on a surface, while the second fundamental form tells us how the surface bends in those directions.

## Topics

[[Arc length (topic)]] · [[Chain rule]] · [[Curvature]] · [[Derivative]] · [[Dot product]] · [[Fundamental forms]] · [[Normal distribution (topic)]] · [[Parametric curves and surfaces]] · [[Span and rank (topic)]]
