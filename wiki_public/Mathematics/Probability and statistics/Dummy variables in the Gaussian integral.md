---
type: concept
level: 3-advanced
subject: Probability and statistics
source: mathematical_concepts/stochastic_normal_dist.py
part_of: "[[Gaussian integral]]"
tags: [math/probability-statistics, level/3-advanced]
---
# Dummy variables in the Gaussian integral

Part 2 of [[Gaussian integral]] · Map: [[Probability and statistics (map)]]


Introducing another dummy variable when computing $I^2$ is completely valid and is one of the key mathematical tricks in the Gaussian integral proof.

We start with the one-dimensional integral:

$$I = \int_{-\infty}^{\infty} e^{-Bx^2}\,dx$$

This integral involves only one variable, $x$. Now we want to compute:

$$I^2 = \left(\int_{-\infty}^{\infty} e^{-Bx^2}\,dx\right)\left(\int_{-\infty}^{\infty} e^{-Bx^2}\,dx\right)$$

This is a product of two identical numbers.

To write this product as a double integral, we do the following step: introduce an independent dummy variable $y$ for the second copy:

$$I^2 = \left(\int e^{-Bx^2}\,dx\right)\left(\int e^{-By^2}\,dy\right)$$

> **Question:** Why are we allowed to do this?

---

## Why it is legal to introduce a new variable

1. **Each integral is just a number.** Example: $(5)(5) = 25$. Writing 5 as $\int f(x)\,dx$ and the other 5 as $\int f(y)\,dy$ does not change the value.
2. **The variable inside an integral is a dummy variable**, meaning it has no meaning outside the integral.
   - $\int f(x)\,dx$
   - $\int f(u)\,du$
   - $\int f(y)\,dy$

   All represent the same number. The letter used is irrelevant.
3. **When multiplying two integrals, if we used $x$ in both, we would run into a logical problem:**
   $$\left(\int f(x)\,dx\right)\left(\int f(x)\,dx\right)$$
   This expression is ambiguous, because the $x$ in the first integral is not the same $x$ as in the second. Using distinct dummy variables avoids confusion.
4. **Using different dummy variables allows us to combine the integrals via Fubini's theorem:**
   $$\left(\int f(x)\,dx\right)\left(\int f(y)\,dy\right) = \iint f(x)\,f(y)\,dx\,dy$$
   This step requires $x$ and $y$ to be treated as independent variables.

---

## A clear analogy

Think of it like this:

- $I$ = area under the curve of $e^{-Bx^2}$.
- $I^2$ = area × area = area of a rectangle.

To compute the area of that rectangle, you use two independent axes: $x$ and $y$. That is why a second variable is needed.

---

## The key point

> You are NOT changing the mathematics. You are simply giving the two integrals different internal variable names so they can be combined.

In short:

- $x$ is just a placeholder inside the first integral
- $y$ is just a placeholder inside the second integral
- They are independent, so $\int f(x)\,dx$ and $\int f(y)\,dy$ represent the same number
- This allows rewriting the product as a double integral over $(x, y)$

---

## Final form

$$I^2 = \iint e^{-B(x^2 + y^2)}\,dx\,dy$$

This is why the "dummy variable trick" is essential.

---

## Q1. Why does "area × area = area of a rectangle"?

Let's say:

$$I = \int f(x)\,dx, \qquad J = \int g(y)\,dy$$

Think of $I$ and $J$ as pure numbers. Now imagine $I = A$ and $J = B$. Then $I \cdot J = A \cdot B$.

Now here is the key geometric fact: if you have a region on the x-axis of width $A$, and a region on the y-axis of height $B$, then in the xy-plane the rectangle they form has area:

$$\text{Area} = A \times B.$$

This is not a deep theorem — it's just the geometric definition of a rectangle: "width × height".

The Gaussian trick applies this idea:

- The first integral gives a "length" in the $x$ direction.
- The second integral gives a "length" in the $y$ direction.
- Multiply them → that is the area of a rectangular region.

We convert the product into a double integral because a double integral literally computes area in the xy-plane weighted by the function.

---

## Q2. Does it matter if the functions are the same (f = g) or different (f ≠ g)?

**No** — the rule works in general, with same or different functions. Here is the rule:

$$\left(\int f(x)\,dx\right)\left(\int g(y)\,dy\right) = \iint f(x)\,g(y)\,dx\,dy$$

This is ALWAYS true as long as the integrals converge.

**Why?** Because the two variables $x$ and $y$ are independent, meaning:

- $f(x)$ does not depend on $y$
- $g(y)$ does not depend on $x$

So their product $f(x)g(y)$ is a function over the whole xy-plane.

**A simple example:** Let $\int_0^1 x\,dx = 1/2$ and $\int_0^2 y\,dy = 2$. Their product is $(1/2)(2) = 1$.

Now compute the double integral:

$$\int_0^1\int_0^2 xy\,dy\,dx = \int_0^1 x\left(\int_0^2 y\,dy\right)dx = \int_0^1 x \cdot 2\,dx = 2\int_0^1 x\,dx = 2(1/2) = 1$$

Same result.

This works regardless of whether the two functions are:

- the same ($f = g$)
- different ($f \ne g$)
- completely unrelated

> The key condition is **separability**: $f$ depends only on $x$, $g$ depends only on $y$.

## Why it is important in the Gaussian proof

In the Gaussian proof, we have:

$$I = \int e^{-Bx^2}\,dx, \qquad I^2 = \left(\int e^{-Bx^2}\,dx\right)\left(\int e^{-By^2}\,dy\right)$$

We introduce a second variable $y$ so that the product becomes:

$$I^2 = \iint e^{-Bx^2}e^{-By^2}\,dx\,dy = \iint e^{-B(x^2 + y^2)}\,dx\,dy$$

Now it becomes a circularly symmetric 2D problem, which is easy to solve using polar coordinates.

---

## Summary

1. **Area × area = area of rectangle** → because "rectangle area = width × height".
2. **The product-to-double-integral rule works for** → same functions ($f = g$) → different functions ($f \ne g$), as long as the variables are independent.
3. **Introducing a second variable (dummy variable) is legitimate**
   - → each integral is just a number
   - → dummy variables can be renamed freely
   - → separating variables allows conversion to a double integral.

← [[Normal distribution and the Gaussian integral derivation]]

## Topics

[[Integration]] · [[Normal distribution (topic)]]
