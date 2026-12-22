---
type: concept
level: 3-advanced
subject: Machine learning
source: mathematical_concepts/ML_kernels.py
tags: [math/machine-learning, level/3-advanced]
---
# Kernels and the kernel trick

Map: [[Machine learning (map)]] · Source: `mathematical_concepts/ML_kernels.py`


## Overview

Kernels and regularization are two central ideas in modern probability, statistics and machine learning. They often appear separately (kernel density estimation, ridge regression) and together (kernel ridge regression, smoothing splines, Gaussian processes).

---

## Part A — Kernels

### 1. What is a kernel?

- **Informal:** A kernel is a function $K(x, y)$ that measures similarity between points $x$ and $y$. Larger values mean more similar.
- **Formal (positive-definite kernel):** $K : X \times X \to \mathbb{R}$ is positive definite if for any finite set $\{x_1,\dots,x_n\}$ and any real coefficients $c_1,\dots,c_n$ we have

$$\sum_{i=1}^{n}\sum_{j=1}^{n} c_i\,c_j\,K(x_i, x_j) \ge 0.$$

This property ensures many useful mathematical consequences (existence of an associated reproducing kernel Hilbert space, or RKHS).

### 2. Common kernel examples (1D / Euclidean inputs)

| Kernel | Formula | Notes |
|---|---|---|
| Gaussian (RBF) | $K(x,y) = \exp\left(-\|x-y\|^2 / (2\sigma^2)\right)$ | Smooth, infinitely differentiable; controlled by length-scale $\sigma$. |
| Laplace | $K(x,y) = \exp\left(-\|x-y\| / \sigma\right)$ | |
| Polynomial | $K(x,y) = (x\cdot y + c)^d$ | |
| Linear | $K(x,y) = x\cdot y$ | A special polynomial kernel. |

These kernels are widely used in practice; each induces different notions of similarity and function smoothness.

### 3. Kernel trick (why kernels are powerful)

- Many algorithms depend only on dot products between features: $x\cdot y$. If we map $x$ to a (possibly infinite-dimensional) feature map $\varphi(x)$, dot products become $\varphi(x)\cdot\varphi(y)$.
- A positive-definite kernel $K(x,y)$ equals such a dot product: $K(x,y)=\varphi(x)\cdot\varphi(y)$ in some feature space.

> We can compute similarities via $K$ without ever computing $\varphi$ explicitly. This enables algorithms like kernel SVM, kernel PCA, etc.

### 4. Reproducing Kernel Hilbert Space (RKHS)

For a PD kernel $K$ there exists an RKHS $H$ of functions $f: X\to\mathbb{R}$ with inner product $\langle\cdot,\cdot\rangle_H$ such that:

- **(a)** For each $x$, $K(\cdot,x) \in H$.
- **(b) Reproducing property:** $f(x) = \langle f, K(\cdot,x)\rangle_H$ for all $f\in H$.

**Intuition:** $H$ is the space of functions that can be "built" from the kernel; the RKHS norm $\|f\|_H$ measures function complexity (roughly how wiggly/large it is in the kernel-induced geometry).

### 5. Kernel Density Estimation (KDE) — kernels used as weights

**Step-by-step KDE (1D):**

1. Suppose we have iid samples $x_1,\dots,x_n$ from an unknown density $p$.
2. Choose a kernel function $k(u)$ (commonly symmetric, integrates to 1, e.g., the standard normal density) and a bandwidth $h>0$.
3. KDE estimator at point $x$:

   $$\hat p_h(x) = \frac{1}{n}\sum_{i=1}^{n} \frac{1}{h}\,k\left(\frac{x - x_i}{h}\right).$$

   Equivalently, $\hat p_h$ is a sum of bumps centered at each sample; $h$ controls bump width.
4. **Bandwidth tradeoff:**
   - Small $h$ → low bias, high variance; $\hat p_h$ follows points closely, may overfit (spikes).
   - Large $h$ → high bias, low variance; $\hat p_h$ oversmooths, can miss structure.
