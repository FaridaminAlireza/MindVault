---
type: concept
level: 3-advanced
subject: Machine learning
source: mathematical_concepts/ML_kernel_functions.py
tags: [math/machine-learning, level/3-advanced]
---
# Kernel functions

Map: [[Machine learning (map)]] · Source: `mathematical_concepts/ML_kernel_functions.py`


> **Short SVM note (one line):** A support-vector machine (SVM) in its dual form uses only inner products between data points; a kernel is a function that computes an inner product in some feature space so the SVM can operate as if it worked in that space without explicitly mapping data there.

## 1. What a kernel is — precise definition

A kernel $K$ is a function $K: X \times X \to \mathbb{R}$ ($X$ is the input space, e.g. $\mathbb{R}^d$) with the property that there exists a (possibly infinite-dimensional) Hilbert space $H$ and a mapping $\varphi: X \to H$ such that

$$K(x,z) = \langle\varphi(x), \varphi(z)\rangle_H \quad \text{for every } x,z \in X.$$

When such $\varphi$ exists we call $K$ a **positive-definite kernel** or **reproducing kernel**. The mapping $\varphi$ is called a **feature map** and $H$ is the associated **feature space** or **RKHS**.

## 2. Two basic, necessary properties you must check

**(a) Symmetry:** $K(x,z) = K(z,x)$ for all $x,z$.

**(b) Positive semidefiniteness (PSD) on every finite set:** For any finite set $\{x_1,\dots,x_n\}$ and any vector $c \in \mathbb{R}^n$,

$$c^TKc = \sum_{i,j=1}^{n} c_i\,c_j\,K(x_i,x_j) \ge 0.$$

Here $K$ denotes the $n \times n$ Gram matrix with entries $K(x_i,x_j)$. PSD is the key property that characterizes kernels that come from inner products.

**Proof that an inner-product kernel is PSD (short, exact).** Assume $K(x,z) = \langle\varphi(x),\varphi(z)\rangle_H$. Let $c = (c_1,\dots,c_n) \in \mathbb{R}^n$. Then

$$c^TKc = \sum_{i,j} c_i\,c_j\,\langle\varphi(x_i), \varphi(x_j)\rangle = \left\langle\sum_i c_i\varphi(x_i), \sum_j c_j\varphi(x_j)\right\rangle = \left\|\sum_i c_i\varphi(x_i)\right\|_H^2 \ge 0.$$

Thus any valid kernel generates PSD Gram matrices.

## 3. Closure properties — how to build new kernels from old

*(useful, proven facts)* If $K_1$ and $K_2$ are kernels on $X$, then:

- For any $\alpha \ge 0$, $\alpha K_1$ is a kernel.
- $K_1 + K_2$ is a kernel (sum preserves PSD).
- $K_1 \cdot K_2$ (pointwise product) is a kernel (Schur product theorem + feature map argument).
- If $f: X \to \mathbb{R}$ and $h(x) = f(x)$ is any function, then $K(x,z) = h(x)h(z)$ is a kernel (rank-1 kernel).
- If $\{K_m\}$ is a sequence of kernels and $K_m \to K$ pointwise with nonnegative coef. limits in an appropriate series expansion, $K$ can be a kernel (pointwise limit under conditions).

These follow from the fact that PSD matrices are closed under positive scaling, addition, and the Schur (elementwise) product, and multiplication by $h(x)h(z)$ corresponds to similarity transform by diagonal matrix.

## 4. Practical ways to test whether a function K is a kernel

