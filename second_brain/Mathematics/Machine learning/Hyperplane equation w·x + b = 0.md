---
type: concept
level: 2-core
subject: Machine learning
source: mathematical_concepts/ML_support_vector_machines.py
part_of: "[[Support vector machines]]"
tags: [math/machine-learning, level/2-core]
---
# Hyperplane equation w·x + b = 0

Part 3 of [[Support vector machines]] · Map: [[Machine learning (map)]]


*Understanding $w \cdot x + b = 0$*

## 1) Starting point: the familiar 2D line

- In two dimensions, a line is commonly written as:
  $$y = ax + b$$
  where:
  - $a$ = slope (how steep the line is)
  - $b$ = y-intercept (where the line crosses the y-axis)
- This formula is intuitive when you think of $x$ as the input and $y$ as the output.
- But it only works for 2D $(x, y)$ and expresses $y$ explicitly in terms of $x$.

## 2) Limitations of y = ax + b

- It assumes one variable is dependent ($y$) and the other is independent ($x$).
- It cannot describe vertical lines like $x$ = constant, because that would require infinite slope ($a \to \infty$).
- It does not generalize naturally to higher dimensions.
- For example, in 3D $(x, y, z)$, there is no single dependent variable — a plane involves all three coordinates.

## 3) General geometric form

- The general equation of a line (in 2D) or a plane (in 3D) is based on the **dot product**.
- For any dimension, the equation
  $$w \cdot x + b = 0$$
  defines a **hyperplane**.
  - In 2D, this represents a line.
  - In 3D, this represents a plane.
  - In nD, this represents an $(n-1)$-dimensional flat surface (a hyperplane).

## 4) Understanding the notation

- $w = (w_1, w_2, \dots, w_n)$ is a vector called the **normal vector** of the hyperplane. It points perpendicular to the surface.
- $x = (x_1, x_2, \dots, x_n)$ is a point (or variable) in the same space.
- The dot product $w \cdot x = w_1x_1 + w_2x_2 + \dots + w_nx_n$ gives a scalar.
- $b$ is a bias or offset term (it shifts the hyperplane away from the origin).

## 5) Why w·x + b = 0 defines a hyperplane

- The equation says: all points $x$ that make $w \cdot x + b = 0$ lie on the surface.
- For points $x$ where $w \cdot x + b > 0$, they lie on one side of the plane.
- For points where $w \cdot x + b < 0$, they lie on the opposite side.
- The vector $w$ determines the **orientation** of the plane.
- The value of $b$ determines the **position** (shift from origin).

## 6) How it relates to y = ax + b in 2D

- Let's write $w = (w_1, w_2)$ and $x = (x_1, x_2) = (x, y)$.
- Then the equation $w \cdot x + b = 0$ becomes:
  $$w_1x + w_2y + b = 0$$
- Solving for $y$ gives:
  $$y = -\frac{w_1}{w_2}x - \frac{b}{w_2}$$
- This is exactly the same as $y = ax + b$ form, where $a = -w_1/w_2$ and intercept $= -b/w_2$.
- So $w \cdot x + b = 0$ is a more **general** and **symmetric** representation.
- It can easily handle vertical lines (when $w_2 = 0$) and higher-dimensional analogues.

## 7) Geometric interpretation

- The shortest distance from the origin to the hyperplane $w \cdot x + b = 0$ is $|b|/\|w\|$.
- The normal vector $w$ shows the direction perpendicular to the plane.
- Every point $x$ on the plane satisfies the same dot-product relationship with $w$.

## 8) Why this matters in machine learning and geometry

- In ML, equations like $w \cdot x + b = 0$ describe decision boundaries in classifiers (e.g., logistic regression, SVMs).
- The sign of $(w \cdot x + b)$ tells which class a point belongs to:
  - +1 side if $w \cdot x + b > 0$
  - −1 side if $w \cdot x + b < 0$
- It's powerful because it works in any number of dimensions without special cases.

## Summary

- $y = ax + b$ is a special case of $w \cdot x + b = 0$ in 2D.
- $w \cdot x + b = 0$ generalizes the idea of a line to any number of dimensions.
- It defines a hyperplane using vector geometry rather than slope–intercept form.

← [[Linear SVM derivation]]

## Topics

[[Dot product]] · [[Hyperplane]] · [[Kernels and SVM]]
