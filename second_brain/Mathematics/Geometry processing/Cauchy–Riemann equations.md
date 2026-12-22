---
type: concept
level: 2-core
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_cauchy_riemann.py
tags: [math/geometry-processing, level/2-core]
---
# Cauchy–Riemann equations

Map: [[Geometry processing (map)]] · Source: `mathematical_concepts/polygon_mesh_processing_cauchy_riemann.py`


*Study notes: the Cauchy–Riemann equations*

## 1. What are these equations?

The Cauchy–Riemann equations are two mathematical conditions. They connect the partial derivatives of two functions. They are used when studying complex-valued functions. Under suitable conditions, they help establish conformality.

## 2. Where do u and v come from?

Write a complex function as:

$$f(z) = u(x, y) + i\,v(x, y)$$

Here:

- $u$ is the output's real part.
- $v$ is the output's imaginary part.
- $z = x + iy$.
- $i$ is the imaginary unit, with $i^2 = -1$.

Geometrically, $u$ and $v$ are output coordinates. So the function maps $(x, y)$ to $(u, v)$.

## 3. What do the subscripts mean?

The notation $u_x$ means the partial derivative of $u$. It measures how $u$ changes when $x$ changes. While calculating it, we hold $y$ constant. Similarly:

- $u_y$ measures change in $u$ with respect to $y$.
- $v_x$ measures change in $v$ with respect to $x$.
- $v_y$ measures change in $v$ with respect to $y$.

## 4. The two Cauchy–Riemann equations

$$u_x = v_y, \qquad u_y = -v_x$$

The first equation says these derivatives are equal. The second says these derivatives have opposite signs. These are relationships between four partial derivatives. They are not four separate equations.

## 5. Example: f(z) = z²

Start with $z = x + iy$. Square both sides:

$$f(z) = (x + iy)^2 = x^2 - y^2 + i(2xy)$$

Compare this with $f(z) = u(x, y) + i\,v(x, y)$. Therefore:

$$u(x, y) = x^2 - y^2, \qquad v(x, y) = 2xy$$

## 6. Calculate the partial derivatives

| For $u = x^2 - y^2$ | For $v = 2xy$ |
|---|---|
| $u_x = 2x$ | $v_x = 2y$ |
| $u_y = -2y$ | $v_y = 2x$ |

Remember: hold the other variable constant.

## 7. Check the equations

- **First equation:** $u_x = v_y$. Substitute the derivatives: $2x = 2x$. This is true.
- **Second equation:** $u_y = -v_x$. Substitute the derivatives: $-2y = -(2y) = -2y$. This is also true.

Therefore, $f(z) = z^2$ satisfies both equations.

## 8. Why do these equations matter?

When the equations hold and the function is complex-differentiable, its derivative has a special form. Locally, that derivative acts like:

- a rotation;
- a uniform scaling.

Uniform scaling stretches every direction equally. Rotation changes directions without changing angles. Together, these operations preserve angles.

For $f(z) = z^2$, the derivative is $f'(z) = 2z$. It is nonzero whenever $z$ is not zero. Therefore, the map is conformal wherever $z \ne 0$. At $z = 0$, the derivative is zero. The usual angle-preservation conclusion does not apply there.

## 9. Important qualification

The Cauchy–Riemann equations alone are not always sufficient. Appropriate differentiability conditions are also needed. For ordinary polynomial functions, such as $f(z) = z^2$, the needed differentiability conditions are satisfied.

## 10. Main takeaway

The Cauchy–Riemann equations are:

$$u_x = v_y, \qquad u_y = -v_x$$

They connect how the two output coordinates change. For complex-differentiable functions, they ensure the derivative has the form of rotation plus uniform scaling.

> If that derivative is nonzero, angles are preserved locally. That is the connection to conformal maps.

## Code

```python
content = """STUDY NOTES: THE CAUCHY–RIEMANN EQUATIONS

1. What are these equations?

The Cauchy–Riemann equations are two mathematical conditions.
They connect the partial derivatives of two functions.
They are used when studying complex-valued functions.
Under suitable conditions, they help establish conformality.

2. Where do u and v come from?

Write a complex function as:

    f(z) = u(x, y) + i v(x, y)

Here:
- u is the output's real part.
- v is the output's imaginary part.
- z = x + iy.
- i is the imaginary unit, with i² = -1.

Geometrically, u and v are output coordinates.
So the function maps (x, y) to (u, v).

3. What do the subscripts mean?

The notation u_x means the partial derivative of u.
It measures how u changes when x changes.
While calculating it, we hold y constant.

Similarly:
- u_y measures change in u with respect to y.
- v_x measures change in v with respect to x.
- v_y measures change in v with respect to y.

4. The two Cauchy–Riemann equations

    u_x = v_y
    u_y = -v_x

The first equation says these derivatives are equal.
The second says these derivatives have opposite signs.

These are relationships between four partial derivatives.
They are not four separate equations.

5. Example: f(z) = z²

Start with:

    z = x + iy

Square both sides:

    f(z) = (x + iy)²
         = x² - y² + i(2xy)

Compare this with:

    f(z) = u(x, y) + i v(x, y)

Therefore:

    u(x, y) = x² - y²
    v(x, y) = 2xy

6. Calculate the partial derivatives

For u = x² - y²:

    u_x = 2x
    u_y = -2y

For v = 2xy:

    v_x = 2y
    v_y = 2x

Remember: hold the other variable constant.

7. Check the equations

First equation:

    u_x = v_y

Substitute the derivatives:

    2x = 2x

This is true.

Second equation:

    u_y = -v_x

Substitute the derivatives:

    -2y = -(2y) = -2y

This is also true.

Therefore, f(z) = z² satisfies both equations.

8. Why do these equations matter?

When the equations hold and the function
is complex-differentiable, its derivative has a special form.

Locally, that derivative acts like:
- a rotation;
- a uniform scaling.

Uniform scaling stretches every direction equally.
Rotation changes directions without changing angles.
Together, these operations preserve angles.

For f(z) = z², the derivative is:

    f'(z) = 2z

It is nonzero whenever z is not zero.
Therefore, the map is conformal wherever z ≠ 0.

At z = 0, the derivative is zero.
The usual angle-preservation conclusion does not apply there.

9. Important qualification

The Cauchy–Riemann equations alone are not always sufficient.
Appropriate differentiability conditions are also needed.

For ordinary polynomial functions, such as f(z) = z²,
the needed differentiability conditions are satisfied.

10. Main takeaway

The Cauchy–Riemann equations are:

    u_x = v_y
    u_y = -v_x

They connect how the two output coordinates change.
For complex-differentiable functions, they ensure the derivative
has the form of rotation plus uniform scaling.

If that derivative is nonzero, angles are preserved locally.
That is the connection to conformal maps.
"""
```

## Topics

[[Conformal maps (topic)]] · [[Derivative]] · [[Rotation]]
