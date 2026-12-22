---
type: concept
level: 1-foundation
subject: Linear algebra
source: mathematical_concepts/linalg_logical_properties_of_operations.py
tags: [math/linear-algebra, level/1-foundation]
---
# Algebraic properties of matrix operations

Map: [[Linear algebra (map)]] · Source: `mathematical_concepts/linalg_logical_properties_of_operations.py`


Here's a list of common mathematical properties each describing how an operation behaves:

| # | Property | Meaning | Example |
|---|---|---|---|
| 1 | **Commutative** | The order of operands doesn't matter. | $a + b = b + a$ |
| 2 | **Associative** | The grouping of operands doesn't matter. | $(a + b) + c = a + (b + c)$ |
| 3 | **Distributive** | One operation distributes over another. | $a \times (b + c) = a \times b + a \times c$ |
| 4 | **Identity** | There exists an element that leaves others unchanged under an operation. | $a + 0 = a$ |
| 5 | **Inverse** | For every element, there's another that "undoes" it. | $a + (-a) = 0$ |
| 6 | **Idempotent** | Applying the operation multiple times has the same effect as once. | $a \cup a = a$ (in set theory) |
| 7 | **Absorptive** (or Absorption law) | One operation absorbs another. | $a \cup (a \cap b) = a$ |
| 8 | **Disjoint** | Elements or sets that have nothing in common. | $A \cap B = \varnothing$ |
| 9 | **Reflexive** | A relation that relates every element to itself. | $a = a$ |
| 10 | **Symmetric** | A relation that holds both ways. | If $a = b$, then $b = a$ |
| 11 | **Transitive** | A relation that passes through. | If $a = b$ and $b = c$, then $a = c$ |

These properties are used across algebra, logic, and set theory to describe how operations or relations behave.

---

*Categorized list of properties:*

# Comprehensive List of Mathematical Properties

## 1. Properties of Binary Operations

These describe how two operands interact under an operation (like addition, multiplication, union, etc.).

### Basic Algebraic Properties

| Property | Formula |
|---|---|
| Commutative | $a \cdot b = b \cdot a$ |
| Associative | $(a \cdot b) \cdot c = a \cdot (b \cdot c)$ |
| Distributive | $a \cdot (b + c) = a \cdot b + a \cdot c$ |
| Left distributive | $a \cdot (b + c) = a \cdot b + a \cdot c$ |
| Right distributive | $(a + b) \cdot c = a \cdot c + b \cdot c$ |

### Identity and Inverses

| Property | Formula |
|---|---|
| Identity element | $\exists\, e$ such that $a \cdot e = e \cdot a = a$ |
| Left identity | $e \cdot a = a$ |
| Right identity | $a \cdot e = a$ |
| Inverse element | $\exists\, a^{-1}$ such that $a \cdot a^{-1} = e$ |
| Left inverse | $a^{-1} \cdot a = e$ |
| Right inverse | $a \cdot a^{-1} = e$ |

### Other Operational Properties

| Property | Formula |
|---|---|
| Idempotent | $a \cdot a = a$ |
| Absorptive | $a \cdot (a + b) = a$ |
| Annihilating (zero) element | $a \cdot 0 = 0 \cdot a = 0$ |
| Cancellative | $a \cdot b = a \cdot c \Rightarrow b = c$ |
| Distributive over itself | $(a + b) + c = a + (b + c)$ (when both operations are the same) |
| Closure | $a \cdot b \in S$ for all $a, b \in S$ |

### Order-Specific

| Property | Formula |
|---|---|
| Non-commutative | $a \cdot b \ne b \cdot a$ |
| Non-associative | $(a \cdot b) \cdot c \ne a \cdot (b \cdot c)$ |

---

## 2. Properties of Relations

Describe how pairs of elements relate to one another (used for $=, <, \le, \in$, etc.).

