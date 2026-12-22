---
type: concept
level: 1-foundation
subject: Reading maths books
source: mathematical_concepts/math_books_format.py
tags: [math/reading-maths-books, level/1-foundation]
---
# How maths books are structured

Map: [[Reading maths books (map)]] · Source: `mathematical_concepts/math_books_format.py`

> [!warning] Check *(added)*
> Corollary example: "every subgroup of a cyclic group is cyclic" does not follow from the theorem about finite subgroups of a field's multiplicative group; and the root-count lemma is not what proves the fundamental theorem of algebra.

University-level math books tend to follow a very standardized "logical" structure. The goal is to present ideas in a precise, rigorous, and cumulative way, where each statement builds on previous ones.

---

## Typical Format in University Math Books

### 1. Definition

A *definition* introduces a new concept, object, or notation.

**Purpose:** To make sure everyone knows exactly what a term means before using it rigorously.

> **Example.** Definition. A *group* is a set $G$ with an operation $\cdot$ satisfying …

### 2. Remark

A *remark* is an explanatory note—something that helps you understand a definition or theorem but is not logically necessary.

**Purpose:** To give intuition, examples, warnings, or alternative viewpoints.

> **Example.** Remark. Not every binary operation makes a group; associativity is essential.

### 3. Example

An *example* illustrates how a definition applies in practice.

**Purpose:** To build intuition and show that the concept is not empty.

> **Example.** Example. The integers $(\mathbb{Z}, +)$ form a group.

### 4. Theorem

A *theorem* is a major mathematical result—important, general, and usually central to the chapter.

**Purpose:** To state a significant truth that will be proved and later used as a building block.

> **Example.** Theorem. Every finite subgroup of the multiplicative group of a field is cyclic.

### 5. Proposition

A *proposition* is a true mathematical statement that is important but not as major as a theorem.

**Purpose:** To state medium-level results that help build toward bigger ones.

> **Example.** Proposition. Every injective linear map between finite-dimensional vector spaces of equal dimension is surjective.

### 6. Lemma

A *lemma* is a "helper" result—a smaller theorem used mainly to prove a larger theorem.

**Purpose:** To break a difficult proof into understandable chunks.

> **Example.** Lemma. A nonzero polynomial of degree $n$ over a field has at most $n$ roots.
>
> Used to prove: Theorem: The fundamental theorem of algebra (among others).

### 7. Corollary

A *corollary* is a statement that follows immediately from a theorem with almost no extra work.

**Purpose:** To highlight quick consequences of major results.

> **Example.** Corollary. Every subgroup of a cyclic group is cyclic.
>
> (From the theorem: "Finite subgroups of the multiplicative group of a field are cyclic.")

### 8. Proof

A *proof* is the logical argument demonstrating that a theorem, lemma, or proposition is true.

**Purpose:** To justify why a result is valid using previously established facts.

**Structure:** Many proofs follow the style:

- Start from assumptions
- Apply known results or definitions
- Argue step by step
- Conclude the statement is true

Sometimes proofs end with ■ or QED.

### 9. Exercise

Problems for the reader to solve.

**Purpose:** To practice the material and develop problem-solving skills. Exercises often range from simple checks to research-level challenges.

### 10. Note / Convention

A *note* is extra clarification; a *convention* is a rule the authors adopt for simplification.

**Purpose:** To avoid repeating the same explanations.

> **Example.** Convention. All vector spaces are assumed to be over $\mathbb{R}$ unless stated otherwise.

---

## Summary Table

| Heading | Meaning | Importance |
|---|---|---|
| Definition | Introduces new concept | Essential |
| Remark | Helpful explanation or intuition | Optional |
| Example | Concrete instance illustrating a definition | Helpful |
| Theorem | Major important result | Very high |
| Proposition | Medium-importance result | High |
| Lemma | Helper result for proofs | Medium |
| Corollary | Immediate consequence of a theorem | Medium |
| Proof | Logical explanation showing a statement is true | Essential |
| Exercise | Problems to solve | Essential for learning |
