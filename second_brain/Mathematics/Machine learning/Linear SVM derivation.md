---
type: concept
level: 3-advanced
subject: Machine learning
source: mathematical_concepts/ML_support_vector_machines.py
part_of: "[[Support vector machines]]"
tags: [math/machine-learning, level/3-advanced]
---
# Linear SVM derivation

Part 2 of [[Support vector machines]] · Map: [[Machine learning (map)]]

> [!warning] Check *(added)*
> KKT table: $\alpha_i(C - \alpha_i) = 0$ is not a KKT condition; the real one is $\mu_i \xi_i = 0$ with $\mu_i = C - \alpha_i$. XOR example: for $x_1x_2 = +1$ the middle feature coordinate is $+\sqrt2$, not $\pm\sqrt2$.

*Linear SVM — mathematical derivation*

## 1. Problem statement (hard-margin linear SVM)

Given training data $\{(x_i, y_i)\}$ for $i = 1..n$, $x_i \in \mathbb{R}^d$, $y_i \in \{+1, -1\}$.

For the linearly separable case the SVM finds a hyperplane $w\cdot x + b = 0$ that separates the classes and maximizes the margin. The margin is $2/\|w\|$, so maximizing margin is equivalent to minimizing $\|w\|^2$.

**Primal optimization problem (hard margin):**

$$\min_{w,b}\ \frac12\|w\|^2 \quad \text{subject to} \quad y_i(w\cdot x_i + b) \ge 1 \ \text{ for all } i = 1..n$$

## 2. Form Lagrangian

Introduce Lagrange multipliers $\alpha_i \ge 0$ (one per constraint). The Lagrangian $L(w,b,\alpha)$ is:

$$L(w,b,\alpha) = \frac12\|w\|^2 - \sum_{i=1}^{n} \alpha_i\left[y_i(w\cdot x_i + b) - 1\right]$$

This mixes primal variables $(w,b)$ and dual variables $\alpha$.

## 3. Stationarity conditions (partial derivatives = 0)

Set derivatives of $L$ wrt $w$ and $b$ to zero (these eliminate primal variables in favor of $\alpha$):

$$\frac{\partial L}{\partial w} = 0 \;\Rightarrow\; w - \sum_{i=1}^{n} \alpha_i y_i x_i = 0 \;\Rightarrow\; w = \sum_{i=1}^{n} \alpha_i y_i x_i$$

$$\frac{\partial L}{\partial b} = 0 \;\Rightarrow\; -\sum_{i=1}^{n} \alpha_i y_i = 0 \;\Rightarrow\; \sum_{i=1}^{n} \alpha_i y_i = 0$$

So the optimal $w$ is a linear combination of training vectors weighted by $\alpha_i y_i$. Only those with $\alpha_i > 0$ matter (these are the **support vectors**).

## 4. Write the dual objective

Plug $w$ expression back into $L$ and remove $w,b$ to get the dual (an optimization in $\alpha$ only). Compute:

$$L(w,b,\alpha) = \frac12\|w\|^2 - \sum_i \alpha_i\left[y_i(w\cdot x_i + b) - 1\right]$$

But after substitution and simplification, the dual becomes

**Dual problem (quadratic program):**

$$\max_{\alpha \ge 0}\ W(\alpha) = \sum_{i=1}^{n} \alpha_i - \frac12\sum_{i=1}^{n}\sum_{j=1}^{n} \alpha_i\alpha_j\,y_iy_j\,(x_i\cdot x_j) \quad \text{subject to} \quad \sum_{i=1}^{n} \alpha_i y_i = 0$$

This is a convex QP in $\alpha$. The kernelized version will replace $x_i\cdot x_j$ by $K(x_i,x_j)$.

## 5. KKT conditions and support vectors

Karush–Kuhn–Tucker (KKT) complementary slackness tells us:

- $\alpha_i \ge 0$
- $y_i(w\cdot x_i + b) - 1 \ge 0$
- $\alpha_i\left[y_i(w\cdot x_i + b) - 1\right] = 0$ (complementary slackness)

Thus either $\alpha_i = 0$ (point is not a support vector) or $y_i(w\cdot x_i + b) = 1$ (point lies exactly on the margin). The points with $\alpha_i > 0$ are support vectors; they determine $w$ and $b$.

