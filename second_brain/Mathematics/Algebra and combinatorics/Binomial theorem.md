---
type: concept
level: 1-foundation
subject: Algebra and combinatorics
source: mathematical_concepts/alg_combinatorics_bionomial_theorem.py
tags: [math/algebra-combinatorics, level/1-foundation]
---
# Binomial theorem

Map: [[Algebra and combinatorics (map)]] · Source: `mathematical_concepts/alg_combinatorics_bionomial_theorem.py`

> [!warning] Check *(added)*
> Method 2: the count is $\frac{5!}{2!\,2!\,1!} = 30$ (as the enumeration shows), not $5!/2!$. Method 1's simplified result should read $\frac{n!}{k_1!\,k_2!\cdots k_m!}$.

*Multinomial and binomial theorem*

## 1. Binomial theorem

**Statement:** For any non-negative integer $n$ and numbers $a, b$:

$$(a + b)^n = \sum_{k=0}^{n} C(n,k)\,a^k\,b^{n-k}$$

where $C(n,k) = \dfrac{n!}{k!(n-k)!}$ (binomial coefficient).

**Explanation:**

- Each term arises from picking either $a$ or $b$ from each of the $n$ factors.
- To get $a^kb^{n-k}$, choose $a$ from $k$ of the $n$ factors, $b$ from the rest.
- Number of ways $= C(n,k)$.

**Example:** $(x + y)^4$

| k | term |
|---|---|
| 0 | $y^4$ |
| 1 | $4xy^3$ |
| 2 | $6x^2y^2$ |
| 3 | $4x^3y$ |
| 4 | $x^4$ |

Expansion: $x^4 + 4x^3y + 6x^2y^2 + 4xy^3 + y^4$

**Intuition for coefficient 4 of $x^3y$:**

- Pick 3 x's and 1 y from 4 factors
- Number of ways $= C(4,3) = 4$
- Matches all sequences: (x,x,x,y), (x,x,y,x), (x,y,x,x), (y,x,x,x)
- Choosing positions for $x$ automatically determines positions for $y$. For example, in $(x + y)^5$, $C(5,3)$ and $C(5,2)$ actually count the same thing.

---

## 2. Multinomial theorem

**Statement:** For $m$ variables $x_1, x_2, \dots, x_m$ and integer $n \ge 0$:

$$(x_1 + x_2 + \dots + x_m)^n = \sum_{k_1+k_2+\dots+k_m=n} \frac{n!}{k_1!\,k_2!\cdots k_m!}\,x_1^{k_1}x_2^{k_2}\cdots x_m^{k_m}$$

Where:

- The sum is over all non-negative integers $k_1,\dots,k_m$ with sum $n$
- $\dfrac{n!}{k_1!\,k_2!\cdots k_m!}$ = multinomial coefficient
- Each tuple $(k_1,\dots,k_m)$ corresponds to a distinct term

**Explanation:**

- Expansion: pick one variable from each factor
- Term $x_1^{k_1}x_2^{k_2}\cdots x_m^{k_m}$ occurs when: $x_1$ chosen $k_1$ times, $x_2$ chosen $k_2$ times, ..., $x_m$ chosen $k_m$ times
- Total ways (coefficient) $= n!/(k_1!\,k_2!\cdots k_m!)$
- Denominator removes overcounting of repeated variables

**Example:** $(x + y + z)^2$

- Tuples: (2,0,0), (1,1,0), (1,0,1), (0,2,0), (0,1,1), (0,0,2)
- Terms: $x^2$, $2xy$, $2xz$, $y^2$, $2yz$, $z^2$
- Expansion: $x^2 + y^2 + z^2 + 2xy + 2xz + 2yz$

---

## 3. Multinomial coefficient formula

**General formula:**

$$\text{Coefficient of } x_1^{k_1}x_2^{k_2}\cdots x_m^{k_m} = \frac{n!}{k_1!\,k_2!\cdots k_m!}$$

### Method 1: Derivation of the formula by Sequential Choosing

We want to count the number of ways to form the term $x_1^{k_1}x_2^{k_2}\cdots x_m^{k_m}$.

1. **Choose positions for $x_1$:** Number of ways $= C(n, k_1)$
2. **Choose positions for $x_2$:** Number of ways $= C(n - k_1, k_2)$
3. **Choose positions for $x_3$:** Number of ways $= C(n - k_1 - k_2, k_3)$

Continue this process until all variables are assigned.

**Final count** (multiply all steps):

$$C(n, k_1) \times C(n - k_1, k_2) \times C(n - k_1 - k_2, k_3) \times \dots \times C(k_m, k_m)$$

