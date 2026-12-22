---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/4_smoothing_filters.md
part_of: "[[Theory 04 - Smoothing filters]]"
tags: [stork-project/theory, level/1-foundation]
---
# Moving average (MA)

From [[Theory 04 - Smoothing filters]] (section: 2. Moving average (MA))

$$
h[m] = \frac{1}{2k+1}, \quad m = -k..k
\qquad\Rightarrow\qquad
H(e^{j\omega}) = \frac{1}{2k+1}\,\frac{\sin\big((2k+1)\omega/2\big)}{\sin(\omega/2)}
$$

(a periodic sinc, the **Dirichlet kernel**; real because $h$ is symmetric, so
zero phase).
- **Low-pass:** passes slow variation, attenuates fast variation.
- First zero at $\omega = 2\pi/(2k+1)$: for 5 points, a period of 5 samples =
  **25 min** is removed completely.
- Large **side lobes**: some high frequencies leak through with flipped sign.
- **Biased on curves.** For a parabola $x[n] = a n^2$:
  $\frac{1}{5}\sum_{m=-2}^{2} a(n+m)^2 = a n^2 + 2a$, an offset of $+2a$.
  With $a = 0.5$ that is the "+1" bias measured in Day 4.

## Topics

[[Frequency-domain filtering]] · [[Moving average]]
