---
type: concept
level: 2-core
subject: Calculus
source: mathematical_concepts/calc_integeration_graphical_analogy.py
part_of: "[[Picturing higher-dimensional integrals]]"
tags: [math/calculus, level/2-core]
---
# 4D integral numerical example

Part 2 of [[Picturing higher-dimensional integrals]] · Map: [[Calculus (map)]]


*A concrete 4D numerical example using a simple function and time slices*

---

## Setup (4D integral over space + time)

Let:

- $x \in [0, 1]$, $y \in [0, 2]$, $z \in [0, 3]$ (space)
- $t \in [0, 2]$ (time)

Define a separable function:

$$G(x, y, z, t) = f_1(x)\, f_2(y)\, f_3(z)\, f_4(t)$$

with

- $f_1(x) = x + 1$
- $f_2(y) = y$
- $f_3(z) = 2z$
- $f_4(t) = t + 1$

So the 4D integral is:

$$I_4 = \iiint\!\!\int G(x, y, z, t)\,dx\,dy\,dz\,dt = \left(\int_0^1 f_1(x)\,dx\right)\left(\int_0^2 f_2(y)\,dy\right)\left(\int_0^3 f_3(z)\,dz\right)\left(\int_0^2 f_4(t)\,dt\right)$$

---

## Step 1 — compute each 1D integral

1. $\displaystyle\int_0^1 f_1(x)\,dx = \int_0^1 (x+1)\,dx = \left[\tfrac{x^2}{2} + x\right]_0^1 = \tfrac12 + 1 = \tfrac32 = 1.5$
2. $\displaystyle\int_0^2 f_2(y)\,dy = \int_0^2 y\,dy = \left[\tfrac{y^2}{2}\right]_0^2 = 4/2 = 2$
3. $\displaystyle\int_0^3 f_3(z)\,dz = \int_0^3 2z\,dz = \left[z^2\right]_0^3 = 9 - 0 = 9$
4. $\displaystyle\int_0^2 f_4(t)\,dt = \int_0^2 (t+1)\,dt = \left[\tfrac{t^2}{2} + t\right]_0^2 = 2 + 2 = 4$

---

## Step 2 — multiply the results

$$I_4 = 1.5 \cdot 2 \cdot 9 \cdot 4$$

- $1.5 \cdot 2 = 3$
- $3 \cdot 9 = 27$
- $27 \cdot 4 = 108$

---

## Interpretation

- Each time slice $t \in [0,2]$ represents a 3D "volume":
  $$\iiint f_1(x) f_2(y) f_3(z)\,dx\,dy\,dz = 1.5 \cdot 2 \cdot 9 = 27$$
- Multiplying by $\int f_4(t)\,dt = 4$ sums all slices over time.
- So the total 4D integral $I_4 = 108$ represents the accumulated quantity over space and time.

---

## Key takeaway

- You can always separate integrals for independent variables (here $x, y, z, t$) using the rule:
  $$\left(\int f_1(x)\,dx\right)\left(\int f_2(y)\,dy\right)\left(\int f_3(z)\,dz\right)\left(\int f_4(t)\,dt\right) = \iiint\!\!\int f_1(x) f_2(y) f_3(z) f_4(t)\,dx\,dy\,dz\,dt$$
- **Geometrically:** imagine 3D volume slices at each time, then sum over time → total accumulated quantity.

← [[Integrals as a word diagram]] · [[Picturing a 4D integral]] →

## Topics

[[Integration]]