**Simplified result:** $n!/(n_1!\,n_2!\cdots n_k!)$

### Method 2: Arrangements

Instead of sequential choosing, think of the arrangements of the terms. For example for $(a+b+c)^5$, for taking 2 a, 2 b and 1 c:

`a a b b c` → total permutations $= 5!$

But:

- swapping a's doesn't change anything → divide by 2!
- swapping b's → divide by 2!
- c is single → divide by 1!

So $5!/2!$

This automatically includes all possible "orders" of picking.

**The resulting enumeration:** Take positions 1 2 3 4 5. Two a's, two b's, one c. Let's enumerate all distinct sequences (not labeling a's and b's individually):

```
a a b b c    a b c a b    b a c a b    b c b a a
a a b c b    a b c b a    b a c b a    c a a b b
a a c b b    a c a b b    b b a a c    c a b a b
a b a b c    a c b a b    b b a c a    c a b b a
a b a c b    a c b b a    b b c a a    c b a a b
a b b a c    b a a b c    b c a a b    c b a b a
a b b c a    b a a c b    b c a b a    c b b a a
             b a b a c
             b a b c a
```

There are exactly 30 distinct sequences, matching the multinomial formula. Notice how swapping the a's in any of these sequences does not create a new one, and similarly for b's.

**Intuition:**

- Total factors $= n$
- Choose $k_1$ slots for $x_1$, $k_2$ slots for $x_2$, ...
- Multiply possibilities for each choice (rule of product)
- Denominator corrects for identical objects

**Comparison with binomial coefficient:**

- Binomial: $(x+y)^n$, coefficient of $x^ky^{n-k} = n!/(k!(n-k)!)$
- Multinomial = generalization with more variables

**Example:** $(x + y + z + w)^4$, term $x^2yz$

- $k_1=2$, $k_2=1$, $k_3=1$, $k_4=0$
- Coefficient $= 4!/(2!\,1!\,1!\,0!) = 24/2 = 12$
- There are 12 sequences (x,x,y,z), (x,x,z,y), ..., (z,y,x,x)

---

## 4. Counting number of repetitions

- Coefficient counts how many times a term appears in the expansion
- **Binomial case:** $(x+y)^n$, term $x^ky^{n-k}$ → choose $k$ positions for $x$ → $C(n,k)$
- **Multinomial:** choose $k_1$ positions for $x_1$, $k_2$ for $x_2$, ..., last variable determined by remaining slots → multiply choices

**Rule of Product:** If there are multiple sequential independent choices, multiply the number of ways for each choice.

**Example:** $x^2yz$ in $(x+y+z)^4$:

- Choose 2 slots for x → 6 ways
- Choose 1 slot for y → 2 ways
- Remaining 1 slot → 1 way
- Total $= 6 \cdot 2 \cdot 1 = 12$

---

## 5. Systematic generation of terms

To generate all exponent tuples $(k_1,\dots,k_m)$ with sum $n$:

1. Loop for first variable: $k_1 = 0$ to $n$
2. Loop for second variable: $k_2 = 0$ to $n - k_1$
3. Loop for third variable: $k_3 = 0$ to $n - k_1 - k_2$
4. ... Continue until $k_{m-1}$
5. Last variable: $k_m = n - (k_1 + \dots + k_{m-1})$
6. Each tuple → term $x_1^{k_1}x_2^{k_2}\cdots x_m^{k_m}$, coefficient $= n!/(k_1!\,k_2!\cdots k_m!)$

**Example:** $(x + y + z)^3$, $n=3$, $m=3$

| $k_1$ | $k_2$ | $k_3$ | tuple |
|---|---|---|---|
| 0 | 0 | 3 | (0,0,3) |
| 0 | 1 | 2 | (0,1,2) |
| 0 | 2 | 1 | (0,2,1) |
| 0 | 3 | 0 | (0,3,0) |
| 1 | 0 | 2 | (1,0,2) |
| 1 | 1 | 1 | (1,1,1) |
| 1 | 2 | 0 | (1,2,0) |
| 2 | 0 | 1 | (2,0,1) |
| 2 | 1 | 0 | (2,1,0) |
| 3 | 0 | 0 | (3,0,0) |

Each tuple → term with coefficient $n!/(k_1!\,k_2!\,k_3!)$

---

## 6. Key insights

- Multinomial coefficient = number of sequences producing a term
- Rule of product = multiply sequential independent choices
- Systematic generation = enumerate all non-negative integer solutions to $k_1+\dots+k_m=n$
- Binomial theorem is a special case of multinomial theorem ($m=2$)
- Visualizing "slots" for each variable helps understand coefficients and terms

## Topics

[[Binomial distribution]]
