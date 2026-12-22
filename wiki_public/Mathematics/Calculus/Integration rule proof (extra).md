---
type: concept
level: 2-core
subject: Calculus
source: mathematical_concepts/calc_integeration_rules_proof.py
part_of: "[[Integration rules and proofs]]"
tags: [math/calculus, level/2-core]
---
# Integration rule proof (extra)

Part 2 of [[Integration rules and proofs]] · Map: [[Calculus (map)]]


*Proof of $\left(\int f(x)\,dx\right)\left(\int g(y)\,dy\right) = \iint f(x)\,g(y)\,dx\,dy$ using **Fubini's theorem***

---

## Proof of the product-to-double-integral rule

Let

$$A = \int_a^b f(x)\,dx, \qquad B = \int_c^d g(y)\,dy$$

We want to prove:

$$A \cdot B = \int_a^b \int_c^d f(x)\,g(y)\,dy\,dx$$

---

### Step 1 — Start from the product

$$A \cdot B = \left(\int_a^b f(x)\,dx\right)\left(\int_c^d g(y)\,dy\right)$$

Write out the product using the definition of definite integrals as limits of Riemann sums:

$$A = \lim_{n\to\infty} \sum f(x_i^*)\,\Delta x, \qquad B = \lim_{m\to\infty} \sum g(y_j^*)\,\Delta y$$

Thus:

$$A \cdot B = \lim_{n\to\infty} \sum f(x_i^*)\,\Delta x \cdot \lim_{m\to\infty} \sum g(y_j^*)\,\Delta y$$

Combine the limits:

$$A \cdot B = \lim_{n\to\infty}\lim_{m\to\infty} \sum\sum f(x_i^*)\,g(y_j^*)\,\Delta x\,\Delta y$$

This is now a **double Riemann sum** over the rectangle $[a,b] \times [c,d]$.

---

### Step 2 — Recognize this as a double integral

The expression

$$\sum\sum f(x_i^*)\,g(y_j^*)\,\Delta x\,\Delta y$$

is exactly the Riemann sum for the function

$$h(x, y) = f(x)\,g(y)$$

over the rectangular domain in the xy-plane. Therefore:

$$A \cdot B = \int_a^b \int_c^d f(x)\,g(y)\,dy\,dx$$

This step is justified by **Fubini's theorem**, which states: If a function defined on a rectangle is integrable and can be written as $h(x,y) = f(x)g(y)$, then the double integral exists and equals the iterated integral.

---

### Step 3 — Final form

Thus, we conclude:

$$\left(\int_a^b f(x)\,dx\right)\left(\int_c^d g(y)\,dy\right) = \int_a^b \int_c^d f(x)\,g(y)\,dy\,dx$$

Similarly:

$$= \int_c^d \int_a^b f(x)\,g(y)\,dx\,dy$$

> So the product of two 1D integrals of independent variables equals a 2D integral of their product.

---

## Why the proof works

1. $f(x)$ and $g(y)$ depend on **different variables**. So $f(x)g(y)$ is defined on a 2D rectangle.
2. The product of Riemann sums becomes a **double sum**, which is a double integral.
3. Fubini's theorem allows converting between the double integral and iterated integrals.
4. No special property of Gaussian functions is needed — the rule works for all integrable functions.

---

## Same function or different?

The proof NEVER used that $f = g$. Thus the rule works whether:

- $f = g$
- $f \ne g$
- $f$ and $g$ are unrelated

As long as the integrals converge.

← [[General integration rules and proofs]]

## Topics

[[Integration]]
