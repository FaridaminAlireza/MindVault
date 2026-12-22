---
type: concept
level: 3-advanced
subject: Machine learning
source: mathematical_concepts/ML_kernels_linear_transformation.py
tags: [math/machine-learning, level/3-advanced]
---
# Kernels as linear transformations

Map: [[Machine learning (map)]] · Source: `mathematical_concepts/ML_kernels_linear_transformation.py`

> [!abstract] Overview *(added)*
> A kernel $K(x, y)$ computes a dot product $\langle\phi(x), \phi(y)\rangle$ of feature vectors without building them. This note explains why such a kernel is linear in the feature space: linear combinations of feature vectors, the quadratic form $\alpha^\top K \alpha = \lVert \sum_i \alpha_i \phi(x_i) \rVert^2 \ge 0$ that makes every kernel matrix positive semi-definite, and worked examples. Context: [[Kernels and the kernel trick]], [[Kernels and quadratic forms]].

> [!warning] Check *(added)*
> Brownian kernel: the feature map $t \mapsto \mathbf{1}_{[0,t]}$ lives in the infinite-dimensional space $L^2$, so it is explicit but not finite-dimensional.

## 1. What precisely is a linear combination of feature vectors

A feature vector is a vector of numbers representing an object. A linear combination of feature vectors means you multiply each vector by a scalar and then add the results.

Given feature vectors $x_1, x_2, \dots, x_n$ and scalars $a_1, \dots, a_n$, a linear combination is:

$$v = a_1x_1 + a_2x_2 + \dots + a_nx_n.$$

**Example A (house features):** $x_A = [100, 3, 10]$, $x_B = [80, 2, 5]$

Linear combination: $2x_A + 3x_B$

| | |
|---|---|
| $2x_A$ | $[200, 6, 20]$ |
| $3x_B$ | $[240, 6, 15]$ |
| Sum | $[440, 12, 35]$ |

**Example B (2D vectors):** $v_1 = [1, 2]$, $v_2 = [3, 4]$

Linear combination: $0.5v_1 - 2v_2$

| | |
|---|---|
| $0.5v_1$ | $[0.5, 1]$ |
| $-2v_2$ | $[-6, -8]$ |
| Sum | $[-5.5, -7]$ |

A linear combination gives another vector in the same space and represents any vector you can make from scaling and adding the originals.

## 2. Importance of linear combinations in quadratic forms for the dot-product kernel

The dot-product kernel is simply $k(x_i, x_j) = x_i \cdot x_j$.

If you form a linear combination $v = a_1x_1 + a_2x_2 + \dots + a_nx_n$, then its squared length is:

$$v \cdot v = \sum_{i,j} a_i\,a_j\,(x_i \cdot x_j).$$

> The double summation is similar to a nested 'for loop' over $i=1..n$ and $j=1..n$ with the statement `ai aj (xi.xj)`.

Define the kernel (Gram) matrix $K$ where $K[i,j] = x_i \cdot x_j$. Then the squared length of the linear combination is:

$$v \cdot v = a^TKa.$$

This is a quadratic form. It shows:

- how the lengths of linear combinations depend on all pairwise similarities between feature vectors,
- why kernels must produce positive semidefinite matrices (so that $a^TKa$ is always $\ge 0$),
- and how kernel methods compute inner products without explicitly constructing the transformed features.

**Numeric illustration:** $x_1 = [1, 2]$, $x_2 = [3, 4]$. Kernel matrix:

$$K = \begin{bmatrix} 5 & 11 \\ 11 & 25 \end{bmatrix}$$

Take $a = [2, 1]$:

- Compute $Ka = [21, 47]$
- Compute $a^T(Ka) = 2\cdot21 + 1\cdot47 = 89$

**Direct check:** $2x_1 + 1x_2 = [5, 8]$; squared length $= 5^2 + 8^2 = 89$.

---

## A kernel matrix of dot products is positive semi-definite

A kernel matrix made from pairwise dot products is always positive semi-definite. This means: for any vector of coefficients $a = [a_1, a_2, \dots, a_n]$, the value $a^TKa$ is always greater than or equal to zero.