5. **Asymptotic bias/variance (informal):**
   - Bias roughly $\propto h^2$ (for smooth densities and symmetric kernels).
   - Variance roughly $\propto 1/(nh)$.
   - Optimal tradeoff (minimizing mean integrated squared error) scales like $h \propto n^{-1/5}$ in 1D for smooth densities.

**Insightful example (KDE with Gaussian kernel):**

- Let $k(u) = (2\pi)^{-1/2}\exp(-u^2/2)$. Then

  $$\hat p_h(x) = \frac{1}{n}\sum \frac{1}{h}\,\varphi\left(\frac{x-x_i}{h}\right)$$

  where $\varphi$ is Gaussian pdf. If $n=100$ and $h=0.2$, each sample contributes a narrow Gaussian; with $h=1.5$ you get much smoother estimate.
- **Practical point:** bandwidth selection methods include cross-validation (likelihood or L2), plug-in rules, and heuristic rules (Silverman's rule of thumb).

---

## Part B — Regularization

### 1. Motivation

- In statistical estimation we face the **bias–variance tradeoff**: complex models can overfit (low bias, high variance); simple models can underfit (high bias, low variance).
- Regularization introduces a penalty on model complexity to stabilize estimation and reduce variance, often at the cost of a little bias, improving generalization.

### 2. Classical regularizers

- **Ridge (Tikhonov) regression (L2 penalty):** Given data $(X, y)$, solve

  $$\min_w \|y - Xw\|^2 + \lambda\|w\|^2.$$

  Closed-form solution: $\hat w = (X^TX + \lambda I)^{-1}X^Ty$.

  Interpretation: shrink coefficients toward zero; $\lambda$ controls shrinkage ($\lambda\to0$ ⇒ OLS; $\lambda\to\infty$ ⇒ coefficients → 0).
- **Lasso (L1 penalty):** $\min_w \|y - Xw\|^2 + \lambda\|w\|_1$. L1 produces sparsity (some coefficients exactly zero), but no closed-form; use convex optimization.
- **Elastic net:** combination of L1 and L2 to blend shrinkage + sparsity.

### 3. Why ridge works (intuition)

- Small eigenvalues of $X^TX$ cause instability in OLS (huge variance in directions with little data). Adding $\lambda$ shifts eigenvalues up by $\lambda$, stabilizing inversion.
- Ridge is equivalent to MAP estimation with Gaussian prior $w\sim N(0, \tau^2 I)$, where $\tau^2 = 1/\lambda$ (up to noise variance scaling).

### 4. Regularization as constrained optimization

Alternate view: ridge solution solves

$$\min \|y - Xw\|^2 \quad \text{subject to} \quad \|w\|^2 \le c.$$

This geometric view clarifies how regularization restricts the feasible set.

### 5. Smoothing splines and penalized function estimation

- We can estimate a function $f$ by minimizing

  $$\sum_{i=1}^{n} (y_i - f(x_i))^2 + \lambda\int (f''(t))^2\,dt.$$

  The penalty $\int(f'')^2$ measures curvature; minimizing yields a smooth function that interpolates the data in a balanced way. The solution is a natural cubic spline with knots at the $x_i$'s.
- This is a special case of RKHS regularization: the penalty is the RKHS norm for a particular kernel, so the representer theorem applies (see next part).

---

## Part C — Where kernels and regularization meet (deep connection)

### 1. Representer theorem (key step)

**Problem:** minimize over $f$ in an RKHS $H$

$$J(f) = L\big(f(x_1),\dots, f(x_n)\big) + \lambda\|f\|_H^2,$$

where $L$ depends only on values $f(x_i)$.

**Representer theorem:** any minimizer $f^*$ has the form

$$f^*(\cdot) = \sum_{i=1}^{n} \alpha_i\,K(\cdot, x_i).$$

So the infinite-dimensional problem reduces to an $n$-dimensional one in coefficients $\alpha = (\alpha_1,\dots,\alpha_n)$.

> This is why kernel methods are practical: you only need kernel evaluations $K(x_i, x_j)$.

### 2. Kernel ridge regression (KRR)

**Step-by-step derivation:**

1. Start from RKHS $H$ with kernel $K$. Minimize

   $$\sum_{i=1}^{n} (y_i - f(x_i))^2 + \lambda\|f\|_H^2.$$

2. By representer theorem, $f(\cdot)=\sum \alpha_j K(\cdot, x_j)$. Let $K$ be the $n\times n$ Gram matrix with $K_{ij}=K(x_i,x_j)$.
3. Define vector $f_{\text{vals}} = K\alpha$ (length $n$). The objective becomes

   $$\|y - K\alpha\|^2 + \lambda\,\alpha^TK\alpha.$$

4. Differentiate w.r.t. $\alpha$ and set to zero:

   $$-2K(y - K\alpha) + 2\lambda K\alpha = 0 \;\Rightarrow\; K(K\alpha - y + \lambda\alpha) = 0.$$

   If $K$ is positive definite, cancel $K$:

   $$(K + \lambda I)\,\alpha = y.$$

5. So $\alpha = (K + \lambda I)^{-1}y$, and prediction at new $x_*$ is

   $$\hat f(x_*) = k_*^T\alpha = k_*^T(K + \lambda I)^{-1}y,$$

   where $k_* = [K(x_*, x_1), \dots, K(x_*, x_n)]^T$.

**Interpretation:**

- KRR is ridge regression in feature space $\varphi$ where $K = \Phi\Phi^T$.
- $\lambda$ controls smoothness/complexity in the RKHS induced by $K$.
- Computationally, you invert an $n\times n$ matrix $(K + \lambda I)$.

### 3. Connection to Gaussian processes (GP)

- A Gaussian process with zero mean and covariance function $K$ implies that for noise model $y_i = f(x_i) + \varepsilon_i$ with $\varepsilon_i\sim N(0, \sigma^2)$, the posterior mean of $f$ at $x_*$ is

  $$f_{\text{post}}(x_*) = k_*^T(K + \sigma^2 I)^{-1}y.$$

- Compare with KRR: set $\lambda = \sigma^2$ and the KRR predictor equals the GP posterior mean. So kernel-based regularization has a probabilistic interpretation: the RKHS penalty corresponds to a Gaussian prior on functions when careful with scaling. This explains why kernels encode prior beliefs about smoothness.

### 4. Example — small KRR numerical illustration (conceptual)

- **Data:** $n=3$ points $x=[0,1,2]$ with $y=[1,2,1.5]$.
- **Kernel:** Gaussian with $\sigma=1$. Compute Gram matrix $K$ (3×3), add $\lambda$, invert, compute $\alpha=(K+\lambda I)^{-1}y$, then predict $\hat f$ at new $x_*$ using $k_*^T\alpha$. (This is straightforward linear algebra; numbers omitted here but can be computed with any numerical tool.)

### 5. Smoothing splines as kernel regularization

The cubic spline penalty $\int(f'')^2\,dt$ corresponds to an RKHS whose kernel is a particular function (the Green's function for a differential operator). Solving the penalized least squares yields the spline, which by representer theorem is a finite combination of kernel sections $K(\cdot, x_i)$.

---

## Part D — Bias–variance, regularization parameter selection, and kernel hyperparameters

### 1. Bias–variance tradeoff in kernel/regression contexts

- Bandwidth $h$ in KDE or length-scale $\sigma$ in RBF kernel and penalty $\lambda$ all control bias-variance.
- Small $\lambda$ (or small smoothing/big model capacity) → low bias, high variance. Large $\lambda$ → smoother function, higher bias, lower variance.

### 2. Tuning methods

- **Cross-validation (CV):** choose $\lambda$ and kernel hyperparameters by minimizing predictive error in held-out folds.
- **Generalized Cross-Validation (GCV):** an efficient, leave-one-out type measure for smoothing problems.
- **Marginal likelihood / evidence optimization:** for Gaussian process models, tune kernel hyperparameters by maximizing the marginal likelihood $p(y \mid \text{hyperparameters})$.
- **Information criteria:** AIC, BIC for model comparison (less common than CV for kernel methods).

---

## Part E — More examples and intuitions

### 1. Kernel PCA

PCA in feature space using kernel trick: center Gram matrix, solve eigenvalue problem $Kv = n\lambda v$; principal components in feature space are linear combos of $K(\cdot, x_i)$. Useful for nonlinear dimensionality reduction.

### 2. Example contrasting KDE and KRR

- **KDE** estimates density (nonparametric) by averaging local contributions (no training step besides choosing $h$).
- **KRR** estimates regression function from inputs to outputs by solving regularized least squares in RKHS.

Both use kernels but for different tasks: KDE uses kernel as a local smoother for densities; KRR uses kernel as basis functions plus regularization.

### 3. Gaussian process regression example (interpretative)

If you believe the function is smooth on length-scale $\ell$ (i.e., distant points are weakly correlated), choose RBF with $\sigma=\ell$. The GP posterior mean gives both a point estimate and a posterior variance at each $x_*$ (uncertainty estimate); KRR gives the mean but not the probabilistic variance unless you view it as a GP.

---

## Part F — Practical tips and pitfalls

1. **Scaling of inputs matters:** For RBF kernels, features should be on similar scales. Otherwise, one dimension dominates the distance.
2. **Kernel selection:** RBF is a safe default for smooth functions; polynomial kernels can be useful if you suspect polynomial relationships; choose based on prior knowledge and validate via cross-validation.
3. **Numerical stability:** Inverting $K+\lambda I$ can be expensive or ill-conditioned for large $n$. Remedies:
   - Use Cholesky decomposition.
   - Use low-rank approximations (Nyström, random Fourier features).
   - Use iterative solvers with preconditioning if $n$ is large.
4. **Interpretability:** Kernel methods (especially with complex kernels) can be less interpretable than sparse linear models; choose methods aligning with goals.

---

## Appendix — Some derivations and formulae (concise)

1. **KDE:** $\hat p_h(x) = \frac{1}{n}\sum_i \frac{1}{h}\,k\left(\frac{x-x_i}{h}\right)$.

   Asymptotic MSE tradeoff: Bias $\propto h^2$, Var $\propto 1/(nh)$ ⇒ optimal $h \propto n^{-1/5}$ (1D).
2. **Ridge closed form:** $\hat w = (X^TX + \lambda I)^{-1}X^Ty$.

   Equivalent to $\alpha$ solution in KRR: $\alpha = (K + \lambda I)^{-1}y$.
3. **GP predictive mean:** $f_{\text{post}}(x_*) = k_*^T(K + \sigma^2 I)^{-1}y$,

   predictive variance: $\operatorname{var} = K(x_*,x_*) - k_*^T(K + \sigma^2 I)^{-1}k_*$.

---

## Concluding intuition

> Kernels define similarity and a geometry on functions (the RKHS); regularization imposes a penalty that prefers simpler/smoother functions according to that geometry. Together they let you do flexible nonparametric estimation while controlling overfitting. Many familiar tools (ridge, splines, Gaussian processes, kernel machines) are different faces of the same underlying idea: choose a prior or penalty (via a kernel) and balance data fit against complexity (via $\lambda$).

## Topics

[[Dot product]] · [[Eigenvalues and eigenvectors]] · [[Kernels and SVM]] · [[Least squares]] · [[Maximum likelihood]] · [[Normal distribution (topic)]] · [[Parametric curves and surfaces]] · [[Principal component analysis]] · [[Splines and Bézier curves]] · [[Variance and standard deviation (topic)]]
