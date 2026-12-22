---
type: concept
subject: Calculus
---
# Integration rules

Index: [[Mathematics/Calculus/index|Calculus index]]

## Key idea

### Introduction to integration

Integration is one of the two fundamental operations in calculus, the other being differentiation. While differentiation measures the instantaneous rate of change of a function, integration measures accumulation. You can think of integration as the process of adding up infinitely many tiny pieces.

The most common interpretation of an integral is "the area under a curve." For a function $f(x)$, the definite integral from $a$ to $b$, written as $\int_a^b f(x)\,dx$, represents the signed area between the curve $y = f(x)$ and the x-axis.

The indefinite integral $\int f(x)\,dx$ represents the general antiderivative of the function, meaning all functions whose derivative is $f(x)$.

Integration is essentially the reverse process of differentiation. If $F'(x) = f(x)$, then

$$\int f(x)\,dx = F(x) + C,$$

where $C$ is the constant of integration.

---

#### Basic integration rules

##### 1. Constant Rule

$$\int c\,dx = cx + C$$

Example: $\int 7\,dx = 7x + C$

##### 2. Power Rule

For any real number $n \ne -1$:

$$\int x^n\,dx = \frac{x^{n+1}}{n+1} + C$$

Example: $\int x^3\,dx = x^4/4 + C$

##### 3. Integral of 1/x

$$\int \frac{1}{x}\,dx = \ln|x| + C$$

##### 4. Sum Rule

The integral of a sum is the sum of integrals.

$$\int (f(x) + g(x))\,dx = \int f(x)\,dx + \int g(x)\,dx$$

Example: $\int (x^2 + 3x)\,dx = \int x^2\,dx + \int 3x\,dx = \dfrac{x^3}{3} + \dfrac{3x^2}{2} + C$

##### 5. Difference Rule

$$\int (f(x) - g(x))\,dx = \int f(x)\,dx - \int g(x)\,dx$$

Example: $\int (5x^4 - x)\,dx = x^5 - x^2/2 + C$

##### 6. Constant Multiple Rule

$$\int k\,f(x)\,dx = k\int f(x)\,dx$$

Example: $\int 4x^3\,dx = 4\int x^3\,dx = x^4 + C$

##### 7. There is NO general rule for the integral of a product

$$\int f(x)\,g(x)\,dx \ne \int f(x)\,dx \cdot \int g(x)\,dx$$

This is incorrect in general.

The term "product of integrals" refers to something else: if you have two separate integrals over the same variable or different variables, you can multiply the results after integrating them individually.

For example: $\left(\int f(x)\,dx\right)\left(\int g(x)\,dx\right)$ is valid only when you compute the integrals separately and then multiply the results afterward. But there is no simple rule for $\int f(x)g(x)\,dx$.

**Example of valid product of two separate integrals:**

- Let $\int x\,dx = x^2/2 + C_1$
- Let $\int x^2\,dx = x^3/3 + C_2$
- Then the product of these integrals is: $(x^2/2 + C_1)(x^3/3 + C_2)$

This is fine because the integrals were evaluated independently.

##### 8. Integration by Substitution (reverse chain rule)

Used when the integrand contains a function and its derivative. If $u = g(x)$, then:

$$\int f(g(x))\,g'(x)\,dx = \int f(u)\,du$$

**Example:** $\int 2x(x^2 + 1)^5\,dx$. Let $u = x^2 + 1$, so $du = 2x\,dx$.

Result $= \int u^5\,du = u^6/6 + C = (x^2 + 1)^6/6 + C$

##### 9. Integration of Exponential Functions

$$\int e^x\,dx = e^x + C, \qquad \int a^x\,dx = \frac{a^x}{\ln a} + C$$

##### 10. Integration of Trigonometric Functions

| | |
|---|---|
| $\int \sin x\,dx$ | $-\cos x + C$ |
| $\int \cos x\,dx$ | $\sin x + C$ |
| $\int \sec^2 x\,dx$ | $\tan x + C$ |
| $\int \csc x\cot x\,dx$ | $-\csc x + C$ |

##### 11. Integration of Rational Functions (special cases)

Example:

$$\int \frac{1}{x^2 + 1}\,dx = \arctan(x) + C$$

##### 12. Definite Integral Rule (Fundamental Theorem of Calculus)

If $F$ is an antiderivative of $f$:

$$\int_a^b f(x)\,dx = F(b) - F(a)$$