## 6. Recover w and b

Once $\alpha^*$ solved:

$$w^* = \sum_i \alpha^*_i y_i x_i$$

To find $b$, pick any support vector $x_s$ with $0 < \alpha_s$:

$$y_s(w^*\cdot x_s + b) = 1 \;\Rightarrow\; b = y_s - w^*\cdot x_s$$

If multiple support vectors exist, average $b$ over them for numerical stability.

## 7. Prediction

For a new point $x$:

$$f(x) = \operatorname{sign}(w^*\cdot x + b) = \operatorname{sign}\left(\sum_i \alpha^*_i y_i (x_i\cdot x) + b\right)$$

---

## A worked linear example (simple 2-point symmetric case, solved fully)

Take two training points in $\mathbb{R}^1$ (or $\mathbb{R}^2$ but only x-axis matters):

- $x_1 = (1, 0)$ with $y_1 = +1$
- $x_2 = (-1, 0)$ with $y_2 = -1$

These are symmetric across the origin; the obvious separator is the y-axis $x=0$.

**Step A — compute Gram matrix of dot-products:** $x_1\cdot x_1 = 1$, $x_2\cdot x_2 = 1$, $x_1\cdot x_2 = -1$

**Dual objective:**

$$\max\ \alpha_1 + \alpha_2 - \frac12\left[\alpha_1^2(1) + \alpha_2^2(1) + 2\alpha_1\alpha_2\big(y_1y_2(x_1\cdot x_2)\big)\right]$$

Compute the cross term coefficient: $y_1y_2(x_1\cdot x_2) = (+1)(-1)(-1) = +1$

So sum in the quadratic term $= \alpha_1^2 + \alpha_2^2 + 2\alpha_1\alpha_2 = (\alpha_1 + \alpha_2)^2$.

**Constraint:** $\sum \alpha_i y_i = \alpha_1(+1) + \alpha_2(-1) = \alpha_1 - \alpha_2 = 0 \Rightarrow \alpha_1 = \alpha_2$.

Let $\alpha = \alpha_1 = \alpha_2 \ge 0$. Then objective

$$W(\alpha) = 2\alpha - \frac12(2\alpha)^2 = 2\alpha - \frac12\cdot4\alpha^2 = 2\alpha - 2\alpha^2$$

Maximize wrt $\alpha$: derivative $dW/d\alpha = 2 - 4\alpha = 0 \Rightarrow \alpha = 1/2$. This gives $\alpha_1 = \alpha_2 = 0.5$.

**Recover w:**

$$w = \sum \alpha_i y_i x_i = 0.5(+1)(1,0) + 0.5(-1)(-1,0) = 0.5(1,0) + 0.5(1,0) = (1,0)$$

**Find b** using e.g. $x_1$:

$$y_1(w\cdot x_1 + b) = 1 \Rightarrow (+1)(1\cdot1 + b) = 1 \Rightarrow 1 + b = 1 \Rightarrow b = 0$$

So decision function is $\operatorname{sign}((1,0)\cdot x + 0) = \operatorname{sign}(x_1)$; boundary $x_1 = 0$, as expected. All calculations consistent.

### Soft-margin remark

If data is not perfectly separable introduce slack variables $\xi_i \ge 0$ and $C > 0$ and solve:

$$\min\ \frac12\|w\|^2 + C\sum_i \xi_i \quad \text{subject to} \quad y_i(w\cdot x_i + b) \ge 1 - \xi_i$$

This gives box constraints $0 \le \alpha_i \le C$ in the dual.

---

## Kernel SVM — how the kernel trick arises (mathematical steps)

### 1. Motivation

If data is not linearly separable in input space, map each input $x$ to a feature space via $\varphi: \mathbb{R}^d \to H$ (possibly high- or infinite-dimensional). Solve linear SVM in $H$. But explicitly computing $\varphi$ and inner-products in $H$ may be expensive or impossible. The kernel trick avoids explicit $\varphi$ by using $K(x, z) = \varphi(x)\cdot\varphi(z)$.

### 2. Dual in the feature space

Everything in the dual depends only on dot-products $x_i\cdot x_j$. Replace $x_i\cdot x_j$ by $\varphi(x_i)\cdot\varphi(x_j) = K(x_i, x_j)$. The dual becomes:

