---
type: concept
level: 2-core
subject: Algebra and combinatorics
source: mathematical_concepts/alg_partial_fraction_decomposition.py
tags: [math/algebra-combinatorics, level/2-core]
---
# Partial fraction decomposition

Map: [[Algebra and combinatorics (map)]] · Source: `mathematical_concepts/alg_partial_fraction_decomposition.py`


## 1) Rational Expression

A rational expression is a fraction where both numerator and denominator are polynomials:

$$\frac{P(x)}{Q(x)}, \quad \text{where } Q(x) \ne 0$$

Example: $\dfrac{2x + 3}{x^2 - 1}$

## 2) When Can You Decompose into Partial Fractions?

*(Partial Fractions: splitting a complex fraction into simpler fractions to make algebra or calculus easier.)*

**Step 1: The fraction must be proper.** The degree of the numerator must be strictly less than the degree of the denominator. If it is not proper, perform polynomial long division first.

**Step 2: Factor the denominator completely.** Factor over real numbers (or complex numbers if required). Example: $x^2 - 1 = (x - 1)(x + 1)$

## 3) General Forms of Partial Fraction Decomposition

| Case | If | Then | Note |
|---|---|---|---|
| **1: Distinct Linear Factors** | $\dfrac{P(x)}{(x - a)(x - b)}$ | $\dfrac{A}{x - a} + \dfrac{B}{x - b}$ | Each linear factor gets a constant numerator. |
| **2: Repeated Linear Factors** | $\dfrac{P(x)}{(x - a)^n}$ | $\dfrac{A_1}{x - a} + \dfrac{A_2}{(x - a)^2} + \dots + \dfrac{A_n}{(x - a)^n}$ | You must include one term for each power. |
| **3: Irreducible Quadratic Factor** | denominator contains a quadratic that cannot be factored over the real numbers (e.g., $x^2 + 1$) | $\dfrac{Ax + B}{x^2 + 1}$ | The numerator must be linear. |
| **4: Repeated Irreducible Quadratic** | $\dfrac{P(x)}{(x^2 + 1)^n}$ | $\dfrac{A_1x + B_1}{x^2 + 1} + \dfrac{A_2x + B_2}{(x^2 + 1)^2} + \dots + \dfrac{A_nx + B_n}{(x^2 + 1)^n}$ | |

## 4) General Template

If $P(x)/Q(x)$ and $Q(x)$ factors as:

$$Q(x) = (x - a_1)^{n_1}(x - a_2)^{n_2}\cdots(x - a_k)^{n_k}\cdot(\text{quadratic}_1)^{m_1}(\text{quadratic}_2)^{m_2}\cdots(\text{quadratic}_l)^{m_l}$$

Then the decomposition is:

- sum over all linear factors of constants / powers of $(x - a_i)$ +
- sum over all quadratic factors of (linear numerator) / powers of quadratic

$$\frac{A_1}{x - a_1} + \frac{A_2}{(x - a_1)^2} + \dots + \frac{A_{n_i}}{(x - a_1)^{n_i}}$$

plus

$$\frac{B_1x + C_1}{\text{quadratic}_j} + \frac{B_2x + C_2}{(\text{quadratic}_j)^2} + \dots + \frac{B_{m_j}x + C_{m_j}}{(\text{quadratic}_j)^{m_j}}$$

## 5) Procedure to Solve

1. Make sure the fraction is proper.
2. Factor the denominator completely.
3. Write the correct general decomposition form.
4. Multiply both sides by the common denominator.
5. Expand all expressions.
6. Equate coefficients (or substitute convenient x-values).
7. Solve the resulting system of equations.

## 6) Examples

### Example 1: Decompose (3x + 5) / [(x − 1)(x + 2)]

**Step 1:** Write the general form:

$$\frac{A}{x - 1} + \frac{B}{x + 2}$$

**Step 2:** Multiply by the denominator:

$$3x + 5 = A(x + 2) + B(x - 1)$$

**Step 3:** Expand:

$$3x + 5 = Ax + 2A + Bx - B = (A + B)x + (2A - B)$$

**Step 4:** Match coefficients:

$$A + B = 3, \qquad 2A - B = 5$$

**Step 5:** Solve: $A = 8/3$, $B = 1/3$

### Example 2: Decompose (x³ + 1) / (x² − 1)

Degree numerator = 3, degree denominator = 2. Since $3 \ge 2$, it is improper → perform polynomial long division.

**Step 1: Polynomial long division:**

- Divide $x^3$ by $x^2$ → $x$
- Multiply: $x(x^2 - 1) = x^3 - x$
- Subtract: $(x^3 + 1) - (x^3 - x) = x + 1$
- Remainder $= x + 1$ (degree 1 < degree 2)

**Step 2: Rewrite as polynomial + proper fraction**

$$\frac{x^3 + 1}{x^2 - 1} = x + \frac{x + 1}{x^2 - 1}$$

**Step 3: Factor denominator for partial fractions**

$$x^2 - 1 = (x - 1)(x + 1), \qquad \frac{x + 1}{x^2 - 1} = \frac{x + 1}{(x - 1)(x + 1)}$$

**Step 4: Set up partial fractions**

$$\frac{x + 1}{(x - 1)(x + 1)} = \frac{A}{x - 1} + \frac{B}{x + 1}$$

Multiply both sides by $(x - 1)(x + 1)$:

$$x + 1 = A(x + 1) + B(x - 1)$$

**Step 5: Solve for constants**

- Let $x = 1$: $2 = 2A + 0 \Rightarrow A = 1$
- Let $x = -1$: $0 = 0 + (-2)B \Rightarrow B = 0$

**Step 6: Write final result**

$$\frac{x^3 + 1}{x^2 - 1} = x + \frac{1}{x - 1}$$

## Main Uses of Partial Fractions

- Integration
- Inverse Laplace transforms
- Differential equations
- Control systems
