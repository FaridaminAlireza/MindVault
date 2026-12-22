---
type: concept
level: 2-core
subject: Calculus
source: mathematical_concepts/calc_tylers_and_Maclaurin_series.ipynb
tags: [math/calculus, level/2-core]
---
# Taylor and Maclaurin series

Map: [[Calculus (map)]] · Source: `mathematical_concepts/calc_tylers_and_Maclaurin_series.ipynb`

![[taylor_sin.png|560]]
*Figure: Maclaurin polynomials of sin x of degree 1, 3, 5 and 7: the approximation is exact at 0 and improves away from it as terms are added.*

> [!abstract] Overview *(added)*
> A **Taylor series** writes a smooth function as an infinite polynomial around a point $a$: $f(x) = \sum_n \frac{f^{(n)}(a)}{n!}(x-a)^n$; with $a = 0$ it is called a **Maclaurin series**. This note covers convergent and divergent series, the binomial expansion and the series for $\sin$ and $\cos$. Related: [[Taylor expansion (code)]], [[Taylor series and the max-min test]].

> [!warning] Check *(added)*
> Maclaurin step: after putting $x = 0$, the series should be in $x$: $f(x) = f(0) + x f'(0) + \frac{x^2}{2!}f''(0) + \dots$ (the $\Sigma$ form on the next line is right). Also, putting $h = 0$ gives $f'(x) = A_1$, $f''(x) = 2A_2$, …, not $f'(x+h)$.

## Divergent and Convergent Series

1. **Convergent Series:** $S_n$ approaches a finite limit when $n \to \infty$
2. **Divergent Series:** $S_n$ approaches infinity when $n \to \infty$

## Binomial expansion

$f(x+h)$ can be expanded in a series of ascending powers of $h$. Such an expansion is not possible for all functions, and there are limitations to the applications of the method.

$$f(x+h) = f(x) + \frac{h}{1!}f'(x) + \frac{h^2}{2!}f''(x) + \frac{h^3}{3!}f'''(x) + \dots + \frac{h^n}{n!}f^{(n)}(x) + \dots$$

**Assumptions:**

1. Any function is being capable of expanded with the above form.
2. The series is convergent
3. The successive derivatives $f'(x), f''(x), f'''(x), \dots, f^{(n)}(x)$ all exist.

### Proof

Assume that $f(x+h)$ can be expanded as

$$f(x+h) = A_0 + A_1h + A_2h^2 + A_3h^3 + \dots$$

where the coefficients $A_0, A_1, A_2, \dots$ are functions of $x$ but do not contain $h$.

Let $h = 0$. Then on substitution, $A_0 = f(x)$.

Since the above expansion is an identity (holds true for all values of the variable(s) in its domain), you can assume that if you differentiate both sides with respect to $h$, keeping $x$ constant, the result in each case will be another identity. Repeating the process:

$$
\begin{aligned}
f'(x+h) &= A_1 + 2A_2h + 3A_3h^2 + 4A_4h^3 + \dots \\
f''(x+h) &= 2A_2 + 3 \cdot 2A_3h + 4 \cdot 3A_4h^2 + \dots \\
f'''(x+h) &= 3 \cdot 2A_3 + 4 \cdot 3 \cdot 2A_4 + \dots \\
&\ \ \vdots
\end{aligned}
$$

Putting $h = 0$ results in

$$f'(x+h) = A_1, \qquad f''(x+h) = 2A_2, \qquad f'''(x+h) = 3 \cdot 2A_3, \qquad \dots$$

Which leads:

$$A_1 = f'(x), \qquad A_2 = \frac{f''(x)}{2!}, \qquad A_3 = \frac{f'''(x)}{3!}, \qquad \dots, \qquad A_n = \frac{f^{(n)}(x)}{n!}$$

Substituting the coefficients in the equation leads to the **Taylor's expansion**:

$$f(x+h) = f(x) + \frac{h}{1!}f'(x) + \frac{h^2}{2!}f''(x) + \frac{h^3}{3!}f'''(x) + \dots + \frac{h^n}{n!}f^{(n)}(x) + \dots$$

### Maclaurin's series

Maclaurin's series is a special case of Taylor's series. It can be obtained by putting $x = 0$, and then, for convenience, replacing $h$ by $x$. This is possible since Taylor's expansion is true for all values of $x$ and $h$. Therefore, let $x=0$ and replace $x$ by $h$:

$$f(x) = f(0) + \frac{h}{1!}f'(0) + \frac{h^2}{2!}f''(0) + \frac{h^3}{3!}f'''(0) + \dots + \frac{h^n}{n!}f^{(n)}(0) + \dots$$

$$f(x) = \sum_{n=0}^{\infty} \frac{f^{(n)}(0)}{n!}x^n$$