**Reason:** A kernel matrix $K$ is defined by $K[i,j] = x_i \cdot x_j$, where $x_i$ are real vectors. Take any coefficients $a_1, \dots, a_n$ and form the linear combination:

$$v = a_1x_1 + a_2x_2 + \dots + a_nx_n.$$

Now compute:

$$a^TKa = \sum_{i,j} a_i\,a_j\,(x_i \cdot x_j).$$

But this is exactly equal to $v \cdot v$. And $v \cdot v$ is the dot product of a vector with itself. A vector dotted with itself is always non-negative, because $v \cdot v = (\text{length of } v)^2$.

Since squared length can never be negative, we have:

$$a^TKa = v \cdot v \ge 0 \quad \text{for all choices of } a.$$

> Therefore, every kernel matrix formed from dot products is automatically positive semi-definite.

---

## K(x, z) = ⟨φ(x), φ(z)⟩_H — Hilbert space and feature map

A kernel can be written as:

$$K(x, z) = \langle\varphi(x), \varphi(z)\rangle_H \quad \text{(inner product of } \varphi(x) \text{ and } \varphi(z) \text{ in a Hilbert space } H\text{)}.$$

What this means:

### 1. Feature map φ

The function $\varphi$ maps the original input $x$ into a (possibly very high-dimensional) feature space.

**Example:** If $x$ is a real number, and the kernel is the polynomial kernel $K(x,z) = (1 + xz)^2$, then one possible feature map is:

$$\varphi(x) = [1,\ \sqrt2\,x,\ x^2].$$

Often $\varphi$ is very large or infinite-dimensional, and we never compute it directly. Instead, we compute $K(x,z)$, which gives the same result as the inner product of $\varphi(x)$ and $\varphi(z)$.

### 2. Hilbert space H

A Hilbert space is basically a vector space with:

- an inner product (to measure angles, dot-products, projections),
- completeness (limits of Cauchy sequences stay inside the space).

Euclidean space $\mathbb{R}^n$ is a simple example of a Hilbert space. But Hilbert spaces can be infinite-dimensional, such as spaces of functions.

> **The point:** $\varphi(x)$ does NOT have to live in regular finite-dimensional $\mathbb{R}^n$. It can live in a huge or infinite-dimensional Hilbert space $H$. The kernel trick lets us work *as if* we are doing inner products in that large space without ever leaving the original input space.

### 3. Why write K this way

The expression $K(x, z) = \langle\varphi(x), \varphi(z)\rangle_H$ means the kernel computes the similarity between $x$ and $z$ in the feature space. If we tried to compute $\varphi(x)$ explicitly, it might be very expensive or impossible. But computing $K(x,z)$ directly is easy.

### 4. Why this matters for SVMs and kernel methods

When training an SVM (or any kernel machine), the algorithm needs only inner products between feature vectors. Because those inner products equal $K(x,z)$, we never compute $\varphi(x)$ explicitly. This is the "kernel trick."

### 5. Positive semi-definiteness

The reason every valid kernel must be positive semi-definite is that $K(x, z)$ is literally an inner product in some Hilbert space. Inner products automatically generate positive semi-definite Gram matrices.

### 6. Example with numbers

Let $x = 2$, $z = 3$, and use the polynomial kernel $K(x,z) = (1 + xz)^2$.

$$K(x,z) = (1 + xz)^2 = 1 + x^2z^2 + 2xz$$

With the feature map $\varphi(x) = [1, \sqrt2\,x, x^2]$, we have:

- $\varphi(2) = [1, 2\sqrt2, 4]$
- $\varphi(3) = [1, 3\sqrt2, 9]$

Compute the inner product:

$$1\cdot1 + (2\sqrt2)(3\sqrt2) + 4\cdot9 = 1 + (2\cdot3\cdot2) + 36 = 1 + 12 + 36 = 49$$

And indeed: $K(2,3) = (1 + 2\cdot3)^2 = (1 + 6)^2 = 49$.

So $K(x, z)$ matches the inner product in the feature space without needing to compute $\varphi(x)$ explicitly.

---

## Is a kernel always a dot product of its pairs?

*Every valid kernel is equivalent to a dot product in some feature space, but not always in the original space.*