- **Method A (finite test):** For any finite sample $\{x_1,\dots,x_n\}$, compute Gram matrix $K_{ij} = K(x_i,x_j)$. Check $K$ is symmetric and all eigenvalues $\ge 0$ (or attempt Cholesky decomposition). If this holds for arbitrary finite sets, $K$ is PSD.
- **Method B (construct φ):** Exhibit an explicit $\varphi$ mapping and show $K(x,z) = \langle\varphi(x),\varphi(z)\rangle$. This proves $K$ is a kernel.
- **Method C (closure rules):** Express $K$ as sums/products/positive scalings of known kernels. If you can write $K$ as compositions from known kernels (linear, polynomial, Gaussian, etc.) using closure operations, $K$ is valid.
- **Method D (series expansion):** Express $K$ as $\sum_k \alpha_k K_k$ where $\alpha_k \ge 0$ and each $K_k$ is a PSD kernel; then $K$ is PSD.

## 5. Concrete kernels and why they are kernels

### 5.1 Linear kernel

$$K(x,z) = x^Tz.$$

Feature map: $\varphi(x)=x$ ($H = \mathbb{R}^d$). Gram $= XX^T$. PSD obvious.

### 5.2 Polynomial kernel (homogeneous)

$$K(x,z) = (x^Tz)^d \quad (d \text{ positive integer})$$

Feature map: all monomials of degree $d$. Example $d = 2$ with $x \in \mathbb{R}^2$:

$$K(x,z) = (x_1z_1 + x_2z_2)^2 = x_1^2z_1^2 + 2x_1x_2z_1z_2 + x_2^2z_2^2.$$

So $\varphi(x) = (x_1^2,\ \sqrt2\,x_1x_2,\ x_2^2)$. Check $\langle\varphi(x),\varphi(z)\rangle$ equals $K(x,z)$.

General $d$: $\varphi(x)$ contains all degree-$d$ monomials (with appropriate combinatorial √coefficients). Finite-dimensional, PSD.

### 5.3 Polynomial kernel with bias and scale

$$K(x,z) = (\gamma\,x^Tz + c)^d, \quad \gamma>0,\ c \ge 0.$$

This expands via binomial theorem into nonnegative-weighted sums of $(x^Tz)^k$ terms, each PSD; therefore the whole kernel is PSD.

### 5.4 Gaussian RBF kernel (very common)

$$K(x,z) = \exp\left(-\frac{\|x - z\|^2}{2\sigma^2}\right) \quad \text{or} \quad K(x,z) = \exp\left(-\gamma\|x - z\|^2\right),\ \gamma>0.$$

Two short proofs that it is PSD:

**Proof via product and power series decomposition (elementary, constructive).** Start from the identity

$$\|x - z\|^2 = \|x\|^2 + \|z\|^2 - 2x^Tz.$$

Then

$$K(x,z) = \exp(-\gamma\|x - z\|^2) = \exp(-\gamma\|x\|^2) \cdot \exp(-\gamma\|z\|^2) \cdot \exp(2\gamma\,x^Tz).$$

(Here $\exp(-\gamma\|x\|^2)$ is a scalar function of $x$ only.) Now expand the last factor using the exponential series:

$$\exp(2\gamma\,x^Tz) = \sum_{k=0}^{\infty} \frac{(2\gamma)^k}{k!}(x^Tz)^k.$$

- Each kernel $(x^Tz)^k$ is PSD (polynomial kernel of degree $k$).
- A nonnegative weighted sum (coefficients $(2\gamma)^k/k! > 0$) of PSD kernels is PSD.
- Finally, multiplying a PSD kernel by $h(x)h(z)$ with $h(x)=\exp(-\gamma\|x\|^2)$ preserves PSD because Gram is $DK_0D$ where $D$ is diagonal with entries $h(x_i)$.

Thus $K$ is PSD. Therefore Gaussian RBF is a valid kernel. (This is a constructive proof showing an explicit expansion; it avoids advanced Fourier/Bochner machinery but is equivalent in spirit.)

**Alternative standard proof uses Bochner's theorem:** a continuous, shift-invariant kernel $K(x,z)=\psi(x-z)$ is positive definite iff $\psi$ is the Fourier transform of a nonnegative measure. The Gaussian's Fourier transform is Gaussian (positive), so the kernel is PSD. This uses Fourier analysis and is standard in theory references.

