---
type: concept
subject: Numerical methods
---
# Lagrange interpolation

Index: [[Mathematics/Numerical methods/index|Numerical methods]]

> [!abstract] ⁂
> Given $n+1$ points with distinct $x$ values, there is exactly one polynomial of degree at most $n$ that passes through all of them. **Lagrange's formula** writes it directly as a weighted sum of basis polynomials $\ell_i(x)$, each equal to 1 at its own point and 0 at all the others. This note gives the formula, the linear and quadratic cases, two numerical examples, and a proof. Related: [[Spline curves]] (piecewise instead of one high-degree polynomial).

![[lagrange_interp.png|560]]
*Figure: Lagrange interpolation: the polynomial is a weighted sum of basis polynomials, each equal to 1 at its own point and 0 at the others, so it passes through every data point.*

## Key idea

### General Lagrange formula

Given points $(x_0, y_0), (x_1, y_1), \dots, (x_n, y_n)$, the Lagrange interpolation polynomial is:

$$L(x) = \sum_{i=0}^{n} y_i\, l_i(x)$$

where the Lagrange basis polynomials are:

$$l_i(x) = \prod_{j \ne i} \frac{x - x_j}{x_i - x_j}$$

This general formula is used to construct the interpolating polynomial of degree $n$.

---

### Linear case (degree 1)

$$f(x) = ax + b$$

Only two points are needed: $(x_0, y_0)$, $(x_1, y_1)$

**Step 1: Lagrange basis polynomials**

$$l_0(x) = \frac{x - x_1}{x_0 - x_1}, \qquad l_1(x) = \frac{x - x_0}{x_1 - x_0}$$

**Step 2: Lagrange interpolation polynomial**

$$L(x) = y_0\, l_0(x) + y_1\, l_1(x)$$

Explicitly:

$$L(x) = y_0 \frac{x - x_1}{x_0 - x_1} + y_1 \frac{x - x_0}{x_1 - x_0}$$

This is the Lagrange form of any linear polynomial.

---

### Quadratic case (degree 2)

$$f(x) = ax^2 + bx + c$$

Three points are needed: $(x_0, y_0)$, $(x_1, y_1)$, $(x_2, y_2)$

**Step 1: Lagrange basis polynomials**

$$
\begin{aligned}
l_0(x) &= \frac{(x - x_1)(x - x_2)}{(x_0 - x_1)(x_0 - x_2)} \\
l_1(x) &= \frac{(x - x_0)(x - x_2)}{(x_1 - x_0)(x_1 - x_2)} \\
l_2(x) &= \frac{(x - x_0)(x - x_1)}{(x_2 - x_0)(x_2 - x_1)}
\end{aligned}
$$

**Step 2: Lagrange interpolation polynomial**

$$L(x) = y_0\, l_0(x) + y_1\, l_1(x) + y_2\, l_2(x)$$

Explicitly:

$$L(x) = y_0 \frac{(x - x_1)(x - x_2)}{(x_0 - x_1)(x_0 - x_2)} + y_1 \frac{(x - x_0)(x - x_2)}{(x_1 - x_0)(x_1 - x_2)} + y_2 \frac{(x - x_0)(x - x_1)}{(x_2 - x_0)(x_2 - x_1)}$$

This is the Lagrange form of any quadratic polynomial.

---

### Conclusion

- $L(x)$ matches all data points → **existence**
- $L(x)$ has degree $\le n$ → **valid construction**
- No other polynomial can do this → **uniqueness**

### Remarks

- **Intuition for $l_i(x)$:** $l_i(x)$ is built to be 1 at $x_i$ and 0 at the other interpolation nodes; multiplying $l_i(x)$ by $y_i$ places the correct value at $x_i$ and contributes nothing at other nodes. Summing over $i$ stitches all values together.
- **Practical note:** the Lagrange form is explicit and conceptually simple, but for numerical work with many nodes it can be inefficient; alternatives include Newton form (divided differences) or barycentric Lagrange for stable evaluation.
- The Lagrange formula gives a polynomial of degree $\le n$ that matches all values. Because the matching polynomial is unique, the Lagrange one must be the polynomial. Therefore the Lagrange polynomial is guaranteed to represent the original polynomial exactly.


### Why each basis polynomial is 1 at its own point

- **Numerator:** product of $(x - x_j)$ for $j \ne i$ → zero at all points except $x_i$
- **Denominator:** numerator evaluated at $x_i$ → normalizes to 1
- At $x=x_i$, numerator = denominator → $L_i(x_i)=1$
- At $x=x_j$, $j \ne i$, numerator contains $(x_j-x_j)=0$ → $L_i(x_j)=0$

## Example

### Example with 3 points

Points: $(1,2), (2,3), (4,1)$