A kernel $K(x, z)$ does not always look like a dot product in the original input space. However, if $K$ is a valid (Mercer) kernel, then

$$K(x, z) = \langle\varphi(x), \varphi(z)\rangle$$

for some feature map $\varphi$ into some Hilbert space. This means:

1. **A kernel may not look like a dot product.** Examples:

   | Kernel | Formula |
   |---|---|
   | RBF kernel | $K(x,z) = \exp\left(-\|x - z\|^2 / (2\sigma^2)\right)$ |
   | Brownian kernel | $K(x,z) = \min(x, z)$ |
   | Polynomial kernel | $K(x,z) = (1 + x \cdot z)^d$ |

   None of these look like dot products in the original space.
2. **But every *valid* kernel is always a dot product in some (possibly huge or infinite-dimensional) Hilbert space.** There always exists a feature map $\varphi$ such that $K(x,z) = \langle\varphi(x), \varphi(z)\rangle_H$.
3. **The feature map φ is often impossible to write down.** For the RBF kernel, $\varphi(x)$ is infinite-dimensional. The kernel trick avoids explicitly computing $\varphi$.
4. **So in brief:**
   - In the input space: not always a dot product.
   - In some transformed feature space: always a dot product.

> If a function cannot be written as a dot product in some Hilbert space, then it is not a valid kernel and will not produce a positive semi-definite Gram matrix.

---

## A Hilbert space is not the dot product itself

A Hilbert space is the *type of space* where those transformed features live. More precisely:

1. A Hilbert space is a vector space with an inner product and completeness. It generalizes Euclidean space (like $\mathbb{R}^n$), but can also be infinite-dimensional.
2. When we talk about kernels, we say there exists a feature map $\varphi(x)$ that sends $x$ into some Hilbert space $H$.
3. In that Hilbert space, we can compute an inner product: $\langle\varphi(x), \varphi(z)\rangle_H$
4. The kernel is defined to be exactly that inner product: $K(x, z) = \langle\varphi(x), \varphi(z)\rangle_H$

So the Hilbert space is:

- the space containing $\varphi(x)$, $\varphi(z)$, etc.
- the space where the dot product (inner product) is defined.

You can think of it like this:

- Original data $x$ lives in input space $X$.
- We transform $x \to \varphi(x)$, which lives in a Hilbert space $H$.
- In $H$, we can take inner products.
- The kernel lets us compute that inner product without constructing $\varphi(x)$.

> So: a Hilbert space is not the dot product. It is the environment (the mathematical space) in which dot products of transformed features are defined.

---

## Example: Polynomial kernel of degree 2

Kernel definition:

$$K(x, z) = (1 + x \cdot z)^2$$

This kernel is a valid Mercer kernel and has a finite-dimensional feature map $\varphi$ that makes $K(x, z)$ equal to an inner product $\langle\varphi(x), \varphi(z)\rangle$ in a feature space.

### 1. Feature map for scalar inputs (x is a real number)

If $x \in \mathbb{R}$ (a scalar), one valid feature map is:

$$\varphi(x) = [1,\ \sqrt2\,x,\ x^2]$$

Check algebraically that the inner product equals the kernel:

$$\begin{aligned}
\langle\varphi(x), \varphi(z)\rangle &= 1\cdot1 + (\sqrt2\,x)(\sqrt2\,z) + x^2z^2 \\
&= 1 + 2xz + x^2z^2 \\
&= (1 + xz)^2
\end{aligned}$$

So $K(x, z) = \langle\varphi(x), \varphi(z)\rangle$.

**Numeric scalar example:** Let $x = 2$, $z = 3$.

- $\varphi(2) = [1, 2\sqrt2, 4]$
- $\varphi(3) = [1, 3\sqrt2, 9]$
- Inner product: $1\cdot1 + (2\sqrt2)(3\sqrt2) + 4\cdot9 = 1 + (2\cdot3\cdot2) + 36 = 1 + 12 + 36 = 49$.
- Kernel directly: $(1 + 2\cdot3)^2 = (1 + 6)^2 = 49$.

They match.

### 2. Feature map for 2D vectors (x = [x₁, x₂])

