---
type: concept
subject: Machine learning
---
# RBF kernel

Index: [[Applied mathematics/Machine learning/index|Machine learning]]

Support Vector Machines can use different kernels depending on the dataset and the problem:

- Linear kernel
- Polynomial kernel
- Radial Basis Function (RBF) or Gaussian kernel
- Sigmoid kernel

The RBF kernel is the most commonly used because it handles nonlinear boundaries well without requiring manual feature engineering.

# Understanding the Gaussian (RBF) Kernel and Its Feature Space

![[rbf_kernel.png|520]]
*Figure: The RBF (Gaussian) kernel as a function of distance: similarity is 1 for identical points and falls to 0 with distance. Large γ makes it fall fast (each point influences only its close neighbours, risking overfitting); small γ makes it smooth and wide.*

## Key idea

### 1. The Gaussian Kernel

We start with the Gaussian (RBF) kernel:

$$K(x, x') = \exp\left(-\gamma\|x - x'\|^2\right)$$

This kernel measures similarity between two vectors based on their distance.

---

### 2. Expanding the Squared Distance

We use a basic identity from vector algebra (based on the definition of second norm of a vector $v$, where $v = x - x'$):

$$\|x - x'\|^2 = (x - x') \cdot (x - x')$$

Expanding this using distributivity:

$$= x \cdot x - x \cdot x' - x' \cdot x + x' \cdot x'$$

Since dot product is symmetric ($x \cdot x' = x' \cdot x$), we get:

$$= \|x\|^2 + \|x'\|^2 - 2\,x \cdot x'$$

This is just the vector version of $(a - b)^2 = a^2 + b^2 - 2ab$.

---

### 3. Decomposing the Kernel

Substitute the expansion into the kernel:

$$K(x, x') = \exp\left(-\gamma\left(\|x\|^2 + \|x'\|^2 - 2\,x \cdot x'\right)\right)$$

Split the exponential:

$$= \exp\left(-\gamma\|x\|^2\right) \cdot \exp\left(-\gamma\|x'\|^2\right) \cdot \exp\left(2\gamma\,x \cdot x'\right)$$

This separates the kernel into:

- a term depending only on $x$
- a term depending only on $x'$
- a term depending on their dot product

---

### 4. Expanding the Exponential

Use the Taylor series:

$$\exp(2\gamma\,x \cdot x') = \sum_{k=0}^{\infty} \frac{(2\gamma)^k}{k!}(x \cdot x')^k$$

So the kernel becomes an infinite sum of terms involving powers of $(x \cdot x')$.

---

### 5. Why (x·x')^k is a Kernel

A function is a valid kernel if it can be written as:

$$K(x, x') = \langle\varphi(x), \varphi(x')\rangle$$

So we must show that $(x \cdot x')^k$ has this form.

---

### 7. What Are Monomials?

A monomial is a product of variables raised to powers. Examples: $x_1$, $x_1x_2$, $x_1^2$, $x_1^2x_2$

For degree $k$, monomials look like $x_1^ax_2^b$ where $a + b = k$. Examples:

- $k = 2$ → $x_1^2,\ x_1x_2,\ x_2^2$
- $k = 3$ → $x_1^3,\ x_1^2x_2,\ x_1x_2^2,\ x_2^3$

These form the coordinates of the feature map.

---

### 8. Why the Square Roots Appear

When expanding $(x \cdot x')^k$, some terms appear multiple times (due to combinatorics). We rewrite coefficients like:

$$c\,f(x)\,f(x') = (\sqrt{c}\,f(x))(\sqrt{c}\,f(x'))$$

This ensures the expression matches an inner product exactly.

---

### 9. General Pattern

$$(x \cdot x')^k = \sum_{\text{all monomials of degree } k} c_\alpha\,m_\alpha(x)\,m_\alpha(x')$$

Define:

$$\varphi(x)_\alpha = \sqrt{c_\alpha}\,m_\alpha(x)$$

Then:

$$(x \cdot x')^k = \langle\varphi(x), \varphi(x')\rangle$$

So it is a valid kernel.

---

### 10. Why the Gaussian Kernel is Infinite-Dimensional

Recall:

$$\exp(2\gamma\,x \cdot x') = \sum_{k=0}^{\infty} \frac{(2\gamma)^k}{k!}(x \cdot x')^k$$

Each $k$ introduces all monomials of degree $k$. So the feature map includes:

- degree 0: 1
- degree 1: $x_1, x_2, \dots$
- degree 2: $x_1^2, x_1x_2, \dots$
- degree 3: $x_1^3, x_1^2x_2, \dots$
- and so on forever

> This never stops → infinitely many features.

---

### 11. Final Intuition

The Gaussian kernel is equivalent to:

- mapping input data into a space with all polynomial features of all degrees
- computing a linear dot product in that space

But:

- we never explicitly compute the feature map
- the kernel trick lets us compute everything efficiently

---

### Summary

- The distance identity comes from expanding dot products
- $(x \cdot x')^k$ is a kernel because it equals an inner product over monomials
- Monomials are products of variables like $x_1^ax_2^b$
- The Gaussian kernel is an infinite weighted sum of polynomial kernels
- Therefore, it corresponds to an infinite-dimensional feature space

---

### Expanding powers of a dot product

Using the multinomial theorem:

$$(x \cdot x')^n = \sum_{|\alpha| = n} \frac{n!}{\alpha_1!\,\alpha_2!\cdots\alpha_d!}\,x^\alpha\,x'^\alpha$$

where:

- $x^\alpha = x_1^{\alpha_1}x_2^{\alpha_2}\cdots x_d^{\alpha_d}$
- $|\alpha| = \alpha_1 + \alpha_2 + \dots + \alpha_d$

**Example in 2D, $n = 3$:**

$$(x_1x_1' + x_2x_2')^3 = 1 \cdot x_1^3x_1'^3 + 3 \cdot x_1^2x_2 \cdot x_1'^2x_2' + 3 \cdot x_1x_2^2 \cdot x_1'x_2'^2 + 1 \cdot x_2^3x_2'^3$$

This produces all monomials of total degree 3.

## Example

### 6. Concrete Examples (d = 2)

Let $x = (x_1, x_2)$, $x' = (x_1', x_2')$. Then $x \cdot x' = x_1x_1' + x_2x_2'$.

**Case k = 1:**

$$(x \cdot x') = x_1x_1' + x_2x_2'$$

Feature map: $\varphi(x) = (x_1, x_2)$

**Case k = 2:**

$$(x \cdot x')^2 = (x_1x_1' + x_2x_2')^2$$

Expand:

$$= x_1^2x_1'^2 + 2x_1x_2x_1'x_2' + x_2^2x_2'^2$$

Rewrite the middle term:

$$2x_1x_2x_1'x_2' = (\sqrt2\,x_1x_2)(\sqrt2\,x_1'x_2')$$

So:

$$(x \cdot x')^2 = (x_1^2)(x_1'^2) + (\sqrt2\,x_1x_2)(\sqrt2\,x_1'x_2') + (x_2^2)(x_2'^2)$$

Feature map: $\varphi(x) = (x_1^2,\ \sqrt2\,x_1x_2,\ x_2^2)$

**Case k = 3:**

$(x \cdot x')^3$ expands to:

$$= x_1^3x_1'^3 + 3x_1^2x_2x_1'^2x_2' + 3x_1x_2^2x_1'x_2'^2 + x_2^3x_2'^3$$

Feature map: $\varphi(x) = (x_1^3,\ \sqrt3\,x_1^2x_2,\ \sqrt3\,x_1x_2^2,\ x_2^3)$

---