Example: $\int_0^2 x^2\,dx = (2^3/3) - (0^3/3) = 8/3$

---

#### Summary

> Integration finds accumulated quantities like area. The common rules include constant, power, sum, difference, constant multiple, and substitution. There is no simple rule for the integral of a product of functions, but you may multiply two integrals only after evaluating them separately.

### Fubini for separable functions

*Fubini for separable functions*

A rule about **separable functions over independent variables**, i.e. functions of the form $f(x)\,g(y)$.

#### General rule: product of separate integrals

(also called "separability of integrals" or "Fubini for separable functions")

If $f(x)$ is integrable on domain $A$ and $g(y)$ is integrable on domain $B$, then:

$$\left(\int_A f(x)\,dx\right)\left(\int_B g(y)\,dy\right) = \iint_{A \times B} f(x)\,g(y)\,dx\,dy.$$

> **In words:** Multiplying two **independent** integrals in $x$ and $y$ is equivalent to taking the double integral of the product $f(x)g(y)$ over the rectangular region $A \times B$.

This rule follows from **Fubini's Theorem**, but it *is* a perfectly valid standalone rule you can use.

---

#### Why this is different from ∫ f(x)g(x) dx

Because $x$ and $y$ are **independent**, the functions are separable:

- $f(x)$ depends only on $x$
- $g(y)$ depends only on $y$

But $\int f(x)g(x)\,dx$ mixes the variables and has no general closed rule.

#### Example (in Gaussian case)

Let $f(x) = e^{-Bx^2}$, $g(y) = e^{-By^2}$. Then:

$$\left(\int_{-\infty}^{\infty} e^{-Bx^2}\,dx\right)\left(\int_{-\infty}^{\infty} e^{-By^2}\,dy\right) = \iint_{\mathbb{R}^2} e^{-B(x^2 + y^2)}\,dx\,dy.$$

Each 1D Gaussian integral is $\sqrt{\pi/B}$, so:

$$I_2 = \left(\sqrt{\pi/B}\right)\left(\sqrt{\pi/B}\right) = \pi/B.$$

---

#### Formal statement of the rule

**Separable Integration Rule (2D):** If $f : A \to \mathbb{R}$ and $g : B \to \mathbb{R}$ are integrable, then

$$\int_A f(x)\,dx \int_B g(y)\,dy = \int_A \int_B f(x)\,g(y)\,dy\,dx = \int_B \int_A f(x)\,g(y)\,dx\,dy = \iint_{A \times B} f(x)\,g(y)\,d(x,y).$$

This extends naturally to higher dimensions.

### Separable integration rule

*Separable integration rule (verbose version)*

Let $f(x)$ be an integrable function on a domain $A$ (a subset of the real line). Let $g(y)$ be an integrable function on a domain $B$.

Then the following rule always holds:

$$\left(\int_A f(x)\,dx\right)\left(\int_B g(y)\,dy\right) = \iint_{A \times B} f(x)\,g(y)\,dx\,dy.$$

> **In words:** If you multiply two integrals over independent variables ($x$ and $y$), that is the same as taking a double integral of the product $f(x)g(y)$ over the 2-dimensional region $A \times B$.

This is NOT a formula for $\int f(x)g(x)\,dx$. This is a formula for integrals where one function depends only on $x$ and the other depends only on $y$.

This property follows from Fubini's Theorem, but it is itself a valid rule.

---

#### Examples of the rule

**Example 1: Gaussian case**

$f(x) = e^{-Bx^2}$ on $(-\infty, \infty)$, $g(y) = e^{-By^2}$ on $(-\infty, \infty)$. Then:

$$\left(\int_{-\infty}^{\infty} e^{-Bx^2}\,dx\right)\left(\int_{-\infty}^{\infty} e^{-By^2}\,dy\right) = \iint_{\mathbb{R}^2} e^{-B(x^2 + y^2)}\,dx\,dy.$$

This evaluates to $\pi / B$.

**Example 2: Simple separable function**

$f(x) = x$, $g(y) = y^2$. Domains: $x \in [0, 1]$, $y \in [0, 2]$. Then:

- **Left side:**
  $$\left(\int_0^1 x\,dx\right)\left(\int_0^2 y^2\,dy\right) = \frac12 \cdot \frac83 = \frac43.$$
