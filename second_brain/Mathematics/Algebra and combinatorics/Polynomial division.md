---
type: concept
level: 1-foundation
subject: Algebra and combinatorics
source: mathematical_concepts/alg_polynomial_division.py
tags: [math/algebra-combinatorics, level/1-foundation]
---
# Polynomial division

Map: [[Algebra and combinatorics (map)]] · Source: `mathematical_concepts/alg_polynomial_division.py`


*Polynomial division (long division and synthetic division)*

## 1. Overview

Polynomial division is similar to integer division:

$$\text{Dividend} \div \text{Divisor} = \text{Quotient} + \text{Remainder}$$

For polynomials:

$$\frac{P(x)}{D(x)} = Q(x) + \frac{R(x)}{D(x)}$$

where degree of $R(x)$ < degree of $D(x)$.

## 2. Polynomial long division

Used when the divisor is ANY polynomial (linear, quadratic, etc.).

**Core idea:**

1. Divide leading terms
2. Multiply
3. Subtract
4. Repeat until remainder degree is smaller than divisor degree

### 2.1 Long Division Example (Linear Divisor)

Divide $(2x^3 + 3x^2 - x + 5) \div (x + 1)$

| Step | Divide | Multiply | Subtract → |
|---|---|---|---|
| 1–3 | $2x^3/x = 2x^2$ | $2x^2(x + 1) = 2x^3 + 2x^2$ | $(2x^3 + 3x^2 - x + 5) - (2x^3 + 2x^2) = x^2 - x + 5$ |
| 4 | $x^2/x = x$ | $x(x + 1) = x^2 + x$ | $(x^2 - x + 5) - (x^2 + x) = -2x + 5$ |
| 5 | $-2x/x = -2$ | $-2(x + 1) = -2x - 2$ | $(-2x + 5) - (-2x - 2) = 7$ |

**Final result:** Quotient $= 2x^2 + x - 2$, Remainder $= 7$

### 2.2 Long Division Example (Quadratic Divisor)

Divide $(x^3 - 1) \div (x^2 + x + 1)$

| Step | Divide | Multiply | Subtract → |
|---|---|---|---|
| 1 | $x^3/x^2 = x$ | $x(x^2 + x + 1) = x^3 + x^2 + x$ | $(x^3 + 0x^2 + 0x - 1) - (x^3 + x^2 + x) = -x^2 - x - 1$ |
| 2 | $-x^2/x^2 = -1$ | $-(x^2 + x + 1) = -x^2 - x - 1$ | $0$ |

**Final result:** Quotient $= x - 1$, Remainder $= 0$

---

## 3. Synthetic division

Synthetic division is a shortcut for long division. It works ONLY when the divisor is of the form $x - a$.

### 3.1 Synthetic Division Algorithm

1. Write coefficients of the polynomial (include zeros)
2. Use '$a$' from $x - a$
3. Bring down the first coefficient
4. Multiply by '$a$'
5. Add to next coefficient
6. Repeat
7. Last number is the remainder

### 3.2 Synthetic Division Example

Divide $(2x^3 - 3x^2 + 5) \div (x - 1)$

- Coefficients: `2  -3  0  5`
- $a = 1$
- Synthetic table result: `2  -1  -1  4`
- **Quotient:** $2x^2 - x - 1$
- **Remainder:** 4

### 3.3 Synthetic Division with Zero Remainder

Divide $(x^3 - 6x^2 + 11x - 6) \div (x - 2)$

- Coefficients: `1  -6  11  -6`
- $a = 2$
- Result: `1  -4  3  0`
- **Quotient:** $x^2 - 4x + 3$
- **Remainder:** 0

---

## 4. When synthetic division does not work

Synthetic division does NOT work when:

- Divisor degree > 1
- Divisor is not linear
- Divisor is not of the form $x - a$

**Example where it fails:** $(x^3 + 2x^2 + 3x + 4) \div (x^2 + 1)$. Correct method: Polynomial long division.

---

## 5. Special case: non-monic linear divisors

Divisor: $2x - 3$. Cannot apply synthetic division directly.

Rewrite: $2x - 3 = 2(x - 3/2)$. Then synthetic division can be applied using $a = 3/2$.

---

## 6. Important theorems

> **Remainder Theorem:** If $P(x)$ is divided by $x - a$, the remainder is $P(a)$.
>
> **Factor Theorem:** If $P(a) = 0$, then $(x - a)$ is a factor of $P(x)$.

---

## 7. Common mistakes

- Forgetting missing powers (always include zero coefficients)
- Using the wrong sign for '$a$'
- Applying synthetic division to non-linear divisors
- Stopping long division too early

---

## 8. Summary

| Polynomial Long Division | Synthetic Division |
|---|---|
| Works for all polynomials | Faster |
| More steps, but always valid | Only works for $x - a$ |
| | Useful for remainders and factor testing |
