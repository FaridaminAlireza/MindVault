---
type: concept
subject: Calculus
---
# Multivariate chain rule

Index: [[Mathematics/Calculus/index|Calculus]]

*Multivariable Chain Rule*

The multivariable chain rule is a way to differentiate a function that depends on multiple variables, each of which may also depend on other variables.

![[chain_rule_tree.png|420]]
*Figure: Dependency tree for z = f(x, y) with x = g(t), y = h(t): multiply the derivatives along each path from z down to t, then add the paths. Every extra intermediate variable adds one more path to the sum.*

## Key idea

### 1. General Form

Suppose we have a function

$$z = f(x, y)$$

and $x$ and $y$ are themselves functions of $t$: $x = g(t)$, $y = h(t)$.

Then, the derivative of $z$ with respect to $t$ is:

$$\frac{dz}{dt} = \frac{\partial f}{\partial x}\frac{dx}{dt} + \frac{\partial f}{\partial y}\frac{dy}{dt}$$

- $\partial f/\partial x$ and $\partial f/\partial y$ are partial derivatives.
- $dx/dt$ and $dy/dt$ are ordinary derivatives of $x$ and $y$ w.r.t $t$.

> **Intuition:** Change in $z$ comes from changes in $x$ and $y$ through $t$.

---

### 4. Key Takeaways

1. Compute partial derivatives of the outer function first.
2. Multiply by the derivative of the inner function w.r.t the variable of interest.
3. Sum contributions from all paths through which the variable affects the function.

## Example

### 2. Example 1 (Single parameter t)

Let:

$$z = x^2 + y^3, \qquad x = t^2, \qquad y = \sin(t)$$

**Step 1:** Compute partial derivatives of $z$

$$\frac{\partial z}{\partial x} = 2x, \qquad \frac{\partial z}{\partial y} = 3y^2$$

**Step 2:** Compute derivatives of $x$ and $y$ w.r.t $t$

$$\frac{dx}{dt} = 2t, \qquad \frac{dy}{dt} = \cos(t)$$

**Step 3:** Apply the chain rule

$$\frac{dz}{dt} = \frac{\partial z}{\partial x}\frac{dx}{dt} + \frac{\partial z}{\partial y}\frac{dy}{dt} = (2x)(2t) + (3y^2)(\cos t)$$

**Step 4:** Substitute $x = t^2$ and $y = \sin(t)$

$$\frac{dz}{dt} = 4t^3 + 3\sin^2(t)\cos(t)$$

---

### 3. Example 2 (Two variables)

Suppose $z = f(x, y)$ and $x, y$ depend on two variables $s$ and $t$:

$$z = x^2 + y^2, \qquad x = st, \qquad y = s + t$$

The partial derivatives w.r.t $s$ and $t$ are:

$$\frac{\partial z}{\partial s} = \frac{\partial z}{\partial x}\frac{\partial x}{\partial s} + \frac{\partial z}{\partial y}\frac{\partial y}{\partial s}, \qquad \frac{\partial z}{\partial t} = \frac{\partial z}{\partial x}\frac{\partial x}{\partial t} + \frac{\partial z}{\partial y}\frac{\partial y}{\partial t}$$

**Step 1:** Partial derivatives of $z$ w.r.t $x$ and $y$

$$\frac{\partial z}{\partial x} = 2x, \qquad \frac{\partial z}{\partial y} = 2y$$

**Step 2:** Partial derivatives of $x$ and $y$

$$\frac{\partial x}{\partial s} = t, \quad \frac{\partial x}{\partial t} = s, \quad \frac{\partial y}{\partial s} = 1, \quad \frac{\partial y}{\partial t} = 1$$

**Step 3:** Apply the chain rule

$$\frac{\partial z}{\partial s} = (2x)(t) + (2y)(1) = 2xt + 2y, \qquad \frac{\partial z}{\partial t} = (2x)(s) + (2y)(1) = 2xs + 2y$$

**Step 4:** Substitute $x = st$ and $y = s + t$

$$\frac{\partial z}{\partial s} = 2st^2 + 2s + 2t, \qquad \frac{\partial z}{\partial t} = 2s^2t + 2s + 2t$$

---