### 5.5 Sigmoid kernel (tanh)

$$K(x,z) = \tanh(\alpha\,x^Tz + c).$$

This resembles one layer of a neural net. It is not universally PSD for all $\alpha, c$; for some parameter ranges it is PSD but for others it is not.

> You cannot assume it is a kernel unless you verify PSD for your parameter choice or your solver supports indefinite kernels.

## 6. Worked example: polynomial kernel degree 2 in general d, explicit φ and dimension

Let $x \in \mathbb{R}^d$. Consider $K(x,z) = (x^Tz)^2$. Expand:

$$(x^Tz)^2 = \sum_{i=1}^{d}\sum_{j=1}^{d} x_i\,x_j\,z_i\,z_j.$$

The feature map $\varphi(x)$ can be taken as all pairwise products $x_ix_j$, but to get an orthonormal-like scaling you usually take:

- For $i = j$: component $\sqrt1 \cdot x_i^2$.
- For $i < j$: component $\sqrt2 \cdot x_i\,x_j$.

Then $\varphi(x)$ has dimension $m = d(d+1)/2$. Check $\langle\varphi(x),\varphi(z)\rangle$ reproduces $(x^Tz)^2$.

**Worked numeric demonstration (small $d=2$).** $x = (x_1,x_2)$, $z=(z_1,z_2)$.

$$K(x,z) = (x_1z_1 + x_2z_2)^2 = x_1^2z_1^2 + 2x_1x_2z_1z_2 + x_2^2z_2^2.$$

Take $\varphi(x) = (x_1^2,\ \sqrt2\,x_1x_2,\ x_2^2)$. Compute inner product:

$$\langle\varphi(x),\varphi(z)\rangle = x_1^2z_1^2 + 2x_1x_2z_1z_2 + x_2^2z_2^2 = K(x,z).$$

This is exact and finite-dimensional.

## 7. Concrete toy example: XOR and degree-2 polynomial kernel (worked)

**Data:** four points in $\mathbb{R}^2$:

| Point | Coordinates | Label | $\varphi(x) = (x_1^2, \sqrt2\,x_1x_2, x_2^2)$ |
|---|---|---|---|
| A | (1,1) | +1 | $(1, \sqrt2, 1)$ |
| B | (−1,−1) | +1 | $(1, \sqrt2, 1)$ (same as A) |
| C | (1,−1) | −1 | $(1, -\sqrt2, 1)$ |
| D | (−1,1) | −1 | $(1, -\sqrt2, 1)$ |

These are not linearly separable in $\mathbb{R}^2$. Map by $\varphi(x) = (x_1^2, \sqrt2\,x_1x_2, x_2^2)$.

> Now classes are separated by the sign of the second coordinate of $\varphi$: if second coordinate > 0 then +1, else −1. So a linear separator exists in φ-space. The polynomial kernel $(x^Tz)^2$ computes inner products in that space without explicitly forming the 3-dimensional vectors.

## 8. Gram matrix example and PSD check (explicit small Gram)

Take three points in $\mathbb{R}^2$: $x_1=(1,0)$, $x_2=(0,1)$, $x_3=(1,1)$. Use polynomial degree 2 kernel $K(x,z)=(x^Tz)^2$.

**Compute K:**

| | |
|---|---|
| $K_{11} = (1\cdot1 + 0\cdot0)^2$ | 1 |
| $K_{22} = (0\cdot0 + 1\cdot1)^2$ | 1 |
| $K_{33} = (1\cdot1 + 1\cdot1)^2$ | 4 |
| $K_{12} = (1\cdot0 + 0\cdot1)^2$ | 0 |
| $K_{13} = (1\cdot1 + 0\cdot1)^2$ | 1 |
| $K_{23} = (0\cdot1 + 1\cdot1)^2$ | 1 |

Gram matrix:

