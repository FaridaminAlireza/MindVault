---
type: concept
level: 2-core
subject: Trigonometry
source: mathematical_concepts/trig_compound_angles.py
part_of: "[[Compound angles]]"
tags: [math/trigonometry, level/2-core]
---
# Compound angle formulas

Part 1 of [[Compound angles]] · Map: [[Trigonometry (map)]]


*Compound Angles in Trigonometry*

## 1. Introduction

A compound angle is an angle formed by combining two angles, usually represented as $(A + B)$ or $(A - B)$.

Trigonometric functions such as sine, cosine, and tangent have **compound angle formulas** that allow us to calculate values for combined angles using known values of individual angles.

These identities are very important in geometry, physics, and simplifying trigonometric expressions.

---

## 2. Important Rules (Formulas) for Compound Angles

| | Sum | Difference |
|---|---|---|
| **Sine** | $\sin(A + B) = \sin A\cos B + \cos A\sin B$ | $\sin(A - B) = \sin A\cos B - \cos A\sin B$ |
| **Cosine** | $\cos(A + B) = \cos A\cos B - \sin A\sin B$ | $\cos(A - B) = \cos A\cos B + \sin A\sin B$ |
| **Tangent** | $\tan(A + B) = \dfrac{\tan A + \tan B}{1 - \tan A\tan B}$ | $\tan(A - B) = \dfrac{\tan A - \tan B}{1 + \tan A\tan B}$ |

---

## 3. Proof of Cosine Compound Rule

We prove:

$$\cos(A + B) = \cos A\cos B - \sin A\sin B$$

**Proof using unit circle and geometry.** Consider two points on the unit circle:

- $P$ at angle $A$ → $(\cos A, \sin A)$
- $Q$ at angle $B$ → $(\cos B, \sin B)$

Now rotate point $Q$ by angle $A$ to get the point representing angle $(A + B)$. Rotation formula:

$$x' = x\cos A - y\sin A, \qquad y' = x\sin A + y\cos A$$

Substitute $Q = (\cos B, \sin B)$:

New x-coordinate $= \cos B\cos A - \sin B\sin A$

But this x-coordinate equals $\cos(A + B)$. Thus:

$$\cos(A + B) = \cos A\cos B - \sin A\sin B \qquad \text{Q.E.D.}$$

---

## 4. Proof of Sine Compound Rule

Using the same rotation:

New y-coordinate $= \cos B\sin A + \sin B\cos A$

This y-value equals $\sin(A + B)$. Thus:

$$\sin(A + B) = \sin A\cos B + \cos A\sin B \qquad \text{Q.E.D.}$$

---

## 5. Example Calculations

**Example 1: Find sin(75°)**

Break 75° into known angles: $75° = 45° + 30°$. Apply formula:

$$
\begin{aligned}
\sin(75°) &= \sin(45° + 30°) = \sin45°\cos30° + \cos45°\sin30° \\
&= (\sqrt2/2)(\sqrt3/2) + (\sqrt2/2)(1/2) \\
&= \sqrt6/4 + \sqrt2/4 = \frac{\sqrt6 + \sqrt2}{4}
\end{aligned}
$$

**Example 2: Find cos(15°)**

$15° = 45° - 30°$

$$
\begin{aligned}
\cos(15°) &= \cos(45° - 30°) = \cos45°\cos30° + \sin45°\sin30° \\
&= (\sqrt2/2)(\sqrt3/2) + (\sqrt2/2)(1/2) \\
&= \sqrt6/4 + \sqrt2/4 = \frac{\sqrt6 + \sqrt2}{4}
\end{aligned}
$$

**Example 3: Find tan(75°)**

$$
\begin{aligned}
\tan(75°) &= \tan(45° + 30°) = \frac{\tan45° + \tan30°}{1 - \tan45°\tan30°} \\
&= \frac{1 + 1/\sqrt3}{1 - (1)(1/\sqrt3)} = \frac{(\sqrt3 + 1)/\sqrt3}{(\sqrt3 - 1)/\sqrt3}
\end{aligned}
$$

Cancel $\sqrt3$ in denominator:

$$= \frac{\sqrt3 + 1}{\sqrt3 - 1}$$

(Optionally rationalize denominator)

---

## 6. Summary

Compound angle rules help calculate trigonometric values of angles not on standard charts. They are essential for:

- Simplifying trigonometric expressions
- Analytical geometry and vectors
- Complex numbers and wave addition problems

[[Compound angles - proof for restricted angles]] →

## Topics

[[Rotation]]
