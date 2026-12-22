---
type: concept
level: 2-core
subject: Calculus
source: mathematical_concepts/calc_multivariable_intro.py
part_of: "[[Multivariable calculus]]"
tags: [math/calculus, level/2-core]
---
# Why we may introduce the path variable t

Part 5 of [[Multivariable calculus]] · Map: [[Calculus (map)]]

> [!abstract] Overview *(added)*
> A step in deriving the multivariate Taylor expansion: to expand $f(\mathbf{a} + \mathbf{h})$, look only along the straight line from $\mathbf{a}$ to $\mathbf{a} + \mathbf{h}$, written $g(t) = f(\mathbf{a} + t\mathbf{h})$ for $0 \le t \le 1$. That turns a several-variable problem into an ordinary one-variable Taylor expansion of $g$. Used in [[Multivariate Taylor expansion of a C2 function]].

## Why are we allowed to introduce the variable *t*?

We start with a multivariable function:

$$f : \mathbb{R}^n \to \mathbb{R}.$$

We want to understand $f(a + h)$, where:

- $a$ is a point in $\mathbb{R}^n$,
- $h$ is a **vector step** in $\mathbb{R}^n$.

The issue is:

- $f(a + h)$ is a function of several variables,
- but Taylor expansion is easiest to derive using a **one-variable** formulation (standard 1D Taylor series).

So we turn the multivariable problem into a **single-variable** problem by restricting $f$ to a line.

---

## Key idea: introduce a path along the line from a to a + h

We define a new function of a single variable:

$$g(t) = f(a + t\,h).$$

**What is this doing?**

- As $t$ varies, the point $a + th$ moves along the straight line starting at $a$ in the direction of $h$.
- $g(t)$ is simply $f$ restricted to that line.

**Important facts:**

- $g(0) = f(a)$,
- $g(1) = f(a + h)$.

So Taylor expanding $g(t)$ around $t = 0$ gives us exactly the expansion of $f(a + h)$ around $a$.

This step is always allowed because:

- $a + th$ is a differentiable parameterization of a 1D path in $\mathbb{R}^n$,
- $f$ is differentiable, so $g(t) = f(a + th)$ is differentiable automatically,
- by the chain rule, derivatives of $g(t)$ relate directly to derivatives of $f$.

---

## Why do this? Because 1D Taylor is easy

The single-variable Taylor expansion of $g(t)$ at $t = 0$ is:

$$g(1) = g(0) + g'(0) + \frac12 g''(0) + \text{higher-order terms}.$$

Now substitute back:

- $g(1) = f(a + h)$
- $g(0) = f(a)$

So we obtain:

$$f(a + h) = f(a) + g'(0) + \frac12 g''(0) + \dots$$

And computing $g'(0)$ and $g''(0)$ using the chain rule gives exactly the gradient and Hessian terms.

> Thus $t$ is simply a **dummy variable** that turns the multivariable expansion into a 1D expansion *along the step direction $h$*.

---

## Geometric Interpretation

Think of $f(a + h)$ as moving from point $a$ in direction $h$. $t$ does the following:

- parameterizes the motion along that straight line,
- converts a multivariable situation into a slice of $f$ along that line,
- allows us to use standard 1D calculus.

This is exactly the same idea behind:

- directional derivatives,
- line integrals,
- Newton updates in optimization.

---

## Why does introducing t not "change" the meaning of h?

Because $h$ was always a *direction and step vector*. Writing $f(a + h)$ is equivalent to $f(a + 1 \cdot h)$. We simply introduce a parameter $t$ and consider the whole line, not just the endpoint:

- $t = 0$ → at point $a$
- $t = 1$ → at point $a + h$

We perform the Taylor expansion at $t = 0$ and evaluate at $t = 1$.

> Nothing about $h$ changes — $t$ is just a scalar parameter allowing us to interpolate from $a$ to $a + h$.

---

## Summary

- $f(a + h)$ is hard to Taylor expand directly because $f$ is multivariable.
- Introduce a 1D path $g(t) = f(a + th)$.
- $g(0) = f(a)$, $g(1) = f(a + h)$.
- Use 1D Taylor expansion of $g(t)$ around $t = 0$.
- Compute $g'(0)$ and $g''(0)$ using chain rule → gives gradient and Hessian terms.
- This produces the multivariable Taylor expansion.

← [[Multivariate Taylor expansion of a C2 function]]

## Topics

[[Chain rule]] · [[Derivative]] · [[Gradient]] · [[Hessian]] · [[Taylor series]]
