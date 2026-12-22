---
type: concept
subject: Trigonometry
---
# General solutions of trigonometric equations

Index: [[Mathematics/Trigonometry/index|Trigonometry]]

![[trig_general_solutions.png|640]]
*Figure: General solution of sin x = sin θ, here sin x = ½ with θ = π/6: every crossing of the line y = ½ is either θ + 2kπ (circles) or π − θ + 2kπ (squares), the second family coming from the symmetry of sine about π/2.*

## Key idea

### General solutions of tan, sin and cos equations

*General solutions of $\tan x = \tan\theta$, $\sin x = \sin\theta$, and $\cos x = \cos\theta$*

Equations relating trigonometric functions of two angles, e.g. $\tan x = \tan\theta$, $\sin x = \sin\theta$, $\cos x = \cos\theta$ — all reduce to the idea:

> "angles are equal up to the function's period and its symmetry."

| Equation | General solution ($k$ any integer) |
|---|---|
| $\tan x = \tan\theta$ | $x = \theta + k\pi$ |
| $\sin x = \sin\theta$ | $x = \theta + 2k\pi$ or $x = \pi - \theta + 2k\pi$ |
| $\cos x = \cos\theta$ | $x = \pm\theta + 2k\pi$ |

---

#### 1. tan x = tan θ

**General solution:**

$$x = \theta + k\pi, \quad \text{for any integer } k.$$

The tangent function has period $\pi$: $\tan(u + \pi) = \tan u$ for all $u$ where tan is defined. So any $x$ that differs from $\theta$ by an integer multiple of $\pi$ gives the same tangent value. Conversely, if $\tan x = \tan\theta$ then $\tan(x - \theta) = 0$, so $x - \theta = k\pi$.

**Notes / domain caution:** Tangent is undefined where cosine is zero ($x = \pi/2 + k\pi$). The formula $x = \theta + k\pi$ covers those cases consistently: if $\theta$ is such that $\tan\theta$ is undefined, then $x = \theta + k\pi$ are exactly the places where $\tan x$ is also undefined (so the equality of the two "undefined" values is understood in the usual limiting sense).

In practical solving one usually interprets tan equality through $x = \theta + k\pi$.

**Example A — explicit numeric (general form):** Let $\theta = \pi/6$ (30°). Then solutions: $x = \pi/6 + k\pi$. Solutions in $[0, 2\pi)$:

- for $k = 0$ → $x = \pi/6$
- for $k = 1$ → $x = \pi/6 + \pi = 7\pi/6$
- ($k = 2$ gives $> 2\pi$, $k = -1$ gives negative)

So $x \in \{\pi/6, 7\pi/6\}$ in $[0, 2\pi)$.

**Example B — when $\theta = \pi/2$ (where tan is undefined):** $\theta = \pi/2$. The formula gives $x = \pi/2 + k\pi$, i.e. $x = \pi/2, 3\pi/2, \dots$ which are precisely the cos = 0 locations.

---

#### 2. sin x = sin θ

**General solution:**

$$x = \theta + 2k\pi \quad \text{or} \quad x = \pi - \theta + 2k\pi, \quad \text{for any integer } k.$$

The sine function has period $2\pi$ and the symmetry $\sin(\pi - u) = \sin u$. So if $\sin x = \sin\theta$, either $x$ differs from $\theta$ by a full period ($x = \theta + 2k\pi$) or $x$ is the supplement of $\theta$ plus full periods ($x = \pi - \theta + 2k\pi$).

One can also derive this from

$$\sin x - \sin\theta = 2\cos\frac{x+\theta}{2}\sin\frac{x-\theta}{2}$$

and set the appropriate factor to zero.

**Notes:** No hidden domain issues — sine defined everywhere. The two families can coincide for special $\theta$ (for example if $\theta = \pi/2$ then $\pi - \theta = \pi/2$, so both families give the same set).

**Example A:** $\theta = \pi/6$. General solutions:

