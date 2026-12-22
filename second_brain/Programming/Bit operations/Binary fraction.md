---
type: concept
level: 1-foundation
subject: Bit operations
source: programming_cookbook/bit_ops/binary_fraction.txt
tags: [programming/bit-ops, level/1-foundation]
---
# Binary fraction

Map: [[Bit operations (map)]] · Source: `programming_cookbook/bit_ops/binary_fraction.txt`

> [!abstract] Overview *(added)*
> Computers store numbers in base 2, so a decimal fraction such as 0.1 must be written as a sum of $\frac12, \frac14, \frac18, \dots$ — and most decimal fractions have no finite binary form. This note shows how to convert a fraction to binary, why 0.1 + 0.2 ≠ 0.3 in floating point, and how IEEE 754 stores a number as sign, exponent and mantissa. Prerequisites: place values in base 2 ([[Binary sum]]).

## Place values after the point

In decimal (base-10), each place after the decimal point means a fraction with a power of 10:

| Digit position | Value |
|---|---|
| 0.1 | 1/10 |
| 0.01 | 1/100 |
| 0.001 | 1/1000 |

In binary (base-2), each place after the binary point means a fraction with a power of 2:

| Binary digit position | Value |
|---|---|
| 0.1 | 1/2 = 0.5 |
| 0.01 | 1/4 = 0.25 |
| 0.001 | 1/8 = 0.125 |
| 0.0001 | 1/16 = 0.0625 |

**Examples:**

$$0.101_2 = \tfrac12 + \tfrac04 + \tfrac18 = 0.625_{10}, \qquad 0.1_2 = (1 \times \tfrac12) = 0.5_{10}$$

## How to convert a decimal fraction (like 0.2) to binary

You can use a **multiply-by-2 method**.

**Algorithm:**

1. Multiply the fraction by 2.
2. The integer part (0 or 1) becomes the next binary digit.
3. Keep only the fractional part and repeat.

| Step | Fraction × 2 | Integer part | New fraction | Binary bits |
|---|---|---|---|---|
| 1 | 0.2 × 2 = 0.4 | 0 | 0.4 | 0.0... |
| 2 | 0.4 × 2 = 0.8 | 0 | 0.8 | 0.00... |
| 3 | 0.8 × 2 = 1.6 | 1 | 0.6 | 0.001... |
| 4 | 0.6 × 2 = 1.2 | 1 | 0.2 | 0.0011... |

Now notice — we're back to 0.2 again at step 4! That means the pattern repeats forever. So:

$$0.2 \text{ in binary} = 0.0011\;0011\;0011\ldots$$

Repeating `0011` sequence — that's why 0.2 is not exact in binary.

Another example, 0.9:

| Step | Decimal × 2 | Integer part | Fraction left | Binary so far |
|---|---|---|---|---|
| 1 | 0.9 × 2 = 1.8 | 1 | 0.8 | 0.1 |
| 2 | 0.8 × 2 = 1.6 | 1 | 0.6 | 0.11 |
| 3 | 0.6 × 2 = 1.2 | 1 | 0.2 | 0.111 |
| 4 | 0.2 × 2 = 0.4 | 0 | 0.4 | 0.1110 |
| 5 | 0.4 × 2 = 0.8 | 0 | 0.8 | 0.11100 |
| 6 | 0.8 × 2 = 1.6 | 1 | 0.6 | 0.111001 |
| … | … | … | … | pattern repeats |

### Mathematical intuition

$$0.9 = \frac{9}{10} = \frac{9}{2 \cdot 5}$$

- In binary, only denominators that are powers of 2 terminate.
- Denominator $10 = 2 \cdot 5$ → factor 5 causes repetition.
- Multiply-by-2 method systematically extracts each binary digit.

### General proof for any fraction $0 < f < 1$

Let $f = 0.d_1d_2\ldots_{10}$ (decimal fraction) and

$$f_{\text{binary}} = b_1 \cdot 2^{-1} + b_2 \cdot 2^{-2} + b_3 \cdot 2^{-3} + \dots$$

At each step, multiply by 2. Integer part = next binary digit. Fractional part = new fraction for next step. After $n$ steps:

$$f = b_1 2^{-1} + b_2 2^{-2} + \dots + b_n 2^{-n} + \text{remaining fraction}$$

Repeating this infinitely gives exact binary expansion for fractions with denominators not powers of 2.

## Fraction repeat

- In **decimal**, fractions that have denominators made up of powers of 2 and/or 5 are finite (e.g. 1/2, 1/5, 1/4, 1/8).
- In **binary**, fractions that have denominators made up of powers of 2 are finite (e.g. 1/2, 1/4, 1/8). Everything else (like 1/5 = 0.2, 1/3, etc.) repeats infinitely.

