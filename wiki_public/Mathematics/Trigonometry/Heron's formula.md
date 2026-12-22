---
type: concept
level: 1-foundation
subject: Trigonometry
source: mathematical_concepts/trig_herons_formula.py
tags: [math/trigonometry, level/1-foundation]
---
# Heron's formula

Map: [[Trigonometry (map)]] · Source: `mathematical_concepts/trig_herons_formula.py`

> [!warning] Check *(added)*
> Step 3, second line: the second factor should be $(2bc - b^2 - c^2 + a^2)$; it is written $(2bc + b^2 - c^2 + a^2)$. The next line uses the correct form.

In triangle $\triangle ABC$ with sides $a$, $b$, and $c$, let's call

$$s = \frac{a + b + c}{2}$$

**Step 1:** Use cosine formula to calculate $\cos A$:

$$a^2 = b^2 + c^2 - 2bc\cos A \quad\Rightarrow\quad \cos A = \frac{b^2 + c^2 - a^2}{2bc}$$

**Step 2:** Get the value of $\sin A$ from the Pythagoras identity $\sin^2 A + \cos^2 A = 1$:

$$\sin^2 A = 1 - \cos^2 A = (1 + \cos A)(1 - \cos A)$$

**Step 3:** Replace $\cos A$ in step 2 with the formula from step 1:

$$
\begin{aligned}
\sin^2 A &= 1 - \cos^2 A = \left(1 + \frac{b^2 + c^2 - a^2}{2bc}\right)\left(1 - \frac{b^2 + c^2 - a^2}{2bc}\right) \\
&= \left(\frac{2bc + b^2 + c^2 - a^2}{2bc}\right)\left(\frac{2bc + b^2 - c^2 + a^2}{2bc}\right) \\
&= \frac{(2bc + b^2 + c^2 - a^2)(2bc - b^2 - c^2 + a^2)}{4b^2c^2} \\
&= \frac{\left((b + c)^2 - a^2\right)\left(a^2 - (b-c)^2\right)}{4b^2c^2} \\
&= \frac{\big((b + c) + a\big)\big((b + c) - a\big)\big(a + (b-c)\big)\big(a - (b-c)\big)}{4b^2c^2} \\
&= \frac{(b + c + a)(b + c - a)(a + b - c)(a - b + c)}{4b^2c^2} \\
&= \frac{2s\cdot 2(s-a)\cdot 2(s-c)\cdot 2(s-b)}{4b^2c^2} \\
&= \frac{4s(s-a)(s-c)(s-b)}{b^2c^2}
\end{aligned}
$$

Since $\triangle ABC = \tfrac12 bc\sin A$:

$$
\begin{aligned}
\triangle ABC &= \tfrac12 bc\sin A \\
&= \tfrac12 bc\sqrt{\frac{4s(s-a)(s-c)(s-b)}{b^2c^2}} \\
&= \tfrac12 bc\,\frac{\sqrt{4s(s-a)(s-c)(s-b)}}{bc} \\
&= \sqrt{s(s-a)(s-c)(s-b)}
\end{aligned}
$$

$$\boxed{\triangle ABC = \sqrt{s(s-a)(s-c)(s-b)}}$$

This is called **Heron's formula**.