$$\max_{\alpha \ge 0}\ W(\alpha) = \sum_i \alpha_i - \frac12\sum_i\sum_j \alpha_i\alpha_j\,y_iy_j\,K(x_i, x_j) \quad \text{subject to} \quad \sum_i \alpha_i y_i = 0$$

### 3. Classifier using kernels

After solving for $\alpha^*$, the classifier for a test point $x$ is:

$$f(x) = \operatorname{sign}\left(\sum_i \alpha^*_i y_i K(x_i, x) + b\right)$$

Again only support vectors ($\alpha^*_i > 0$) contribute.

### 4. Common kernels and their feature maps (examples)

| Kernel | Formula | Feature map |
|---|---|---|
| Linear | $K(x,z) = x\cdot z$ | $\varphi$ is identity |
| Polynomial degree $p$ with constant $c$ | $K(x,z) = (x\cdot z + c)^p$ | explicit $\varphi$ has monomials up to degree $p$ |
| Radial Basis Function (RBF, Gaussian) | $K(x,z) = \exp\left(-\|x-z\|^2 / (2\sigma^2)\right)$ | corresponds to an infinite-dimensional $\varphi$ |

### 5. KKT carries through

KKT and complementary slackness carry through; $\alpha$ bounded by $C$ for soft-margin versions.

---

## Simple kernel example (polynomial kernel degree 2)

*Illustrative mapping and kernel equality*

Take 2-d inputs $x = (x_1, x_2)$. Consider polynomial kernel with $c = 0$ and degree 2:

$$K(x, z) = (x\cdot z)^2.$$

Define explicit feature map $\varphi(x)$ that realizes $K$:

$$\varphi(x) = (x_1^2,\ \sqrt2\,x_1x_2,\ x_2^2) \quad \text{(a 3-dimensional vector)}$$

Compute $\varphi(x)\cdot\varphi(z)$:

$$= x_1^2z_1^2 + 2x_1x_2z_1z_2 + x_2^2z_2^2 = (x_1z_1 + x_2z_2)^2 = (x\cdot z)^2 = K(x,z)$$

So evaluating $K(x,z)$ is equivalent to taking inner products in feature space without explicitly mapping to $\varphi$ if you compute $(x\cdot z)^2$.

## Worked kernel toy example (XOR-like separability via degree-2 polynomial)

Consider the four points in $\mathbb{R}^2$:

| Point | Label | $\varphi(x) = (x_1^2, \sqrt2\,x_1x_2, x_2^2)$ |
|---|---|---|
| $x_1 = (1, 1)$ | $y_1 = -1$ | $(1, \sqrt2, 1)$ |
| $x_2 = (1, -1)$ | $y_2 = +1$ | $(1, -\sqrt2, 1)$ |
| $x_3 = (-1, 1)$ | $y_3 = +1$ | $(1, -\sqrt2, 1)$ |
| $x_4 = (-1, -1)$ | $y_4 = -1$ | $(1, \sqrt2, 1)$ |

This is the XOR pattern: label = +1 if the coordinates have opposite signs; −1 if same sign. XOR is not linearly separable in $\mathbb{R}^2$ but becomes separable in $\varphi(x)$ for degree-2 polynomial because $\varphi$ maps all four points as in the table.

Observe: $\varphi(1,1) = \varphi(-1,-1)$ and $\varphi(1,-1) = \varphi(-1,1)$. In φ-space the two classes separate along the middle coordinate sign (the $\sqrt2\,x_1x_2$ component): the class +1 points have the middle coordinate negative; class −1 points have it positive. So a linear separator in φ-space that depends only on the second component ($\sqrt2\,x_1x_2$) suffices.

We can show a separating hyperplane in φ-space: choose $w_\varphi = (0, w_2, 0)$ with $w_2 < 0$, and $b = 0$. Then $w_\varphi\cdot\varphi(x) = w_2(\sqrt2\,x_1x_2)$. For $x$ with $x_1x_2 = +1$ (same signs), $\sqrt2\,x_1x_2 = \pm\sqrt2$; for $x_1x_2 = -1$ (opposite signs), the sign flips. So we can classify XOR via this linear rule in φ-space. Using kernel $K(x,z) = (x\cdot z)^2$ we never compute $\varphi$ explicitly in practice; we compute $K$ values and solve the dual.

