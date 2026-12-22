---
type: concept
level: 1-foundation
subject: Linear algebra
source: mathematical_concepts/linalg_span_and_rank.py
part_of: "[[Span and rank]]"
tags: [math/linear-algebra, level/1-foundation]
---
# The zero vector

Part 3 of [[Span and rank]] · Map: [[Linear algebra (map)]]

> [!abstract] Overview *(added)*
> The **zero vector** $\mathbf{0}$ has every component equal to 0. It is the identity for vector addition ($\mathbf{v} + \mathbf{0} = \mathbf{v}$), it belongs to every subspace, and it has no direction. Because of that, any set of vectors that contains $\mathbf{0}$ is linearly dependent (see [[Span, rank and linear independence]]).

## Zero vector

A **zero vector** is the vector whose all components are zero.

- In $\mathbb{R}^2$ → $(0, 0)$
- In $\mathbb{R}^3$ → $(0, 0, 0)$
- In general, in $\mathbb{R}^n$ → $(0, 0, 0, \dots, 0)$

It is usually denoted as $\mathbf{0}$ or $\vec{0}$.

**Mathematically:** If $v = (v_1, v_2, \dots, v_n)$, then

$$v = 0 \iff v_1 = v_2 = \dots = v_n = 0$$

## Properties

1. **Additive Identity:** For any vector $v$, $\ v + 0 = v$. The zero vector acts like "0" does for real numbers.
2. **Scalar Multiplication:** For any scalar $c$, $\ c \cdot 0 = 0$.
3. **Zero Magnitude:** The zero vector has length (or magnitude) 0: $\ \|0\| = 0$.
4. **Not Directional:** Unlike other vectors, the zero vector has no direction, only a magnitude of zero.
5. **Belongs to Every Subspace:** The zero vector is always part of every subspace, because it satisfies closure under addition and scalar multiplication.

## Examples

- In 2D: $(0, 0)$
- In 3D: $(0, 0, 0)$
- In 4D: $(0, 0, 0, 0)$

In each case, it's the "neutral" element for vector addition.

## Geometric Meaning

It's the point at the origin of the coordinate system — where all components are zero.

In diagrams, it's represented by a dot at the origin (not an arrow), since it has no direction and zero length.

> **Summary:** The zero vector is the additive identity in vector spaces, has zero magnitude, and is contained in every subspace.

← [[Orthonormal sets, subspaces and bases]]

## Topics

[[Span and rank (topic)]]