**Examples:**

| Fraction | Decimal | Binary | Type |
|---|---|---|---|
| 1/2 | 0.5 | 0.1 | Finite |
| 1/4 | 0.25 | 0.01 | Finite |
| 1/8 | 0.125 | 0.001 | Finite |
| 1/5 | 0.2 | 0.0011 0011… | Repeating |
| 1/3 | 0.3333… | 0.0101 0101… | Repeating |

| Decimal | Binary | Reason |
|---|---|---|
| 0.5 | 0.1 | exact ($1/2 = 2^{-1}$) |
| 0.25 | 0.01 | exact ($1/4 = 2^{-2}$) |
| 0.125 | 0.001 | exact ($1/8 = 2^{-3}$) |
| 0.2 | 0.0011 0011 0011… | repeating (1/5 not power of 2) |
| 0.1 | 0.0001 1001 1001… | repeating (1/10 not power of 2) |

## Why this causes floating-point "inexactness"

When `print(0.1 + 0.2)`:

```
0.1       ≈ 0.00011001100110011001101₂
0.2       ≈ 0.00110011001100110011010₂
0.1 + 0.2 ≈ 0.01001100110011001100110₂
```

Which is ≈ `0.30000000000000004`₁₀.

Tiny errors can cause incorrect totals, rounding issues, or regulatory problems.

> That's not an error in the CPU — it's the mathematical limitation of representing non–power-of-two fractions in binary.

```python
x = 0.1 + 0.2
if x == 0.3:   # often False
    print("Equal")
```

A real case was the **Patriot Missile failure (1991)** — a timing calculation using a floating-point approximation caused the missile system to miss a target.

Floating-point inexactness becomes a problem when:

1. You require exact decimal precision (money, IDs, counts).
2. You perform many iterative calculations (e.g. in simulation) where rounding errors accumulate.
3. Your logic assumes exact equality of floating-point values.
4. Tiny errors get amplified in safety-critical or high-precision applications.

---

## Storing fractional binary numbers in computers

### Representation

A fractional binary number like `101011.001101` is stored in a computer using floating-point representation (**IEEE 754 standard**), not as a literal integer and fractional part.

**Step 1: Convert to decimal if needed**

- Integer part: `101011` → 43
- Fractional part: `.001101` → 0.203125
- Decimal value: 43.203125

**Step 2: Normalize**

Floating-point stores numbers in the form:

$$\text{value} = (-1)^{\text{sign}} \times 1.\text{mantissa} \times 2^{\text{exponent}}$$

- Move the binary point to leave 1 digit before the dot: `101011.001101` → `1.01011001101` × 2⁵
- Mantissa: `01011001101…` (fill remaining bits with 0 if needed)
- Exponent: 5
- Sign: 0 for positive, 1 for negative

### Floating-point fields (single precision, 32 bits)

| Field | Size | Description |
|---|---|---|
| Sign | 1 bit | 0 = positive, 1 = negative |
| Exponent | 8 bits | Stores exponent with bias (to allow negative exponents) |
| Mantissa | 23 bits | Fractional part of the number (after leading 1) |

### Exponent bias

- Single precision (32-bit): bias = 127
- Double precision (64-bit): bias = 1023

$$\text{Stored exponent} = \text{Actual exponent} + \text{Bias}$$

Example: exponent = 5 → stored exponent = 5 + 127 = 132 → `10000100` in binary.

Possible stored exponent values (single precision: 0 to 255):

| Stored exponent | Meaning |
|---|---|
| 0 | reserved for denormalized numbers |
| 1–254 | normal numbers |
| 255 | reserved for ±infinity and NaN |

### Handling negative numbers

- Negative numbers are not stored as 2's complement in floating-point format.
- Instead, the sign bit is set to 1; mantissa and exponent remain the same.

### Example

Binary: `101011.001101` → normalize → `1.01011001101` × 2⁵

- Sign: 0 (positive)
- Exponent: 5 + 127 = 132 → `10000100`
- Mantissa: `01011001101000000000000`

Stored 32-bit representation (single precision):

```
0 10000100 01011001101000000000000
```

---

## Integers versus floating-point numbers

**Negative integers** are usually stored in 2's complement form. How 2's complement works:

1. Start with the binary of the positive number.
2. Invert all bits (1's complement).
3. Add 1 → you get the negative number.

See [[Binary subtract]].

**Floating-point numbers:** negative floating-point numbers are not stored in 2's complement. Instead, a dedicated sign bit is used: 0 → positive, 1 → negative.

## Topics

[[Bit manipulation]]