- $L_0(x) = \dfrac{(x-2)(x-4)}{3}$
- $L_1(x) = -\dfrac{(x-1)(x-4)}{2}$
- $L_2(x) = \dfrac{(x-1)(x-2)}{6}$

**Polynomial:**

$$P(x) = 2L_0(x) + 3L_1(x) + 1L_2(x) = \frac{2(x-2)(x-4)}{3} - \frac{3(x-1)(x-4)}{2} + \frac{(x-1)(x-2)}{6}$$

**Check:** $P(1)=2$, $P(2)=3$, $P(4)=1$

### Example with 2 points

Points: $(1,5), (3,9)$

- $L_0(x) = \dfrac{x-3}{1-3} = -\dfrac{x-3}{2}$
- $L_1(x) = \dfrac{x-1}{3-1} = \dfrac{x-1}{2}$

**Polynomial:**

$$
\begin{aligned}
P(x) &= 5L_0(x) + 9L_1(x) \\
&= 5\left(-\frac{x-3}{2}\right) + 9\left(\frac{x-1}{2}\right) \\
&= -\frac{5(x-3)}{2} + \frac{9(x-1)}{2} \\
&= \frac{-(5x-15) + (9x-9)}{2} = \frac{4x+6}{2} = 2x+3
\end{aligned}
$$

**Check:** $P(1)=5$, $P(3)=9$


## Proof / derivation

### Proof of the Lagrange interpolation formula

**Setup:** Let $(x_0, y_0), (x_1, y_1), \dots, (x_n, y_n)$ be $n+1$ distinct points (all $x_i$ are distinct). We want a polynomial $L(x)$ of degree at most $n$ such that $L(x_i) = y_i$ for each $i = 0,\dots,n$.

#### 1. Define the Lagrange basis polynomials

For each $i = 0,\dots,n$ define

$$l_i(x) = \prod_{j = 0,\ j \ne i}^{n} \frac{x - x_j}{x_i - x_j}.$$

**Notes:**

- The denominator $(x_i - x_j)$ is nonzero because the $x_i$ are distinct.
- Each $l_i(x)$ is a polynomial of degree $n$ (product of $n$ linear factors).
- $l_i(x)$ is well-defined for all $x$ (it is a genuine polynomial).

#### 2. Key property of l_i(x) (Kronecker-delta property)

For any indices $i$ and $k$ in $\{0,\dots,n\}$:

$$l_i(x_k) = 1 \text{ when } k = i, \qquad l_i(x_k) = 0 \text{ when } k \ne i.$$

In short, $l_i(x_k) = \delta_{ik}$ (the Kronecker delta).

#### 3. Show L(x) interpolates the data (existence)

We evaluate $L(x)$ at a data point $x_k$:

$$L(x_k) = \sum_{i=0}^{n} y_i\, l_i(x_k)$$

Now use the key property:

- $l_i(x_k) = 0$ for all $i \ne k$
- $l_k(x_k) = 1$

So all terms vanish except one:

$$L(x_k) = y_k \cdot 1 + \text{all other terms} \cdot 0 = y_k$$

> **Conclusion:** For every $k$, $L(x_k) = y_k$. So $L(x)$ passes through all given points → it interpolates the data

#### 4. Show degree of L(x) is at most n

- Each $l_i(x)$ is a polynomial of degree $n$
- $L(x)$ is a sum of these polynomials multiplied by constants $y_i$

So:

$$L(x) = y_0 l_0(x) + y_1 l_1(x) + \dots + y_n l_n(x)$$

Since each term has degree $n$, the total also has degree at most $n$.

**Important note:**

- Some terms might cancel out and reduce the degree
- But it can never exceed $n$

> **Conclusion:** $L(x)$ is a polynomial with degree $\le n$

#### 5. Show uniqueness of the interpolating polynomial

Assume there are two polynomials:

- $P(x)$ and $Q(x)$
- Both have degree $\le n$
- Both satisfy: $P(x_i) = y_i$ and $Q(x_i) = y_i$ for all $i$

Now define:

$$R(x) = P(x) - Q(x)$$

**Step-by-step reasoning:**

1. $R(x)$ is still a polynomial of degree $\le n$
2. At each data point $x_i$:
   $$R(x_i) = P(x_i) - Q(x_i) = y_i - y_i = 0$$

So $R(x)$ has zeros at $x_0, x_1, \dots, x_n$. That is $n+1$ distinct roots.

**Key fact:** A nonzero polynomial of degree $\le n$ can have at most $n$ roots.

> **Conclusion:**
> - $R(x)$ has $n+1$ roots → impossible unless it is zero everywhere
> - So $R(x) = 0$ for all $x$
> - Therefore $P(x) = Q(x)$

---