$$x = \pi/6 + 2k\pi \quad \text{or} \quad x = \pi - \pi/6 + 2k\pi = 5\pi/6 + 2k\pi.$$

Solutions in $[0, 2\pi)$:

- from first family: $\pi/6$
- from second family: $5\pi/6$
- also add their $+2\pi$ repeats if needed (but within $[0, 2\pi)$ only those two).

So $x \in \{\pi/6, 5\pi/6\}$ in $[0, 2\pi)$.

**Example B:** $\theta = 2.3$ (radians, arbitrary). Compute $\pi - \theta = \pi - 2.3 \approx 0.84159265\ldots$ General solutions:

$$x = 2.3 + 2k\pi \quad \text{or} \quad x \approx 0.84159265 + 2k\pi.$$

Solutions in $[0, 2\pi)$: $x \approx 2.3$ and $x \approx 0.8416$.

---

#### 3. cos x = cos θ

**General solution:**

$$x = \theta + 2k\pi \quad \text{or} \quad x = -\theta + 2k\pi, \quad \text{for any integer } k.$$

(Equivalently $x = \pm\theta + 2k\pi$.)

Cosine has period $2\pi$ and is even: $\cos(-u) = \cos u$. So equality happens either when $x$ equals $\theta$ modulo $2\pi$, or when $x$ equals $-\theta$ modulo $2\pi$. Another common equivalent form uses $x = \theta + 2k\pi$ or $x = 2\pi - \theta + 2k\pi$ (since $-\theta \equiv 2\pi - \theta \pmod{2\pi}$).

**Notes:** Cosine is defined everywhere; the two families may reduce to one if $\theta \equiv -\theta \pmod{2\pi}$, i.e. $\theta \equiv 0$ or $\pi \pmod{2\pi}$.

**Example A:** $\theta = \pi/6$. General solutions:

$$x = \pi/6 + 2k\pi \quad \text{or} \quad x = -\pi/6 + 2k\pi \equiv 11\pi/6 + 2(k-1)\pi.$$

Solutions in $[0, 2\pi)$: $x = \pi/6$ and $x = 11\pi/6$. So $x \in \{\pi/6, 11\pi/6\}$ in $[0, 2\pi)$.

**Example B:** $\theta = \pi$. The two families coincide because $-\pi \equiv \pi \pmod{2\pi}$. General solutions: $x = \pi + 2k\pi$; in $[0, 2\pi)$ that is $x = \pi$ only.

---

#### Extra worked example solving all three for a given θ

Let $\theta = \pi/3$ (60°).

| Equation | General solution | In $[0, 2\pi)$ |
|---|---|---|
| $\tan x = \tan(\pi/3)$ | $x = \pi/3 + k\pi$ | $x = \pi/3,\ 4\pi/3$ |
| $\sin x = \sin(\pi/3)$ | $x = \pi/3 + 2k\pi$ or $x = \pi - \pi/3 + 2k\pi = 2\pi/3 + 2k\pi$ | $x = \pi/3,\ 2\pi/3$ |
| $\cos x = \cos(\pi/3)$ | $x = \pi/3 + 2k\pi$ or $x = -\pi/3 + 2k\pi = 5\pi/3 + 2(k-1)\pi$ | $x = \pi/3,\ 5\pi/3$ |

### How calculators solve trigonometric equations

*How calculators and computers solve equations like $\tan x = \tan\theta$, $\sin x = \sin\theta$, $\cos x = \cos\theta$*

Calculators do not solve these by reasoning about trigonometric identities like we do. Instead, they generally follow one of these approaches depending on the function and the mode the problem is in:

---

##### 1. When solving forward (input → trig value)

Example: You type `sin(0.75)`.

- They convert angles to radians (if needed)
- They compute the trig function using numerical series expansions, such as:
  - Taylor / Maclaurin series
  - CORDIC algorithm (in small embedded calculators)
  - Polynomial approximations like Chebyshev polynomials (faster for CPUs)

