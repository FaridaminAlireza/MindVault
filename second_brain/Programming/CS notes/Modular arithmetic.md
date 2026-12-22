---
type: concept
level: 2-core
subject: CS notes
source: programming_cookbook/notes/modular_arithmetictxt
tags: [programming/notes, level/2-core]
---
# Modular arithmetic

Map: [[CS notes (map)]] · Source: `programming_cookbook/notes/modular_arithmetictxt`


*Algebraic operations in modular arithmetic (example with cycle detection)*

## 1. Basics of modular arithmetic

For integers $a$, $b$, $C$ ($C > 0$):

$$a \equiv b \pmod{C}$$

means: $C$ divides $(a - b)$, or equivalently, $a - b = k \cdot C$ for some integer $k$.

## 2. Allowed algebraic operations modulo C

If $a \equiv b \pmod{C}$ and $x \equiv y \pmod{C}$, then:

| Operation | Rule |
|---|---|
| Addition / subtraction | $a + x \equiv b + y \pmod{C}$, $\;a - x \equiv b - y \pmod{C}$ |
| Multiplication by integer | $k \cdot a \equiv k \cdot b \pmod{C}$ |
| Multiplication of two congruences | $a \cdot x \equiv b \cdot y \pmod{C}$ |
| Exponentiation | $a^n \equiv b^n \pmod{C}$ |

This allows us to operate algebraically on both sides while always reducing modulo $C$ at the end.

## 3. Example from cycle detection

Consider the congruence in Floyd's cycle detection:

$$L + s \equiv L + 2s \pmod{C}$$

1. Subtract $L$ from both sides (allowed modulo $C$): $s \equiv 2s \pmod{C}$
2. Subtract $s$ from both sides: $0 \equiv s \pmod{C}$

> **Notice:**
> - Division is not always allowed in modular arithmetic; only divide if the divisor is coprime with the modulus.
> - Addition, subtraction, multiplication, and reducing both sides are always safe.
