---
type: concept
level: 1-foundation
subject: Calculus
source: mathematical_concepts/calc_tangent_n_secant_lines.py
tags: [math/calculus, level/1-foundation]
---
# Tangent and secant lines

Map: [[Calculus (map)]] · Source: `mathematical_concepts/calc_tangent_n_secant_lines.py`

![[tangent_secant.png|560]]
*Figure: Secant lines through (1, 1) on f(x) = x² with shrinking step h; their slopes 3.5, 3, 2.5 approach the tangent slope f′(1) = 2.*


*Difference between secant line and tangent line of a function*

The primary difference between a secant line and a tangent line is the number of points at which they intersect a curve.

| | Secant line | Tangent line |
|---|---|---|
| **Intersection points** | Intersects a curve at two or more points. | Touches a curve at exactly one point, known as the point of tangency. |
| **Rate of change** | Represents the average rate of change of the function between the two intersection points. | Represents the instantaneous rate of change of the function at the single point of tangency. |
| **Slope calculation** | The slope is calculated using the standard slope formula: $m = \dfrac{f(x_2) - f(x_1)}{x_2 - x_1}$. | The slope is found by taking the derivative of the function at the point of tangency. |
| **Relationship to calculus** | The concept of a secant line is the foundation for finding the derivative. As the two intersection points of a secant line get closer together, the secant line approaches the tangent line. | The tangent line is a visual representation of the derivative of a function at a specific point. |
| **Purpose** | Used to determine the overall trend or average change over an interval. | Used to determine the direction and "steepness" of the curve at a precise, single point. |

## How they relate to each other

> The slope of the tangent line is the limiting value of the slope of the secant line as one of the intersection points approaches the other. This is fundamental to the definition of a derivative in calculus.

## Topics

[[Derivative]]