- **Right side:**
  $$\int_{x=0}^{1}\int_{y=0}^{2} x\,y^2\,dy\,dx = \text{same result } \frac43.$$

---

#### n-dimensional generalization

If a function is fully separable, meaning:

$$F(x_1, x_2, \dots, x_n) = f_1(x_1)\, f_2(x_2) \cdots f_n(x_n)$$

and each $f_i$ is integrable on its domain $A_i$, then the product of all $n$ single-variable integrals is equal to the $n$-dimensional integral:

$$\left(\int_{A_1} f_1(x_1)\,dx_1\right)\left(\int_{A_2} f_2(x_2)\,dx_2\right) \cdots \left(\int_{A_n} f_n(x_n)\,dx_n\right) = \int\!\!\int\!\cdots\!\int_{A_1 \times A_2 \times \dots \times A_n} F(x_1, x_2, \dots, x_n)\,dx_1\,dx_2 \cdots dx_n.$$

This is the fully general separable integration rule.

### Geometric meaning of 2D, 3D and 4D integrals

*A geometric interpretation of 2D, 3D, and even 4D integrals — including how you can interpret the fourth dimension as time (or something else).*

#### Geometric interpretation of separable integrals

##### 1. Single integral (1D)

$\int f(x)\,dx$ over an interval represents **area under a curve** in 2D.

**Example:** If $f(x) = x$ on $[0, 2]$, then the integral is the area of a triangle.

##### 2. Double integral (2D)

$\iint f(x, y)\,dx\,dy$ over a region represents **volume under a surface** in 3D.

Imagine a surface $z = f(x, y)$ hovering above the xy-plane. The double integral adds up the "pillars" of area $dx\,dy$ and height $f(x, y)$. So:

- base = 2D region $A \times B$
- height = $f(x, y)$
- result = a **3D volume**

For your separable example $f(x)\,g(y)$, the result is the same: you get a 3D volume.

##### 3. Triple integral (3D)

$\iiint F(x, y, z)\,dx\,dy\,dz$ over a region represents **4D hypervolume**.

This is harder to visualize, because humans cannot directly see 4D objects, but the analogy is:

- A single integral = 2D area
- A double integral = 3D volume
- A triple integral = 4D "hypervolume"

You are integrating over a 3D region (a "box" or any 3D shape). For each tiny 3D cell of volume $dx\,dy\,dz$, you are adding $F(x,y,z)$ times that cell.

Mathematically this makes perfect sense even if visualization is impossible.

##### 4. Four-dimensional integral (4D)

$\iiint\!\!\int G(x, y, z, t)\,dx\,dy\,dz\,dt$ represents **5D hypervolume** (or a 4D accumulated quantity depending on context).

But… in applications, the **fourth variable $t$ usually has a physical meaning**, so the interpretation changes:

**Interpretation A — Pure math.** The integral is a 5-dimensional "volume" in a mathematical sense. (We can imagine the pattern: 1D → 2D → 3D → 4D → 5D…)

**Interpretation B — Physics / engineering.** The fourth variable is often **time**, so the integral means: you integrate some quantity over **space AND time**.

Examples:

- heat distributed in a 3D space and measured over a time interval
- amount of mass passing through a region over time
- total energy consumed over a volume during a time period

In this interpretation,

$$\iiint\!\!\int \rho(x, y, z, t)\,dx\,dy\,dz\,dt$$

is "total amount of something accumulated over all space and over time."

> This is not a 5D object in the physical sense — it's a **total accumulated quantity** across both space and time.

---

#### Examples of physical interpretations

1. **Heat in a room over time** — $\rho(x, y, z, t)$ = heat density. Then energy $= \iiint\!\int \rho(x, y, z, t)\,dV\,dt$ tells you total heat present over the whole time window.
2. **Mass flow over time** — $\rho(x, y, z, t)$ = mass density. The integral means total mass measured throughout the process.
3. **Probability theory** — If $(X, Y, Z, T)$ is a random vector, then $\iiint\!\int p(x, y, z, t)\,dx\,dy\,dz\,dt = 1$ is the total probability. Here the "volume" is probability mass in 4D space.

---

#### Summary

| Integral | Meaning |
|---|---|
| A 1D integral | area |
| A 2D integral | volume |
| A 3D integral | 4D hypervolume |
| A 4D integral | 5D hypervolume (mathematically), but often interpreted as integrating over time in physics |

