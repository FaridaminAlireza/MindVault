---
type: concept
subject: Trigonometry
---
# Trigonometric identities

Index: [[Mathematics/Trigonometry/index|Trigonometry]]

![[unit_circle_identity.png|380]]
*Figure: The basic identity sin²θ + cos²θ = 1 is Pythagoras' theorem in the right triangle under the point (cos θ, sin θ) on the unit circle. Dividing by cos²θ or sin²θ gives 1 + tan²θ = sec²θ and 1 + cot²θ = csc²θ.*

## Key idea

### What is an Identity in Trigonometry?

In trigonometry, an *identity* is an equation that is **true for all values** of the variable for which the expressions are defined. Identities do not depend on a particular angle; they work universally.

**Examples:**

$$\sin^2\theta + \cos^2\theta = 1, \qquad \tan\theta = \frac{\sin\theta}{\cos\theta}, \qquad 1 + \tan^2\theta = \sec^2\theta$$

These are always true for every $\theta$ where the expressions make sense.

---

### How to Prove an Identity

There are two main methods used to prove trigonometric identities:

#### Method 1: Manipulate One Side (usually the more complicated side)

- Start with the **left-hand side (LHS)** or **right-hand side (RHS)**
- Use known identities to simplify or transform it
- Make it match the other side

> You must **not** manipulate both sides at the same time — only transform one side until it becomes identical to the other.

**Example (Method 1):** Prove $1 + \tan^2\theta = \sec^2\theta$

Start with LHS:

$$
\begin{aligned}
1 + \tan^2\theta &= 1 + \frac{\sin^2\theta}{\cos^2\theta} \\
&= \frac{\cos^2\theta}{\cos^2\theta} + \frac{\sin^2\theta}{\cos^2\theta} \\
&= \frac{\cos^2\theta + \sin^2\theta}{\cos^2\theta} \\
&= \frac{1}{\cos^2\theta} \qquad (\text{since } \sin^2\theta + \cos^2\theta = 1) \\
&= \sec^2\theta
\end{aligned}
$$

Thus LHS = RHS → Identity proven.

#### Method 2: Bring All Terms to One Side and Show the Result is Zero

- Rewrite: (LHS − RHS) or (LHS + negative RHS)
- Simplify using known identities
- If the result becomes 0, then the identity is proven

**Example (Method 2):** Prove $1 + \cot^2\theta = \operatorname{cosec}^2\theta$

Rewrite:

$$1 + \cot^2\theta - \operatorname{cosec}^2\theta = 0$$

Convert to sine and cosine:

$$
\begin{aligned}
1 + \frac{\cos^2\theta}{\sin^2\theta} - \frac{1}{\sin^2\theta} &= \frac{\sin^2\theta}{\sin^2\theta} + \frac{\cos^2\theta}{\sin^2\theta} - \frac{1}{\sin^2\theta} \\
&= \frac{\sin^2\theta + \cos^2\theta - 1}{\sin^2\theta} \\
&= \frac{1 - 1}{\sin^2\theta} = \frac{0}{\sin^2\theta} = 0
\end{aligned}
$$

Therefore, identity proven.

---

### Helpful Tips for Proving Identities

1. Convert everything to sine and cosine if unsure
2. Use algebra: factor, combine fractions, common denominators
3. Apply famous identities:
   - Pythagorean identities
   - Reciprocal identities
   - Quotient identities
   - Compound angle identities (if needed)
4. Don't cross-multiply or manipulate both sides (unless justified logically)
5. Work neatly — every step must be mathematically correct

---

### Summary

**What is an identity?** A trigonometric equation that is true for all acceptable angle values

**Two methods to prove identities:**

1. Start from one side only and simplify → make it match the other side
2. Move everything to one side → simplify to show the result equals zero

**These skills are important for:**

- Solving trigonometric equations
- Simplifying expressions
- Advanced mathematics and physics applications
