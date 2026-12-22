---
type: concept
level: 2-core
subject: Trigonometry
source: mathematical_concepts/trig_general_solutions.py
part_of: "[[General solutions of trigonometric equations]]"
tags: [math/trigonometry, level/2-core]
---
# How calculators solve trigonometric equations

Part 2 of [[General solutions of trigonometric equations]] · Map: [[Trigonometry (map)]]


*How calculators and computers solve equations like $\tan x = \tan\theta$, $\sin x = \sin\theta$, $\cos x = \cos\theta$*

Calculators do not solve these by reasoning about trigonometric identities like we do. Instead, they generally follow one of these approaches depending on the function and the mode the problem is in:

---

## 1. When solving forward (input → trig value)

Example: You type `sin(0.75)`.

- They convert angles to radians (if needed)
- They compute the trig function using numerical series expansions, such as:
  - Taylor / Maclaurin series
  - CORDIC algorithm (in small embedded calculators)
  - Polynomial approximations like Chebyshev polynomials (faster for CPUs)

**Example (sin):**

$$\sin x = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \frac{x^7}{7!} + \dots$$

Computers use optimized versions to get exact results very fast.

## 2. When solving inverse equations

Example: You enter $x = \sin^{-1}(0.5)$. The calculator finds the **principal value only** (usually within a specific limited range):

| Function | Principal Range Returned |
|---|---|
| $\sin^{-1}(x)$ | $[-\pi/2, +\pi/2]$ |
| $\cos^{-1}(x)$ | $[0, \pi]$ |
| $\tan^{-1}(x)$ | $(-\pi/2, +\pi/2)$ |

So $\sin^{-1}(0.5)$ gives only $\pi/6$ (or 30°), NOT $5\pi/6$.

> That's why calculators don't list all solutions — they stick to the principal branch where each inverse trig function is one-to-one.

## 3. Solving equations (like sin x = sin θ)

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

## 4. When solving numerically (general equations)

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

# Two solution details — step-by-step, algebraic

*(All numeric entries rounded to 4 decimals)*

## Newton's method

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

## Taylor (Maclaurin) series for sin(x)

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

# The full algebraic explanation for the Maclaurin series of sin x

$$\sin x = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \frac{x^7}{7!} + \dots$$

We look for a polynomial that equals $\sin x$ near $x = 0$. A Maclaurin series is simply a Taylor series centered at 0. For any function $f(x)$:

$$f(x) = f(0) + f'(0)x + \frac{f''(0)x^2}{2!} + \frac{f'''(0)x^3}{3!} + \dots$$

**General formula:**

$$f(x) = \sum_{n=0}^{\infty} \frac{f^{(n)}(0)}{n!}x^n$$

We apply this to $f(x) = \sin x$.

## Compute derivatives of sin x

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

## Plug those derivative values into series formula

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

## Why it works

This polynomial:

- has the same value as $\sin x$ at $x=0$
- has all the same derivatives at $x=0$
- is infinitely differentiable
- converges for all real $x$

Thus the infinite series exactly equals $\sin x$.

## Compact Form

Using index $k$:

$$\sin x = \sum_{k=0}^{\infty} \frac{(-1)^k\,x^{2k+1}}{(2k+1)!}$$

> The series is the unique infinite polynomial that matches the curvature (derivatives) of $\sin x$ at $x=0$ — so as you add more terms, the approximation becomes exact.

← [[General solutions of tan, sin and cos equations]]

## Topics

[[Derivative]] · [[Newton's method]] · [[Taylor series]]
