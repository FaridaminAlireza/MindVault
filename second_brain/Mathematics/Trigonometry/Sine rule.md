---
type: concept
subject: Trigonometry
---
# Sine rule

Index: [[Mathematics/Trigonometry/index|Trigonometry]]

![[sine_rule.png|520]]
*Figure: The sine rule: dropping the height h₁ from A gives h₁ = c sin B = b sin C. For this triangle (a = 4.00, b = 3.82, c = 2.86) all three ratios side / sine of opposite angle equal 4.21.*

## Key idea

*The sine formula of triangles*

Let's take $\triangle ABC$, angles $A, B, C$ and opposite sides of angles $a, b, c$.

**From vertex A** draw a vertical line that intercepts the base $a$ or its extent. Call the interception point $D$ and $AD$ as $h_1$.

- $\sin B = h_1/c \Rightarrow h_1 = \sin B \cdot c$
  - **eq1)** area of $\triangle ABC = \tfrac12(\sin B \cdot c)\cdot a$
- $\sin C = h_1/b \Rightarrow h_1 = \sin C \cdot b$
  - **eq2)** area of $\triangle ABC = \tfrac12(\sin C \cdot b)\cdot a$

**Now from vertex B** draw a vertical line that intercepts the base $b$ or its extent. Call the interception point $E$ and $BE$ as $h_2$.

- $\sin A = h_2/c \Rightarrow h_2 = \sin A \cdot c$
  - **eq3)** area of $\triangle ABC = \tfrac12(\sin A \cdot c)\cdot b$

**Putting the three equations together:**

| | |
|---|---|
| eq1) | area of $\triangle ABC = \tfrac12(\sin B \cdot c)\cdot a$ |
| eq2) | area of $\triangle ABC = \tfrac12(\sin C \cdot b)\cdot a$ |
| eq3) | area of $\triangle ABC = \tfrac12(\sin A \cdot c)\cdot b$ |

$$\tfrac12(\sin B \cdot c)\cdot a = \tfrac12(\sin C \cdot b)\cdot a = \tfrac12(\sin A \cdot c)\cdot b$$

Dividing the equations over $\tfrac12 abc$ gives:

$$\boxed{\frac{\sin B}{b} = \frac{\sin C}{c} = \frac{\sin A}{a}}$$

This is called the **sine formula** of triangles, or the sine formula.