### Dual with kernel (symbolic)

Dual objective becomes:

$$\max_\alpha\ \sum_i \alpha_i - \frac12\sum_{i,j} \alpha_i\alpha_j\,y_iy_j\,K(x_i, x_j)$$

subject to $\sum_i \alpha_i y_i = 0$, $\alpha_i \ge 0$ (and $\le C$ if soft-margin).

Solve this QP numerically (e.g., with any QP solver or libsvm/scikit-learn). The important point is: every occurrence of inner-product $x_i\cdot x_j$ is replaced by $K(x_i,x_j)$. The solution $\alpha^*$ then yields classifier:

$$f(x) = \operatorname{sign}\left(\sum_i \alpha^*_i y_i K(x_i, x) + b\right)$$

---

## Interpretation & insights (why kernel trick is powerful)

- The primal SVM in feature space might be an enormous or infinite-dimensional optimization; the dual depends only on inner products, so replacing inner products with kernels avoids explicit high-dimensional computations.
- Support vectors are those training points that are "critical" — they lie on or inside the margin. Complexity at prediction time depends on number of support vectors, not original dimensionality.
- Kernel choice encodes prior assumptions about which functions separate the classes (e.g., RBF gives very flexible non-linear boundaries; polynomial gives specific polynomial decision boundaries).

## KKT conditions, geometric margin, and complementary slackness — recap mathematically

KKT conditions for soft-margin (primal variables $w,b,\xi$ and dual $\alpha$, $\mu$ for $\xi$ constraints):

- **Stationarity:** $w = \sum_i \alpha_i y_i x_i$
- $\sum_i \alpha_i y_i = 0$
- $\alpha_i \ge 0$, $\mu_i \ge 0$, $\xi_i \ge 0$
- **Primal feasibility:** $y_i(w\cdot x_i + b) \ge 1 - \xi_i$
- **Complementary slackness:** $\alpha_i\left[y_i(w\cdot x_i + b) - 1 + \xi_i\right] = 0$
- $\alpha_i(C - \alpha_i) = 0$ effectively in box-constrained dual ($0 \le \alpha_i \le C$)

**Meaning:**

| $\alpha_i$ | Point |
|---|---|
| $\alpha_i = 0$ | outside margin and not an SV |
| $0 < \alpha_i < C$ | on the margin (hard margin active) |
| $\alpha_i = C$ | inside margin or misclassified (slack active) |

## Practical notes for application

- Solve the dual QP using standard solvers; libraries (libsvm, scikit-learn) use efficient SMO-like algorithms.
- Scale features (standardize) before SVM training — SVM is sensitive to scale because it uses dot-products and distances.
- Tune kernel hyperparameters (e.g., $C$, $\gamma$ for RBF, degree for polynomial) with cross-validation.
- For very large datasets, linear SVM variants (e.g., LIBLINEAR) or approximate methods are used because solving quadratic programs with $n$ large is expensive.

## Concise summary of math flow

1. Define primal (margin maximization with constraints).
2. Form Lagrangian and compute stationarity → $w$ expressed in $\alpha$.
3. Substitute back → dual QP in $\alpha$ (depends only on inner products $x_i\cdot x_j$).
4. Solve dual (with kernel replace inner products by $K$).
5. Recover $w$ (if needed) and $b$ (from KKT/any support vector).
6. Predict using kernel-sum form: $\operatorname{sign}\left(\sum_i \alpha_i y_i K(x_i, x) + b\right)$.

---

If you want, I can:

- Produce a fully worked numeric kernel QP for the XOR toy example (show the K matrix, write the QP, solve it symbolically for α if feasible), or
- Provide step-by-step derivation of the soft-margin dual (including the box constraints $0 \le \alpha_i \le C$), or
- Show how hinge-loss formulation relates to soft-margin SVM and its primal unconstrained optimization with regularization.

Tell me which follow-up you prefer and I'll continue with raw-text step-by-step numeric calculations.

← [[Support vector machines - overview]] · [[Hyperplane equation w·x + b = 0]] →

## Topics

[[Behaviour classification]] · [[Derivative]] · [[Dot product]] · [[Hyperplane]] · [[Kernels and SVM]]
