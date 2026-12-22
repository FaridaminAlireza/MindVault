---
type: concept
level: 2-core
subject: Calculus
source: mathematical_concepts/calc_integeration_rules.py
part_of: "[[Integration rules]]"
tags: [math/calculus, level/2-core]
---
# 2D integral numerical example

Part 4 of [[Integration rules]] · Map: [[Calculus (map)]]

> [!abstract] Overview *(added)*
> Small numerical examples of double and triple integrals over rectangles and boxes, computed both exactly and by splitting into cells — to make the definition (sum of value × area or volume over small cells) concrete. Related: [[Geometric meaning of 2D, 3D and 4D integrals]], [[Fubini for separable functions]].

## 2D example (numerical)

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

## 3D example (numerical)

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

← [[Separable integration rule]] · [[Geometric meaning of 2D, 3D and 4D integrals]] →

## Topics

[[Integration]]