---

## Sine and Cosine Using Taylor (Maclaurin) Series

### Derivation of sin(x)

**Step 1: Derivatives of $\sin(x)$**

$$
\begin{aligned}
f(x) &= \sin(x) \\
f'(x) &= \cos(x) \\
f''(x) &= -\sin(x) \\
f'''(x) &= -\cos(x) \\
f^{(4)}(x) &= \sin(x) \quad \text{(and so on)}
\end{aligned}
$$

**Step 2: Evaluate at $x = 0$**

$$
\begin{aligned}
f(0) &= 0 \\
f'(0) &= 1 \\
f''(0) &= 0 \\
f'''(0) &= -1 \\
f^{(4)}(0) &= 0 \\
f^{(5)}(0) &= 1 \\
&\ \ \cdots
\end{aligned}
$$

**Step 3: Plug into the Taylor series**

$$\sin(x) = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \frac{x^7}{7!} + \cdots = \sum_{n=0}^{\infty} \frac{(-1)^n x^{2n+1}}{(2n+1)!}$$

This is the Taylor series expansion of $\sin(x)$.

---

### Derivation of cos(x)

**Step 1: Derivatives of $\cos(x)$**

$$
\begin{aligned}
f(x) &= \cos(x) \\
f'(x) &= -\sin(x) \\
f''(x) &= -\cos(x) \\
f'''(x) &= \sin(x) \\
f^{(4)}(x) &= \cos(x) \quad \text{(and so on)}
\end{aligned}
$$

**Step 2: Evaluate at $x = 0$**

$$
\begin{aligned}
f(0) &= 1 \\
f'(0) &= 0 \\
f''(0) &= -1 \\
f'''(0) &= 0 \\
f^{(4)}(0) &= 1 \\
&\ \ \cdots
\end{aligned}
$$

**Step 3: Plug into the Taylor series**

$$\cos(x) = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \frac{x^6}{6!} + \cdots = \sum_{n=0}^{\infty} \frac{(-1)^n x^{2n}}{(2n)!}$$

This is the Taylor series expansion of $\cos(x)$.

> These series are fundamental for defining trigonometric functions analytically and for proving Euler's formula.

---

## Why Do Taylor Series for Sine and Cosine Work for All x?

Even though the Taylor (Maclaurin) series for $\sin(x)$ and $\cos(x)$ are centered at $x = 0$, they still represent the functions correctly for **all** real numbers $x$.

This means the Maclaurin series

$$\sin(x) = \sum_{n=0}^{\infty} \frac{(-1)^n x^{2n+1}}{(2n+1)!}, \qquad \cos(x) = \sum_{n=0}^{\infty} \frac{(-1)^n x^{2n}}{(2n)!}$$

are not just local approximations — they converge to the exact values of $\sin(x)$ and $\cos(x)$ for all $x \in \mathbb{R}$.

### Visual Explanation

Below is a plot showing how the Taylor series approximations for $\sin(x)$ and $\cos(x)$ improve as more terms are added.

- Near $x = 0$: even a few terms give great accuracy.
- Farther from 0: more terms are needed, but the series continues to converge.
- At 10 terms: the approximation is very close to the actual function even for large $x$.

This confirms that the series expansions truly represent the full functions.

## Code

```python
import numpy as np
import matplotlib.pyplot as plt


A = 1 # Amplitude
f = 2 # Frequency in Hz

T = 1 / f # Period (time for one complete cycle)
t = np.linspace(0, 2*T, 1000)  # Time array for 2 periods



plt.figure(figsize=(10, 6))
plt.subplot(2, 1, 1)

Phi = 0  # Phase in radians
sine_wave = A * np.sin(2 * np.pi * f * t + Phi)
plt.plot(t, sine_wave, label=f"Sine wave, Frequency={f} Hz, Phase={Phi} rad")

Phi = np.pi/2
sine_wave = A * np.sin(2 * np.pi * f * t + Phi)
plt.plot(t, sine_wave, label=f"Sine wave, Frequency={f} Hz, Phase={Phi} rad")

plt.title("Sine Wave")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.legend()


plt.subplot(2, 1, 2)

Phi = 0
cosine_wave = A * np.cos(2 * np.pi * f * t + Phi)
plt.plot(t, cosine_wave, label=f"Cosine wave, Frequency={f} Hz, Phase={Phi} rad")

Phi = np.pi/2
cosine_wave = A * np.cos(2 * np.pi * f * t + Phi)
plt.plot(t, cosine_wave, label=f"Cosine wave, Frequency={f} Hz, Phase={Phi} rad")

plt.title("Cosine Wave")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.legend()

plt.tight_layout()
plt.show()
```

## Topics

[[Derivative]] · [[Taylor series]]