**Example (sin):**

$$\sin x = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \frac{x^7}{7!} + \dots$$

Computers use optimized versions to get exact results very fast.

##### 2. When solving inverse equations

Example: You enter $x = \sin^{-1}(0.5)$. The calculator finds the **principal value only** (usually within a specific limited range):

| Function | Principal Range Returned |
|---|---|
| $\sin^{-1}(x)$ | $[-\pi/2, +\pi/2]$ |
| $\cos^{-1}(x)$ | $[0, \pi]$ |
| $\tan^{-1}(x)$ | $(-\pi/2, +\pi/2)$ |

So $\sin^{-1}(0.5)$ gives only $\pi/6$ (or 30°), NOT $5\pi/6$.

> That's why calculators don't list all solutions — they stick to the principal branch where each inverse trig function is one-to-one.

##### 3. Solving equations (like sin x = sin θ)

Computers do not automatically expand to the full general solution:

- **Wrong assumption:** Calculator → All solutions
- **Reality:** Calculator → ONE solution only

They either:

- Rearrange as an inverse trig function
- Return one result based on internal principal range rules

**Example:** Solve $\sin x = \sin(40°)$

Calculator gives $x = 40°$ (only principal angle). But the full real mathematics gives infinitely many:

$$x = 40° + 360°k \quad \text{or} \quad x = 180° - 40° + 360°k$$

So we have to use trig identities to get all solutions.

##### 4. When solving numerically (general equations)

If you ask a calculator or computer to solve something like $\sin x = 0.32$, it will often use Newton's method or similar root-finding algorithms. But again:

- Only finds one nearby solution
- Doesn't give the periodic solutions automatically

You must add:

| Function | Add |
|---|---|
| Sine | $+2\pi k$ and $\pi - x + 2\pi k$ |
| Cosine | $+2\pi k$ and $-x + 2\pi k$ |
| Tangent | $+\pi k$ |

**Why calculators don't give all solutions:** Because trig functions are periodic and not one-to-one, inverse functions would be infinite-valued unless restricted.

To keep them usable in real-world applications (navigation, physics, engineering), they must:

- enforce a *principal range* for inverse functions
- give a single consistent answer

> So calculators leave the job of adding the correct periodic solutions to the human.

---

#### Two solution details — step-by-step, algebraic

*(All numeric entries rounded to 4 decimals)*

##### Newton's method

**Problem:** solve $\sin x = 0.5$ algebraically.

- Define $f(x) = \sin x - 0.5$. Then $f'(x) = \cos x$.
- Newton update: $x_{n+1} = x_n - f(x_n)/f'(x_n)$.
- Choose initial guess $x_0 = 1.0000$.

| Iter | $x_n$ | $f(x_n) = \sin x_n - 0.5$ | $f'(x_n) = \cos x_n$ | $x_{n+1}$ |
|---|---|---|---|---|
| 0 | 1.0000 | 0.3415 | 0.5403 | $1.0000 - 0.3415/0.5403 = 0.3680$ |
| 1 | 0.3680 | −0.1402 | 0.9330 | $0.3680 - (-0.1402)/0.9330 = 0.5183$ |
| 2 | 0.5183 | −0.0046 | 0.8687 | $0.5183 - (-0.0046)/0.8687 = 0.5236$ |
| 3 | 0.5236 | −0.0000 | 0.8660 | $0.5236 - (-0.0000)/0.8660 = 0.5236$ |

Iter 4: $x_4 \approx 0.5236$ stable. **Converged solution $x \approx 0.5236$ ($\pi/6$).**

**Algebraic note:** Newton linearizes $f$ at $x_n$. Solve $f(x_n) + f'(x_n)(x - x_n) = 0$ for $x$. That gives the update formula used above.

##### Taylor (Maclaurin) series for sin(x)

**Series formula:**

$$\sin x = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \frac{x^7}{7!} + \dots$$