- A double integral computes a 3D volume.
- A triple integral computes a 4D hypervolume.
- A 4D integral can be interpreted as "space + time accumulation" in applied science.

## Example

### 2D integral numerical example

> [!abstract] ⁂
> Small numerical examples of double and triple integrals over rectangles and boxes, computed both exactly and by splitting into cells — to make the definition (sum of value × area or volume over small cells) concrete. Related: [[Integration rules#Geometric meaning of 2D, 3D and 4D integrals|Geometric meaning of 2D, 3D and 4D integrals]], [[Integration rules#Fubini for separable functions|Fubini for separable functions]].

#### 2D example (numerical)

Let $A_1$ = the interval $[0, 2]$, $A_2$ = the interval $[1, 3]$.

Let $f(x) = x + 1$, $g(y) = 2y$.

The rule says:

$$\left(\int_{A_1} f(x)\,dx\right)\left(\int_{A_2} g(y)\,dy\right) = \iint_{A_1 \times A_2} f(x)\,g(y)\,dx\,dy.$$

**Compute the left side:**

$$\int_0^2 (x + 1)\,dx = \left[\tfrac{x^2}{2} + x\right]_0^2 = (4/2 + 2) - 0 = 4.$$

$$\int_1^3 2y\,dy = \left[y^2\right]_1^3 = 9 - 1 = 8.$$

Multiply them: Left side $= 4 \cdot 8 = 32$.

**Now compute the right side:**

$$\int_{x=0}^{2}\int_{y=1}^{3} (x + 1)(2y)\,dy\,dx.$$

Inner integral: $\int_1^3 2y\,dy = 8$. So right side becomes:

$$\int_0^2 (x + 1) \cdot 8\,dx = 8\int_0^2 (x + 1)\,dx = 8 \cdot 4 = 32.$$

> Matches perfectly.

Here:

- $A_1 = [0, 2]$
- $A_2 = [1, 3]$
- $A_1 \times A_2$ = the rectangle $\{(x, y) \mid 0 \le x \le 2,\ 1 \le y \le 3\}$

---

#### 3D example (numerical)

Let $A_1$ = the interval $[0, 1]$, $A_2$ = the interval $[-1, 2]$, $A_3$ = the interval $[2, 4]$.

Let $f_1(x) = x$, $f_2(y) = y + 1$, $f_3(z) = 3z$.

The rule says:

$$\left(\int_{A_1} f_1(x)\,dx\right)\left(\int_{A_2} f_2(y)\,dy\right)\left(\int_{A_3} f_3(z)\,dz\right) = \iiint_{A_1 \times A_2 \times A_3} f_1(x)\,f_2(y)\,f_3(z)\,dx\,dy\,dz.$$

**Compute the left side:**

1. $\displaystyle\int_0^1 x\,dx = 1/2$
2. $\displaystyle\int_{-1}^{2} (y + 1)\,dy = \left[\tfrac{y^2}{2} + y\right]_{-1}^{2} = (2 + 2) - (1/2 - 1) = 4 - (-0.5) = 4.5$
3. $\displaystyle\int_2^4 3z\,dz = 3\left[\tfrac{z^2}{2}\right]_2^4 = 3(16/2 - 4) = 3(8 - 4) = 12.$

Multiply: Left side $= (1/2)(4.5)(12) = 27$.

**Now compute the right side:**

$$\int_{x=0}^{1}\int_{y=-1}^{2}\int_{z=2}^{4} x\,(y+1)\,(3z)\,dz\,dy\,dx.$$

- Inner integral: $\int_{z=2}^{4} 3z\,dz = 12$.
- So the next level becomes: $\int_{y=-1}^{2} (y+1) \cdot 12\,dy = 12\int_{-1}^{2} (y+1)\,dy = 12 \cdot 4.5 = 54$.
- Now the outer integral: $\int_{x=0}^{1} x \cdot 54\,dx = 54\int_0^1 x\,dx = 54 \cdot (1/2) = 27$.

> Matches perfectly.

Here:

- $A_1 = [0, 1]$, $A_2 = [-1, 2]$, $A_3 = [2, 4]$
- $A_1 \times A_2 \times A_3$ = the rectangular box $\{(x, y, z) \mid 0 \le x \le 1,\ -1 \le y \le 2,\ 2 \le z \le 4\}$

## Related

- [[Theory 07a - Proofs for note 7#0. Prerequisites (review)|Prerequisites for proofs 7a]]
