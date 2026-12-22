---
type: concept
level: 1-foundation
subject: Trigonometry
source: mathematical_concepts/trig_circumcircle_rule.py
tags: [math/trigonometry, level/1-foundation]
---
# Circumcircle rule

Map: [[Trigonometry (map)]] · Source: `mathematical_concepts/trig_circumcircle_rule.py`


The **circumcircle** of $\triangle ABC$ is a circle that passes through each vertex of $\triangle ABC$.

Let the center of this circumcircle be $O$, and the radius be $R$.

In order to calculate $R$, we draw a perpendicular line from the center $O$ on the side $BC$, and name the intercepted point on $BC$ as $N$.

Since $BOC$ is an isosceles triangle, as two of its sides are $R$, the line $ON$ bisects the base $BC$.

$\angle BOC$ is an angle at the center of the circle, and makes the same arc $BC$ as $\angle BAC$. Therefore

$$\angle BOC = 2\angle A \quad \text{and} \quad \angle BON = \angle A$$

→ In triangle $BON$:

$$\sin A = \frac{\tfrac12 a}{R} \quad\Rightarrow\quad 2R = \frac{a}{\sin A}$$

The right hand side of this equation also occurs in the sine formula.

$$\boxed{2R = \frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C}}$$

> In fact the sine formula itself can be derived by extending the proof for side $a$ ($2R = a/\sin A$) for the other two sides of the triangle ($b$ and $c$):
> $$2R = \frac{b}{\sin B} \quad \text{and} \quad 2R = \frac{c}{\sin C}$$