We approximate $\sin(0.5)$ with terms to $x^7$. $x = 0.5$ (radians).

| Term | Value | Partial sum |
|---|---|---|
| $n=1$: $x$ | 0.5000 | $S_1 = 0.5000$ |
| $n=3$: $-x^3/3!$ | −0.0208 | $S_2 = 0.4792$ |
| $n=5$: $x^5/5!$ | 0.0003 | $S_3 = 0.4794$ |
| $n=7$: $-x^7/7!$ | −0.0000 | $S_4 = 0.4794$ |

- True $\sin(0.5) = 0.4794$ (rounded)
- Approx with terms up to $x^7$ = 0.4794 (rounded)
- Absolute error ≈ 0.0000 (rounded)

**Algebraic derivation for terms:** General term $= (-1)^k x^{2k+1}/(2k+1)!$. Plug $k = 0,1,2,3$ for terms shown.

**Practical remarks (algebraic):**

- Newton finds one root near initial guess.
- Convergence is quadratic near root.
- Taylor gives polynomial approximation.
- Truncation error equals next dropped term.
- For $x$ small, few terms suffice.

---

#### The full algebraic explanation for the Maclaurin series of sin x

$$\sin x = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \frac{x^7}{7!} + \dots$$

We look for a polynomial that equals $\sin x$ near $x = 0$. A Maclaurin series is simply a Taylor series centered at 0. For any function $f(x)$:

$$f(x) = f(0) + f'(0)x + \frac{f''(0)x^2}{2!} + \frac{f'''(0)x^3}{3!} + \dots$$

**General formula:**

$$f(x) = \sum_{n=0}^{\infty} \frac{f^{(n)}(0)}{n!}x^n$$

We apply this to $f(x) = \sin x$.

##### Compute derivatives of sin x

| n | derivative | expression | evaluated at x=0 |
|---|---|---|---|
| 0 | $f(x)$ | $\sin x$ | $\sin(0) = 0$ |
| 1 | $f'(x)$ | $\cos x$ | $\cos(0) = 1$ |
| 2 | $f''(x)$ | $-\sin x$ | $-\sin(0) = 0$ |
| 3 | $f'''(x)$ | $-\cos x$ | $-\cos(0) = -1$ |
| 4 | $f^{(4)}(x)$ | $\sin x$ | $\sin(0) = 0$ |
| 5 | $f^{(5)}(x)$ | $\cos x$ | $\cos(0) = 1$ |
| … | pattern repeats every 4 derivatives | | |

So derivatives at zero follow repeating pattern: $0, 1, 0, -1, 0, 1, 0, -1, \dots$

##### Plug those derivative values into series formula

$$
\begin{aligned}
\sin x &= f(0) + f'(0)x + \frac{f''(0)x^2}{2!} + \frac{f'''(0)x^3}{3!} + \frac{f^{(4)}(0)x^4}{4!} + \dots \\
&= 0 + \frac{(1)x}{1!} + \frac{0 \cdot x^2}{2!} + \frac{(-1)x^3}{3!} + \frac{0 \cdot x^4}{4!} + \frac{(1)x^5}{5!} + \dots
\end{aligned}
$$

→ Terms where derivative is 0 disappear. **Final:**

$$\sin x = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \frac{x^7}{7!} + \frac{x^9}{9!} - \dots$$

- Only odd powers of $x$
- Signs alternate + − + − …

##### Why it works

This polynomial:

- has the same value as $\sin x$ at $x=0$
- has all the same derivatives at $x=0$
- is infinitely differentiable
- converges for all real $x$

Thus the infinite series exactly equals $\sin x$.

##### Compact Form

Using index $k$:

$$\sin x = \sum_{k=0}^{\infty} \frac{(-1)^k\,x^{2k+1}}{(2k+1)!}$$

> The series is the unique infinite polynomial that matches the curvature (derivatives) of $\sin x$ at $x=0$ — so as you add more terms, the approximation becomes exact.