| Property | Formula |
|---|---|
| Reflexive | $a\,R\,a$ |
| Irreflexive | $\neg(a\,R\,a)$ |
| Symmetric | $a\,R\,b \Rightarrow b\,R\,a$ |
| Asymmetric | $a\,R\,b \Rightarrow \neg(b\,R\,a)$ |
| Antisymmetric | $a\,R\,b \wedge b\,R\,a \Rightarrow a = b$ |
| Transitive | $a\,R\,b \wedge b\,R\,c \Rightarrow a\,R\,c$ |
| Trichotomous | exactly one of $(a\,R\,b)$, $(a = b)$, or $(b\,R\,a)$ holds |
| Connex (Total) | for any $a, b$: $a\,R\,b \vee b\,R\,a$ |
| Equivalence relation | reflexive, symmetric, transitive |
| Partial order | reflexive, antisymmetric, transitive |
| Total order | partial order + connex |
| Well-order | total order where every non-empty subset has a least element |

---

## 3. Logical and Boolean Properties

Used in propositional logic and Boolean algebra.

| Law | Formula |
|---|---|
| Commutative laws | $A \wedge B = B \wedge A$; $A \vee B = B \vee A$ |
| Associative laws | $(A \wedge B) \wedge C = A \wedge (B \wedge C)$ |
| Distributive laws | $A \wedge (B \vee C) = (A \wedge B) \vee (A \wedge C)$ |
| Identity laws | $A \vee \text{false} = A$; $A \wedge \text{true} = A$ |
| Domination laws | $A \vee \text{true} = \text{true}$; $A \wedge \text{false} = \text{false}$ |
| Idempotent laws | $A \vee A = A$; $A \wedge A = A$ |
| Negation laws | $\neg(\neg A) = A$ |
| Complement laws | $A \vee \neg A = \text{true}$; $A \wedge \neg A = \text{false}$ |
| De Morgan's laws | $\neg(A \wedge B) = \neg A \vee \neg B$; $\neg(A \vee B) = \neg A \wedge \neg B$ |
| Absorption laws | $A \vee (A \wedge B) = A$; $A \wedge (A \vee B) = A$ |
| Double negation | $\neg(\neg A) = A$ |
| Contrapositive | $(A \Rightarrow B) \equiv (\neg B \Rightarrow \neg A)$ |
| Implication identity | $A \Rightarrow B \equiv \neg A \vee B$ |

---

## 4. Set-Theoretic Properties

