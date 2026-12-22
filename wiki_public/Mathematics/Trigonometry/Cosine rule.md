---
type: concept
level: 1-foundation
subject: Trigonometry
source: mathematical_concepts/trig_cosine_formula.py
tags: [math/trigonometry, level/1-foundation]
---
# Cosine rule

Map: [[Trigonometry (map)]] · Source: `mathematical_concepts/trig_cosine_formula.py`

![[cosine_rule.png|560]]
*Figure: The cosine rule: with sides a = 3.61, b = 2.73 and included angle C = 76.8°, c² = a² + b² − 2ab cos C gives c = 4.00. For C = 90° it reduces to Pythagoras.*


*The cosine formula for a triangle*

We consider the two cases of an acute-angled triangle and an obtuse-angled triangle.

## Case 1: acute-angled triangle

Let's take $\triangle ABC$, angles $A, B, C$ and opposite sides of angles $a, b, c$.

From vertex $A$ draw a vertical line that intercepts the base $a$. Call the interception point $D$, $AD$ as $h$ and $CD$ as $x$.

**Using Pythagoras's theorem in $\triangle ACD$:**

$$b^2 = h^2 + x^2 \quad\Rightarrow\quad \text{eq1)}\ \ h^2 = b^2 - x^2$$

**Using Pythagoras's theorem in $\triangle ADB$:**

$$c^2 = h^2 + (a - x)^2 = h^2 + a^2 + x^2 - 2ax$$

$$\text{eq2)}\ \ h^2 = c^2 - a^2 - x^2 + 2ax$$

Equating $h^2$ for the two equations gives:

$$b^2 - x^2 = c^2 - a^2 - x^2 + 2ax \quad\Rightarrow\quad c^2 = a^2 + b^2 - 2ax$$

$$\cos C = x/b \quad\Rightarrow\quad x = b\cos C$$

$$\Rightarrow c^2 = a^2 + b^2 - 2ab\cos C$$

## Case 2: obtuse-angled triangle

Let's take $\triangle ABC$, angles $A, B, C$ (where $C > 90°$) and opposite sides of angles $a, b, c$.

From vertex $A$ draw a vertical line that intercepts the continuation of base $a$. Call the interception point $D$, $AD$ as $h$ and $CD$ as $x$.

**From Pythagoras's theorem in $\triangle ADC$:**

$$h^2 + x^2 = b^2 \quad\Rightarrow\quad \text{eq1)}\ \ h^2 = b^2 - x^2$$

**From Pythagoras's theorem in $\triangle ADB$:**

$$h^2 + (x+a)^2 = c^2 \quad\Rightarrow\quad h^2 + x^2 + a^2 + 2ax = c^2$$

$$\text{eq2)}\ \ h^2 = c^2 - x^2 - a^2 - 2ax$$

Equating the two expressions gives:

$$b^2 - x^2 = c^2 - x^2 - a^2 - 2ax \quad\Rightarrow\quad c^2 = a^2 + b^2 + 2ax$$

$$\cos(180° - C) = x/b \quad\Rightarrow\quad x = b\cos(180° - C)$$

And we know that $\cos(180° - C) = -\cos C$:

$$\Rightarrow c^2 = a^2 + b^2 - 2ab\cos C$$

This is called the **cosine formula**.

---

This can be written similarly for the other two vertices:

$$
\begin{aligned}
a^2 &= b^2 + c^2 - 2bc\cos A \\
b^2 &= a^2 + c^2 - 2ac\cos B \\
c^2 &= a^2 + b^2 - 2ab\cos C
\end{aligned}
$$
