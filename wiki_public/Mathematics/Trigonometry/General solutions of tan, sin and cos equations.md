---
type: concept
level: 2-core
subject: Trigonometry
source: mathematical_concepts/trig_general_solutions.py
part_of: "[[General solutions of trigonometric equations]]"
tags: [math/trigonometry, level/2-core]
---
# General solutions of tan, sin and cos equations

Part 1 of [[General solutions of trigonometric equations]] · Map: [[Trigonometry (map)]]


*General solutions of $\tan x = \tan\theta$, $\sin x = \sin\theta$, and $\cos x = \cos\theta$*

Equations relating trigonometric functions of two angles, e.g. $\tan x = \tan\theta$, $\sin x = \sin\theta$, $\cos x = \cos\theta$ — all reduce to the idea:

> "angles are equal up to the function's period and its symmetry."

| Equation | General solution ($k$ any integer) |
|---|---|
| $\tan x = \tan\theta$ | $x = \theta + k\pi$ |
| $\sin x = \sin\theta$ | $x = \theta + 2k\pi$ or $x = \pi - \theta + 2k\pi$ |
| $\cos x = \cos\theta$ | $x = \pm\theta + 2k\pi$ |

---

## 1. tan x = tan θ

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

## 2. sin x = sin θ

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

## 3. cos x = cos θ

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

## Extra worked example solving all three for a given θ

Let $\theta = \pi/3$ (60°).

| Equation | General solution | In $[0, 2\pi)$ |
|---|---|---|
| $\tan x = \tan(\pi/3)$ | $x = \pi/3 + k\pi$ | $x = \pi/3,\ 4\pi/3$ |
| $\sin x = \sin(\pi/3)$ | $x = \pi/3 + 2k\pi$ or $x = \pi - \pi/3 + 2k\pi = 2\pi/3 + 2k\pi$ | $x = \pi/3,\ 2\pi/3$ |
| $\cos x = \cos(\pi/3)$ | $x = \pi/3 + 2k\pi$ or $x = -\pi/3 + 2k\pi = 5\pi/3 + 2(k-1)\pi$ | $x = \pi/3,\ 5\pi/3$ |

[[How calculators solve trigonometric equations]] →