For $x \in \mathbb{R}^2$, expand $(1 + x\cdot z)^2 = 1 + 2(x\cdot z) + (x\cdot z)^2$. A convenient explicit feature map $\varphi(x)$ that reproduces this (one correct choice) is:

$$\varphi(x) = [1,\ \sqrt2\,x_1,\ \sqrt2\,x_2,\ x_1^2,\ \sqrt2\,x_1x_2,\ x_2^2]$$

This is a 6-dimensional vector. The $\sqrt2$ factors ensure cross-terms combine correctly in the inner product.

**Check structure:** when you take $\langle\varphi(x), \varphi(z)\rangle$ you get

$$1 + 2(x_1z_1 + x_2z_2) + (x_1^2z_1^2 + 2x_1x_2z_1z_2 + x_2^2z_2^2)$$

which equals $(1 + x\cdot z)^2$.

**Numeric 2D example:** Let $x = [1, 2]$, $z = [3, 4]$.

Compute $\varphi(x)$:

$$\varphi(x) = [1,\ \sqrt2\cdot1,\ \sqrt2\cdot2,\ 1^2,\ \sqrt2\cdot1\cdot2,\ 2^2] = [1, \sqrt2, 2\sqrt2, 1, 2\sqrt2, 4]$$

Compute $\varphi(z)$:

$$\varphi(z) = [1,\ \sqrt2\cdot3,\ \sqrt2\cdot4,\ 3^2,\ \sqrt2\cdot3\cdot4,\ 4^2] = [1, 3\sqrt2, 4\sqrt2, 9, 12\sqrt2, 16]$$

Inner product:

$$\begin{aligned}
\langle\varphi(x), \varphi(z)\rangle &= 1\cdot1 + (\sqrt2)(3\sqrt2) + (2\sqrt2)(4\sqrt2) + 1\cdot9 + (2\sqrt2)(12\sqrt2) + 4\cdot16 \\
&= 1 + 3\cdot2 + (2\cdot4)\cdot2 + 9 + (2\cdot12)\cdot2 + 64 \\
&= 1 + 6 + 16 + 9 + 48 + 64 \\
&= 144
\end{aligned}$$

Direct kernel: $x\cdot z = 1\cdot3 + 2\cdot4 = 3 + 8 = 11$, so $K(x,z) = (1 + 11)^2 = 12^2 = 144$. They match.

### 3. Gram matrix for a small dataset and positive semidefiniteness

Take three points in $\mathbb{R}^2$: $p_1 = [1,2]$, $p_2 = [3,4]$, $p_3 = [0,1]$. Compute pairwise kernels $K_{ij} = (1 + p_i \cdot p_j)^2$ to build Gram matrix $K$.

Example computations (showing the process):

| Dot product | Kernel entry |
|---|---|
| $p_1\cdot p_1 = 1\cdot1 + 2\cdot2 = 5$ | $K_{11} = (1 + 5)^2 = 36$ |
| $p_1\cdot p_2 = 1\cdot3 + 2\cdot4 = 11$ | $K_{12} = (1 + 11)^2 = 144$ |
| $p_1\cdot p_3 = 1\cdot0 + 2\cdot1 = 2$ | $K_{13} = (1 + 2)^2 = 9$ |
| $p_2\cdot p_2 = 3\cdot3 + 4\cdot4 = 25$ | $K_{22} = (1 + 25)^2 = 676$ |
| $p_2\cdot p_3 = 3\cdot0 + 4\cdot1 = 4$ | $K_{23} = (1 + 4)^2 = 25$ |
| $p_3\cdot p_3 = 0\cdot0 + 1\cdot1 = 1$ | $K_{33} = (1 + 1)^2 = 4$ |

Gram matrix:

$$K = \begin{bmatrix} 36 & 144 & 9 \\ 144 & 676 & 25 \\ 9 & 25 & 4 \end{bmatrix}$$

This $K$ is positive semidefinite.

### 4. Summary

