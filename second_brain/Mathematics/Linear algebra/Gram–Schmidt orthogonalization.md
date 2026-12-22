---
type: concept
level: 2-core
subject: Linear algebra
source: mathematical_concepts/linalg_orthogonal_matrices.py
part_of: "[[Orthogonal matrices]]"
tags: [math/linear-algebra, level/2-core]
---
# Gram–Schmidt orthogonalization

Part 2 of [[Orthogonal matrices]] · Map: [[Linear algebra (map)]]

![[gram_schmidt.png|560]]
*Figure: One Gram–Schmidt step: remove from v₂ its projection onto u₁; what remains, u₂, is orthogonal to u₁ (normalise both to get an orthonormal basis).*


*Gram-Schmidt Orthogonalization*

## Prerequisites

Before understanding Gram-Schmidt, you should be familiar with:

1. **Vectors:** Concept of a vector in $\mathbb{R}^n$ (e.g., $[1, 2, 3]$).
2. **Vector operations:** Vector addition, scalar multiplication.
3. **Dot product:** For vectors $u$ and $v$ in $\mathbb{R}^n$: $u \cdot v = \sum u_i v_i$
4. **Norm (length) of a vector:** $\|v\| = \sqrt{v \cdot v}$
5. **Linear independence:** A set of vectors $\{v_1, v_2, \dots, v_n\}$ is linearly independent if no vector can be written as a linear combination of the others.

---

## Purpose of Gram-Schmidt

Given a set of linearly independent vectors $\{v_1, v_2, \dots, v_n\}$, Gram-Schmidt produces an orthogonal (or orthonormal) set $\{u_1, u_2, \dots, u_n\}$ that spans the same space:

- **Orthogonal:** $u_i \cdot u_j = 0$ for $i \ne j$
- **Orthonormal:** $u_i \cdot u_j = 0$ for $i \ne j$ and $\|u_i\| = 1$

---

## Gram-Schmidt Procedure

**Step 1: Start with the first vector.** Set $u_1 = v_1$

**Step 2: Orthogonalize the next vector.** For $v_2$:

$$u_2 = v_2 - \operatorname{proj}_{u_1}(v_2), \qquad \operatorname{proj}_{u_1}(v_2) = \frac{v_2 \cdot u_1}{u_1 \cdot u_1}\, u_1$$

**Step 3: Repeat for subsequent vectors.** For $v_3$:

$$u_3 = v_3 - \operatorname{proj}_{u_1}(v_3) - \operatorname{proj}_{u_2}(v_3), \qquad \operatorname{proj}_{u_i}(v_3) = \frac{v_3 \cdot u_i}{u_i \cdot u_i}\, u_i$$

**Step 4: (Optional) Normalize to get orthonormal vectors.**

$$e_i = \frac{u_i}{\|u_i\|}$$

---

## Example

Let's orthonormalize the following set of 2D vectors: $v_1 = [1, 1]$, $v_2 = [1, 0]$

**Step 1: Start with $u_1$.** $u_1 = v_1 = [1, 1]$

**Step 2: Orthogonalize $v_2$.** $\operatorname{proj}_{u_1}(v_2) = \frac{v_2 \cdot u_1}{u_1 \cdot u_1}\, u_1$

- $v_2 \cdot u_1 = (1\cdot1 + 0\cdot1) = 1$
- $u_1 \cdot u_1 = (1\cdot1 + 1\cdot1) = 2$
- $\operatorname{proj}_{u_1}(v_2) = (1/2) \cdot [1, 1] = [0.5, 0.5]$

$$u_2 = v_2 - \operatorname{proj}_{u_1}(v_2) = [1, 0] - [0.5, 0.5] = [0.5, -0.5]$$

**Step 3: Normalize to get orthonormal vectors.**

- $e_1 = u_1 / \|u_1\| = [1, 1] / \sqrt{1^2 + 1^2} = [1, 1] / \sqrt{2} = [0.707, 0.707]$
- $e_2 = u_2 / \|u_2\| = [0.5, -0.5] / \sqrt{0.5^2 + (-0.5)^2} = [0.5, -0.5] / \sqrt{0.5} = [0.707, -0.707]$

**Result:**

- Orthogonal vectors: $u_1 = [1, 1]$, $u_2 = [0.5, -0.5]$
- Orthonormal vectors: $e_1 = [0.707, 0.707]$, $e_2 = [0.707, -0.707]$

---

## Example in 3D

$v_1 = [1, 1, 0]$, $v_2 = [1, 0, 1]$, $v_3 = [0, 1, 1]$

**Step 1:** $u_1 = v_1 = [1, 1, 0]$

**Step 2:** $u_2 = v_2 - \operatorname{proj}_{u_1}(v_2)$

- $v_2 \cdot u_1 = 1\cdot1 + 0\cdot1 + 1\cdot0 = 1$
- $u_1 \cdot u_1 = 1^2 + 1^2 + 0^2 = 2$
- $\operatorname{proj}_{u_1}(v_2) = (1/2) \cdot [1, 1, 0] = [0.5, 0.5, 0]$
- $u_2 = [1, 0, 1] - [0.5, 0.5, 0] = [0.5, -0.5, 1]$

**Step 3:** $u_3 = v_3 - \operatorname{proj}_{u_1}(v_3) - \operatorname{proj}_{u_2}(v_3)$

- $\operatorname{proj}_{u_1}(v_3) = \frac{v_3 \cdot u_1}{u_1 \cdot u_1}\, u_1$
  - $v_3 \cdot u_1 = 0\cdot1 + 1\cdot1 + 1\cdot0 = 1$
  - $\operatorname{proj}_{u_1}(v_3) = (1/2) \cdot [1, 1, 0] = [0.5, 0.5, 0]$
- $\operatorname{proj}_{u_2}(v_3) = \frac{v_3 \cdot u_2}{u_2 \cdot u_2}\, u_2$
  - $v_3 \cdot u_2 = 0\cdot0.5 + 1\cdot(-0.5) + 1\cdot1 = -0.5 + 1 = 0.5$
  - $u_2 \cdot u_2 = 0.5^2 + (-0.5)^2 + 1^2 = 0.25 + 0.25 + 1 = 1.5$
  - $\operatorname{proj}_{u_2}(v_3) = (0.5 / 1.5) \cdot [0.5, -0.5, 1] = (1/3) \cdot [0.5, -0.5, 1] = [0.1667, -0.1667, 0.3333]$
- $u_3 = v_3 - \operatorname{proj}_{u_1}(v_3) - \operatorname{proj}_{u_2}(v_3) = [0, 1, 1] - [0.5, 0.5, 0] - [0.1667, -0.1667, 0.3333]$
- $u_3 = [-0.6667, 0.6667, 0.6667]$

**Step 4:** Normalize to get orthonormal vectors $e_1, e_2, e_3$.

---

## In Summary

- Gram-Schmidt takes linearly independent vectors and makes them orthogonal/orthonormal.
- It uses projection subtraction repeatedly.
- Orthonormal sets are extremely useful in QR decomposition, eigenvector computations, and numerical linear algebra.

← [[Orthogonal matrices - definition and properties]]

## Topics

[[Orthogonality]] · [[QR and Gram–Schmidt]] · [[Span and rank (topic)]]
