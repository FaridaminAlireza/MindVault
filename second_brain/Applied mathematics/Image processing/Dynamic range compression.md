---
type: concept
subject: Image processing
---
# Dynamic range compression

Index: [[Applied mathematics/Image processing/index|Image processing]]

> [!warning] ⁂ !
> The log examples use $\log_{10}$ of $r$ ($\log 1 = 0$, $\log 10 = 1$, …) while the stated transform is $c\log(1+r)$, and the "after logarithm 2.3 / 4.6 / 6.9" example uses the natural log $\ln$. The bases are mixed.

![[log_transform.png|440]]
*Figure: Log transform for dynamic range compression on 8-bit values, with c = 255/ln 256 ≈ 46.0 so that 255 maps to 255: dark values are stretched (10 → 110) and bright values squeezed together (100 → 212).*

## Key idea

### Introduction

Dynamic range compression means reducing the difference between very large intensity values and very small intensity values.

In image processing, it is often used when an image contains both extremely bright and extremely dark regions. The goal is to make the image easier to display and easier to analyze.

### What is dynamic range?

Dynamic range is the ratio between the largest and smallest intensity values.

| | Minimum | Maximum | Dynamic range |
|---|---|---|---|
| Example | 1 | 1000 | $1000 / 1 = 1000$ — a very large dynamic range |
| Another example | 50 | 200 | $200 / 50 = 4$ — a much smaller dynamic range |

---

### Why is a large dynamic range a problem?

Suppose an image contains: Pixel A = 10, Pixel B = 100, Pixel C = 1000, Pixel D = 10000.

If displayed directly:

- Very bright pixels dominate.
- Dark regions become difficult to see.
- Small differences among dark pixels are hidden.

The display device may not be able to show the full range.

---

### Idea of compression

We want to reduce large intensity differences while preserving useful visual information.

**For example:**

| Original values | After compression |
|---|---|
| 10 | 10 |
| 100 | 20 |
| 1000 | 30 |
| 10000 | 40 |

The largest values are "squeezed together."

---

### Log transformation

The most common dynamic range compression method is:

$$s = c\,\log(1 + r)$$

where:

- $r$ = input intensity
- $s$ = output intensity
- $c$ = scaling constant

#### Example

| Original intensity | Logarithm |
|---|---|
| 1 | $\log(1) = 0$ |
| 10 | $\log(10) = 1$ |
| 100 | $\log(100) = 2$ |
| 1000 | $\log(1000) = 3$ |

Notice:

- Original range: 1 → 1000
- Compressed range: 0 → 3

A huge range became much smaller.

#### Why does the log do this?

The logarithm grows slowly. Example:

| Input | 1 | 10 | 100 | 1000 | 10000 |
|---|---|---|---|---|---|
| Log output | 0 | 1 | 2 | 3 | 4 |

Each tenfold increase produces only a small increase in the output. Therefore:

- Large values are compressed strongly.
- Small values are compressed much less.

---

### Relation to homomorphic filtering

In homomorphic filtering, the logarithm is used mainly to convert

$$f = i \times r \quad\text{into}\quad \ln(f) = \ln(i) + \ln(r)$$

However, the logarithm also performs dynamic range compression. Example:

| Original values | After logarithm |
|---|---|
| 10 | 2.3 |
| 100 | 4.6 |
| 1000 | 6.9 |

The large differences become much smaller. Therefore homomorphic filtering has two effects:

1. Converts multiplication into addition.
2. Compresses the dynamic range.

## Example

### Real-world example

Imagine a scene containing:

- A bright window.
- A darker room interior.

Intensity values: Window = 10000, Room = 100. Ratio: $10000 / 100 = 100$

After logarithm: $\log(10000) = 4$, $\log(100) = 2$. Ratio becomes: $4 / 2 = 2$

> The brightness difference is greatly reduced. Now details inside the room become easier to see.