$$K = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \\ 1 & 1 & 4 \end{bmatrix}$$

**Check PSD:** compute eigenvalues or check quadratic form. One quick check: for any vector $c=(c_1,c_2,c_3)$,

$$c^TKc = \left\|\sum_i c_i\varphi(x_i)\right\|^2 \ge 0$$

by feature-map proof. Numerically the eigenvalues are positive (approx values: one small positive, others larger), so PSD holds.

## 9. Representer-type consequence (short)

For many regularized learning problems in RKHS with kernel $K$, the optimal solution can be written as a finite linear combination of kernel evaluations at training points:

$$f^*(\cdot) = \sum_{i=1}^{n} \alpha_i\,K(x_i, \cdot).$$

This explains why kernel methods produce decision functions built from kernels centered at data points (support vectors in SVMs).

## 10. More on intuition: what kernels "do"

- A kernel defines **similarity**. $K(x,z)$ large → $x$ and $z$ are similar in the feature space induced by $K$.
- Different kernels encode different notions of similarity:
  - **Linear:** similarity by dot product (angle and magnitude).
  - **Polynomial:** similarity by matching low- or higher-order interactions (products of features).
  - **RBF:** similarity by proximity; decays with Euclidean distance.
- The effective capacity (complexity) of the model depends on the kernel choice and its hyperparameters (degree $d$, $\gamma$ for RBF, etc.). RBF corresponds to an infinite-dimensional feature space and can represent very complex boundaries; polynomial kernels of low degree produce simpler decision surfaces.

## 11. When a kernel might be invalid or problematic

- If $K$ is not symmetric or Gram matrices are not PSD, optimization problems that assume convexity (like SVM dual) can fail or become non-convex.
- **Numerical issues:** even valid kernels can produce Gram matrices that are ill-conditioned (very small eigenvalues), causing numerical instability. Regularization (adding small $\lambda$ to diagonal) is common: replace $K$ by $K + \lambda I$.

## 12. How to choose and tune kernels (practical rules)

- Start with **linear** kernel for high-dimensional, linearly separable or roughly linear problems.
- Use **RBF** as a default when you expect locality/smoothness; tune $\gamma$ (or $\sigma$) and regularization $C$.
- Use **polynomial** if you suspect explicit polynomial interactions matter; low degree (2 or 3) often suffices.
- Cross-validate kernel hyperparameters on held-out data.
- Scale/standardize features before using RBF or polynomial kernels: feature scales affect distances and inner-products.

## 13. Summary checklist for verifying or building a kernel

- **Symmetry:** check $K(x,z) = K(z,x)$.
- **PSD on samples:** compute Gram matrix on varied finite samples, check eigenvalues $\ge 0$ (or attempt Cholesky).
- If you can express $K$ as combinations (sum, product, positive scale) of known kernels, it is valid.
- If you can exhibit $\varphi$ such that $K(x,z)=\langle\varphi(x),\varphi(z)\rangle$, you are done.
- Remember special-case kernels like tanh may fail PSD — verify before using.

## 14. Final concise proofs offered in this text

- Proof that inner-product kernels yield PSD Gram matrices (given in section 2).
- Elementary constructive proof that Gaussian RBF is PSD using series expansion and the product decomposition (section 5.4).
- Explicit derivation of $\varphi$ for polynomial kernel degree 2 and the XOR separability example (sections 6 and 7).

---

If you want, next I can:

- give more worked-out numerical examples (explicit α solving or small QP) using a chosen kernel;
- produce plain ASCII code (Python/numpy) that computes Gram matrices and tests PSD for arbitrary $K$;
- or provide a short list of exercises with answers to test your understanding.

Tell me which of those (if any) you want, and I'll include it as raw text as well.

## Topics

[[Dot product]] · [[Eigenvalues and eigenvectors]] · [[Kernels and SVM]] · [[LU and Cholesky decomposition]] · [[Normal distribution (topic)]]
