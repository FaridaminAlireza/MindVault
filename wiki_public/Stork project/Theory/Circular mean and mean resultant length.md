---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/1a_proofs_signals_and_geometry.md
part_of: "[[Theory 01a - Proofs for note 1]]"
tags: [stork-project/theory, level/2-core]
---
# Circular mean and mean resultant length

From [[Theory 01a - Proofs for note 1]] (section: 4. Circular mean and mean resultant length)

> **Purpose.** To summarise many turning angles (e.g. "how straight is
> travelling?") we need their average and their spread. Angles wrap around, so
> the ordinary average of the numbers can point the wrong way. This section
> defines the **circular mean** and the **mean resultant length** $\bar R$, which are
> also what the von Mises fits of [[Theory 07 - Statistical classification|note 7]] are built on.

#### Definitions

For angles $\phi_1, \dots, \phi_N$ (here $\phi_i = \phi_{\text{turn},i}$) make unit vectors
$\mathbf v_i = (\cos\phi_i, \sin\phi_i)$ and average them:

$$
\bar{\mathbf u} = \frac1N\sum_i\mathbf v_i = \Big(\frac1N\sum_i\cos\phi_i,\ \frac1N\sum_i\sin\phi_i\Big) = (\bar u_x, \bar u_y).
$$

- **Mean resultant length:** $\bar R = \lVert\bar{\mathbf u}\rVert = \sqrt{\bar u_x^2 + \bar u_y^2}$ (how concentrated the angles are).
- **Mean direction:** $\bar\phi = \operatorname{atan2}(\bar u_y, \bar u_x)$.

![[fig1a_circular_mean.png|492]]

*Figure 1a-5. Left: 179° and −179°; averaging the numbers gives 0° (east,
wrong); averaging the unit vectors gives 180° (west) with $\bar R = 0.99985$.
Centre and right: 12 illustrative angles each (von Mises, κ = 5 and 0.7):
the mean vector (blue) is long when angles agree ($\bar R = 0.922$) and short when
they are spread ($\bar R = 0.223$).*

#### Claim 1: $\bar R$ lies between 0 and 1

$$
0 \le \bar R \le 1, \qquad \bar R = 1 \iff \text{all angles are equal.}
$$

**Proof.**

1. $\bar R \ge 0$ because it is a length.
2. **Triangle inequality** (the length of a sum is at most the sum of the lengths), and each $\lVert\mathbf v_i\rVert = 1$:
   $$\bar R = \frac1N\Big\lVert\sum_i\mathbf v_i\Big\rVert \le \frac1N\sum_i\lVert\mathbf v_i\rVert = \frac1N\cdot N\cdot 1 = 1 .$$
3. Equality in the triangle inequality holds only if all vectors point the
   same way, i.e. all $\phi_i$ are equal (mod $2\pi$). $\blacksquare$

#### Claim 2: the arithmetic mean of angles is wrong

Take 179° and −179°: they are 2° apart, both near 180° (pointing west).

**Arithmetic mean:**

$$
\frac{179° + (-179°)}{2} = 0° \quad\text{(pointing east: wrong).}
$$

**Vector mean:**

$$
\begin{aligned}
\mathbf v_1 &= (\cos179°, \sin179°) = (-0.99985,\ 0.01745),\\
\mathbf v_2 &= (\cos(-179°), \sin(-179°)) = (-0.99985,\ -0.01745),\\
\bar{\mathbf u} &= \Big(\frac{-0.99985 - 0.99985}{2},\ \frac{0.01745 - 0.01745}{2}\Big) = (-0.99985,\ 0),\\
\bar\phi &= \operatorname{atan2}(0, -0.99985) = 180° \ \text{(west) ✓}, \qquad \bar R = 0.99985 \ \text{(tightly clustered).}
\end{aligned}
$$

$\blacksquare$

## Topics

[[Angles and bearings]] · [[Circular statistics]]