Used for union ($\cup$), intersection ($\cap$), and complement ($'$).

| Property | Formula |
|---|---|
| Commutative | $A \cup B = B \cup A$; $A \cap B = B \cap A$ |
| Associative | $(A \cup B) \cup C = A \cup (B \cup C)$ |
| Distributive | $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$ |
| Identity | $A \cup \varnothing = A$; $A \cap U = A$ |
| Domination | $A \cup U = U$; $A \cap \varnothing = \varnothing$ |
| Idempotent | $A \cup A = A$; $A \cap A = A$ |
| Complement laws | $A \cup A' = U$; $A \cap A' = \varnothing$ |
| Absorption | $A \cup (A \cap B) = A$ |
| De Morgan's laws | $(A \cup B)' = A' \cap B'$ |
| Difference | $A - B = A \cap B'$ |
| Symmetric difference | $A\,\Delta\,B = (A \cup B) - (A \cap B)$ |

---

## 5. Function Properties

Used in calculus, linear algebra, and abstract algebra.

| Property | Formula / meaning |
|---|---|
| Injective (one-to-one) | $f(a) = f(b) \Rightarrow a = b$ |
| Surjective (onto) | $\forall y \in Y,\ \exists x \in X: f(x) = y$ |
| Bijective | injective + surjective |
| Even function | $f(-x) = f(x)$ |
| Odd function | $f(-x) = -f(x)$ |
| Monotonic | increasing or decreasing |
| Periodic | $f(x + T) = f(x)$ |
| Continuous | no breaks or jumps |
| Differentiable | derivative exists everywhere |
| Linear | $f(a + b) = f(a) + f(b)$; $f(ka) = kf(a)$ |
| Homogeneous | $f(ka) = k^n f(a)$ (degree $n$) |

---

## 6. Structural (Algebraic) Properties

Used in abstract algebra to define structures.

- Closure
- Associativity
- Commutativity
- Existence of identity
- Existence of inverses
- Distributivity

### Based on these, we define:

| Structure | Definition |
|---|---|
| Semigroup | closure + associativity |
| Monoid | semigroup + identity |
| Group | monoid + inverses |
| Abelian group | group + commutativity |
| Ring | two operations (addition, multiplication) with distributivity |
| Field | ring where every nonzero element has a multiplicative inverse |
| Vector space | field + vector addition + scalar multiplication |
| Module / Algebra | generalizations of vector spaces |

### The properties in detail

**1. Closure**

- **Definition:** Performing the operation on elements of the set stays within the set.
- **Example:** Integers under addition: for any $a, b \in \mathbb{Z}$, $a + b \in \mathbb{Z}$.
- **Used in:** Semigroup, group, ring, field.

**2. Associativity**

- **Definition:** Grouping of elements does not affect the result.
- **Example:** $(2 + 3) + 4 = 2 + (3 + 4)$ under addition of integers.
- **Used in:** Semigroup, group, ring, field.

**3. Commutativity**

- **Definition:** Order of elements does not affect the result.
- **Example:** $2 + 3 = 3 + 2$ in integers under addition.
- **Used in:** Abelian group, commutative ring, field.

**4. Existence of Identity**

- **Definition:** There exists an element $e$ such that $a \cdot e = e \cdot a = a$.
- **Example:** 0 is the additive identity in integers: $a + 0 = a$. 1 is the multiplicative identity in nonzero real numbers: $a \times 1 = a$.
- **Used in:** Monoid, group, ring, field.

**5. Existence of Inverses**

- **Definition:** For each element, there exists an element that "undoes" it under the operation.
- **Example:** For integers under addition, the additive inverse of 5 is −5: $5 + (-5) = 0$. For nonzero real numbers under multiplication, the multiplicative inverse of 2 is 1/2: $2 \times 1/2 = 1$.
- **Used in:** Group, Abelian group, field.

**6. Distributivity**

- **Definition:** One operation distributes over another operation.
- **Example:** Multiplication distributes over addition: $2 \times (3 + 4) = 2 \times 3 + 2 \times 4$.
- **Used in:** Ring, field.

### Structures with examples

| Structure | Definition | Example |
|---|---|---|
| Semigroup | closure + associativity | $(\mathbb{N}, +)$ — natural numbers under addition |
| Monoid | semigroup + identity | $(\mathbb{N}_0, +)$ — natural numbers including 0 under addition |
| Group | monoid + inverses | $(\mathbb{Z}, +)$ — integers under addition |
| Abelian (commutative) group | group + commutativity | $(\mathbb{Z}, +)$ — integers under addition |
| Ring | two operations (addition and multiplication) with distributivity | $(\mathbb{Z}, +, \times)$ — integers with addition and multiplication |
| Field | ring + multiplicative inverses for nonzero elements | $(\mathbb{R}, +, \times)$ — real numbers with standard addition and multiplication |

---

## 7. Miscellaneous and Specialized Properties

| Property | Formula |
|---|---|
| Orthogonal | $A \perp B \Rightarrow A \cdot B = 0$ |
| Symmetric matrix | $A^T = A$ |
| Skew-symmetric matrix | $A^T = -A$ |
| Hermitian | $A^\dagger = A$ (complex analog) |
| Unitary | $A^\dagger A = I$ |
| Orthogonal matrix | $A^TA = I$ |
| Idempotent matrix | $A^2 = A$ |
| Nilpotent | $A^n = 0$ for some $n$ |
| Diagonalizable | $A = PDP^{-1}$ |
| Normal matrix | $A^\dagger A = AA^\dagger$ |

## Topics

[[Orthogonality]]