- The polynomial kernel $K(x,z) = (1 + x\cdot z)^2$ is exactly an inner product $\langle\varphi(x), \varphi(z)\rangle$ in a finite-dimensional feature space.
- We can either compute $K$ directly (cheap) or map to $\varphi(x)$ and compute an explicit dot product (explicit, sometimes more costly).
- Kernel methods use $K$ directly (kernel trick). For polynomial kernels of finite degree you can write $\varphi$ explicitly; for kernels like RBF you cannot (it's infinite-dimensional), yet the kernel still represents an inner product in some Hilbert space.

---

## Brownian kernel and RBF (Gaussian) kernel

*Definitions, examples, proofs they are inner products (positive semidefinite), and applications*

### Applications of Brownian kernel

- Modeling stochastic processes with Brownian motion covariance (Gaussian process models of random walk / integrated noise).
- Nonparametric regression when the prior on functions is a Brownian motion (e.g., smoothing splines connection).
- Time-series / functional data contexts where cumulative or integrated behavior is natural.

### RBF (Radial Basis Function) / Gaussian kernel

**Definition** (Euclidean input $x, z \in \mathbb{R}^d$):

$$K_G(x, z) = \exp\left(-\frac{\|x - z\|^2}{2\sigma^2}\right)$$

Equivalent common form uses parameter $\gamma = 1/(2\sigma^2)$: $K(x,z) = \exp(-\gamma\|x-z\|^2)$.

**Example (numeric, 2D points):** Let $x_1 = [1,2]$, $x_2 = [3,4]$, choose $\sigma = 1$ (so $2\sigma^2 = 2$).

- Compute squared distance: $\|x_1 - x_2\|^2 = (1-3)^2 + (2-4)^2 = 4 + 4 = 8$.
- $K_G(x_1,x_2) = \exp(-8/2) = \exp(-4) \approx 0.018315$.

**Applications of RBF kernel:**

- Support Vector Machines with RBF kernel: flexible nonlinear boundary, widely used default kernel.
- Gaussian Process regression with squared-exponential kernel: smooth function priors, interpolation, uncertainty quantification.
- Kernel density estimation variants, kernel PCA, manifold learning — generally anywhere flexible, infinitely-smooth similarity is desirable.
- RBF is universal: with appropriate parameters it can approximate any continuous function on compact sets (powerful for nonparametric learning).

### Comparison, feature maps, and intuitive differences

**Feature maps (explicit):**

- **Brownian kernel:** finite, explicit feature map $\varphi(t) = 1_{[0,t]}$ in $L^2([0,\infty))$. Feature vectors are "cumulative indicators"; the RKHS functions generated are integrated / non-smooth (Brownian sample paths are nowhere differentiable).
- **RBF kernel:** feature map is infinite-dimensional. One constructive viewpoint is random Fourier features: $\varphi(x) = \left(\sqrt2\cos(w\cdot x + b)\right)_w$ as a function indexed by $w$ with $w$ drawn from Gaussian spectral density. Another viewpoint: $\varphi(x) = k(x, \cdot)$ in the RKHS (function-valued feature).

**Smoothness and behavior:**

- Brownian kernel produces functions with roughness like Brownian motion (not differentiable). It encodes cumulative / integrated structure and grows with time.
- RBF kernel produces very smooth functions (infinitely differentiable) and enforces local, rapidly decaying similarity with distance.

### Short worked examples summary (raw numbers)

**Brownian example:** Times $t_1=1$, $t_2=2$

$$K_B = \begin{bmatrix} 1 & 1 \\ 1 & 2 \end{bmatrix}$$

For any $a = [a_1, a_2]$, $a^TK_Ba = E[(a_1B_1 + a_2B_2)^2] \ge 0$.

**RBF example:** Points $x_1=[1,2]$, $x_2=[3,4]$, $\sigma=1$

- $\|x_1-x_2\|^2 = 8$
- $K_G(x_1,x_2) = \exp(-8/2) = \exp(-4) \approx 0.018315$.

Gram matrix with self-similarity $K_G(x_1,x_1)=1$, $K_G(x_2,x_2)=1$:

$$K = \begin{bmatrix} 1 & 0.018315 \\ 0.018315 & 1 \end{bmatrix}$$

This matrix is PSD (eigenvalues $1\pm0.018315$ positive).

## Topics

[[Dot product]] · [[Kernels and SVM]] · [[Normal distribution (topic)]] · [[Parametric curves and surfaces]] · [[Quadratic form]]
