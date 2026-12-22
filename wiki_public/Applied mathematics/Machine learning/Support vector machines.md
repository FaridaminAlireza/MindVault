---
type: concept
subject: Machine learning
---
# Support vector machines

Index: [[Applied mathematics/Machine learning/index|Machine learning]]

![[svm_margin.png|480]]
*Figure: Hard-margin SVM on two separable classes (50 points): the solid line is the separating hyperplane w·x + b = 0 and the dashed lines are w·x + b = ±1. Only the 2 circled support vectors touch the margin; the margin width is 2/‖w‖ = 1.63.*

## Key idea

### Support vector machines - overview

*Support Vector Machines (SVM)*

#### 1. Introduction

Support Vector Machines (SVM) are supervised machine learning algorithms used for classification and regression tasks. They are particularly effective for high-dimensional data and problems where the goal is to find a clear boundary between different classes.

SVM works by finding the *optimal hyperplane* that best separates the data points of different classes. This hyperplane is chosen such that the *margin* (the distance between the nearest data points of each class and the hyperplane) is maximized.

---

#### 2. Core Concept

The key idea in SVM is to represent data points as vectors in an $n$-dimensional space (where $n$ is the number of features), and then find the hyperplane that best divides the dataset into different classes.

- For a 2D dataset, the hyperplane is a line.
- For a 3D dataset, it becomes a plane.
- In higher dimensions, it's called a hyperplane.

The data points that are closest to the hyperplane and influence its position and orientation are called **support vectors**.

Mathematically, for a linear SVM, the decision boundary is defined as:

$$w \cdot x + b = 0$$

where

- $w$ is the weight vector (normal to the hyperplane),
- $x$ is the feature vector, and
- $b$ is the bias term.

A point is classified using the sign of $(w \cdot x + b)$.

---

#### 3. Prerequisites to Learn SVM

Before studying SVM, it helps to understand the following:

- **Linear Algebra:** Concepts like vectors, dot products, and hyperplanes.
- **Calculus:** Gradients and optimization.
- **Probability & Statistics:** For understanding kernels and regularization.
- **Machine Learning Basics:** Concepts like supervised learning, overfitting, and cross-validation.
- **Optional but useful:** Understanding of convex optimization (since SVMs use optimization to find the optimal hyperplane).

#### 4. Types of SVM

1. **Linear SVM:** Used when the data is linearly separable. Example: Separating two classes with a straight line in 2D space.
2. **Non-Linear SVM:** Used when data cannot be separated by a straight line. In this case, SVM uses kernel functions to map the data into higher dimensions where a linear separator can be found.

   Common kernel functions:
   - Linear Kernel
   - Polynomial Kernel
   - Radial Basis Function (RBF) Kernel
   - Sigmoid Kernel

---

#### 5. Example

**Linear Example:** Suppose you have two features: exam score and project score. You want to classify whether a student will pass or fail. If the data points (students) can be separated by a straight line, SVM finds that line with the largest margin between pass and fail examples.

**Non-linear Example:** In a case like classifying circular data (e.g., inner circle = class A, outer ring = class B), SVM with an RBF kernel maps the data into higher-dimensional space where it becomes linearly separable.

#### 6. Approach of SVM

Step-by-step process:

1. **Input data:** Training data with features and labels.
2. **Choose kernel:** Depending on whether data is linearly separable or not.
3. **Train SVM:** Find the optimal hyperplane that maximizes the margin between classes.
4. **Regularization:** Control the trade-off between maximizing margin and minimizing classification error (using the parameter $C$).
5. **Predict:** Use the trained model to classify new data points.

---

#### 7. Applications of SVM

- **Text Classification:** Spam detection, sentiment analysis.
- **Image Classification:** Face recognition, handwriting detection.
- **Bioinformatics:** Cancer classification using gene expression data.
- **Finance:** Credit scoring, stock market prediction.
- **Anomaly Detection:** Identifying outliers in security or industrial systems.

---

#### 8. Advantages and Disadvantages

| Advantages | Disadvantages |
|---|---|
| Works well with high-dimensional data. | Not suitable for very large datasets (training is computationally expensive). |
| Effective when there is a clear margin of separation. | Hard to choose the right kernel. |
| Memory efficient since only support vectors are used in the decision function. | Performance drops when data is heavily noisy or overlapping. |

---

#### 9. Summary

Support Vector Machines are powerful classification and regression models that aim to find the best separating hyperplane between data classes. They rely on geometric intuition, optimization, and kernel tricks to handle both linear and non-linear problems effectively.

**Simple Example in Python:**

```python
from sklearn import datasets
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

# Load data
X, y = datasets.load_iris(return_X_y=True)

# Split data
X_train, X_test, y_train, y_test = (
    train_test_split(X, y, test_size=0.3, random_state=42))

# Train SVM with RBF kernel
model = SVC(kernel='rbf', C=1.0, gamma='scale')
model.fit(X_train, y_train)

# Predict and evaluate
y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))
```

This example trains an SVM on the Iris dataset and evaluates its accuracy.

---

> **In short:** SVM finds the optimal separating hyperplane with the largest margin, works in both linear and non-linear spaces (thanks to kernels), and is widely used in classification tasks across industries.

### Hyperplane equation w·x + b = 0

*Understanding $w \cdot x + b = 0$*

#### 1) Starting point: the familiar 2D line

- In two dimensions, a line is commonly written as:
  $$y = ax + b$$
  where:
  - $a$ = slope (how steep the line is)
  - $b$ = y-intercept (where the line crosses the y-axis)
- This formula is intuitive when you think of $x$ as the input and $y$ as the output.
- But it only works for 2D $(x, y)$ and expresses $y$ explicitly in terms of $x$.

#### 2) Limitations of y = ax + b

- It assumes one variable is dependent ($y$) and the other is independent ($x$).
- It cannot describe vertical lines like $x$ = constant, because that would require infinite slope ($a \to \infty$).
- It does not generalize naturally to higher dimensions.
- For example, in 3D $(x, y, z)$, there is no single dependent variable — a plane involves all three coordinates.

#### 3) General geometric form

- The general equation of a line (in 2D) or a plane (in 3D) is based on the **dot product**.
- For any dimension, the equation
  $$w \cdot x + b = 0$$
  defines a **hyperplane**.
  - In 2D, this represents a line.
  - In 3D, this represents a plane.
  - In nD, this represents an $(n-1)$-dimensional flat surface (a hyperplane).

#### 4) Understanding the notation

- $w = (w_1, w_2, \dots, w_n)$ is a vector called the **normal vector** of the hyperplane. It points perpendicular to the surface.
- $x = (x_1, x_2, \dots, x_n)$ is a point (or variable) in the same space.
- The dot product $w \cdot x = w_1x_1 + w_2x_2 + \dots + w_nx_n$ gives a scalar.
- $b$ is a bias or offset term (it shifts the hyperplane away from the origin).

#### 5) Why w·x + b = 0 defines a hyperplane

- The equation says: all points $x$ that make $w \cdot x + b = 0$ lie on the surface.
- For points $x$ where $w \cdot x + b > 0$, they lie on one side of the plane.
- For points where $w \cdot x + b < 0$, they lie on the opposite side.
- The vector $w$ determines the **orientation** of the plane.
- The value of $b$ determines the **position** (shift from origin).

#### 6) How it relates to y = ax + b in 2D

- Let's write $w = (w_1, w_2)$ and $x = (x_1, x_2) = (x, y)$.
- Then the equation $w \cdot x + b = 0$ becomes:
  $$w_1x + w_2y + b = 0$$
- Solving for $y$ gives:
  $$y = -\frac{w_1}{w_2}x - \frac{b}{w_2}$$
- This is exactly the same as $y = ax + b$ form, where $a = -w_1/w_2$ and intercept $= -b/w_2$.
- So $w \cdot x + b = 0$ is a more **general** and **symmetric** representation.
- It can easily handle vertical lines (when $w_2 = 0$) and higher-dimensional analogues.

#### 7) Geometric interpretation

- The shortest distance from the origin to the hyperplane $w \cdot x + b = 0$ is $|b|/\|w\|$.
- The normal vector $w$ shows the direction perpendicular to the plane.
- Every point $x$ on the plane satisfies the same dot-product relationship with $w$.

#### 8) Why this matters in machine learning and geometry

- In ML, equations like $w \cdot x + b = 0$ describe decision boundaries in classifiers (e.g., logistic regression, SVMs).
- The sign of $(w \cdot x + b)$ tells which class a point belongs to:
  - +1 side if $w \cdot x + b > 0$
  - −1 side if $w \cdot x + b < 0$
- It's powerful because it works in any number of dimensions without special cases.

#### Summary

- $y = ax + b$ is a special case of $w \cdot x + b = 0$ in 2D.
- $w \cdot x + b = 0$ generalizes the idea of a line to any number of dimensions.
- It defines a hyperplane using vector geometry rather than slope–intercept form.

## Proof / derivation

### Linear SVM derivation

> [!warning] ⁂ !
> KKT table: $\alpha_i(C - \alpha_i) = 0$ is not a KKT condition; the real one is $\mu_i \xi_i = 0$ with $\mu_i = C - \alpha_i$. XOR example: for $x_1x_2 = +1$ the middle feature coordinate is $+\sqrt2$, not $\pm\sqrt2$.

*Linear SVM — mathematical derivation*

#### 1. Problem statement (hard-margin linear SVM)

Given training data $\{(x_i, y_i)\}$ for $i = 1..n$, $x_i \in \mathbb{R}^d$, $y_i \in \{+1, -1\}$.

For the linearly separable case the SVM finds a hyperplane $w\cdot x + b = 0$ that separates the classes and maximizes the margin. The margin is $2/\|w\|$, so maximizing margin is equivalent to minimizing $\|w\|^2$.

**Primal optimization problem (hard margin):**

$$\min_{w,b}\ \frac12\|w\|^2 \quad \text{subject to} \quad y_i(w\cdot x_i + b) \ge 1 \ \text{ for all } i = 1..n$$

#### 2. Form Lagrangian

Introduce Lagrange multipliers $\alpha_i \ge 0$ (one per constraint). The Lagrangian $L(w,b,\alpha)$ is:

$$L(w,b,\alpha) = \frac12\|w\|^2 - \sum_{i=1}^{n} \alpha_i\left[y_i(w\cdot x_i + b) - 1\right]$$

This mixes primal variables $(w,b)$ and dual variables $\alpha$.

#### 3. Stationarity conditions (partial derivatives = 0)

Set derivatives of $L$ wrt $w$ and $b$ to zero (these eliminate primal variables in favor of $\alpha$):

$$\frac{\partial L}{\partial w} = 0 \;\Rightarrow\; w - \sum_{i=1}^{n} \alpha_i y_i x_i = 0 \;\Rightarrow\; w = \sum_{i=1}^{n} \alpha_i y_i x_i$$

$$\frac{\partial L}{\partial b} = 0 \;\Rightarrow\; -\sum_{i=1}^{n} \alpha_i y_i = 0 \;\Rightarrow\; \sum_{i=1}^{n} \alpha_i y_i = 0$$

So the optimal $w$ is a linear combination of training vectors weighted by $\alpha_i y_i$. Only those with $\alpha_i > 0$ matter (these are the **support vectors**).

#### 4. Write the dual objective

Plug $w$ expression back into $L$ and remove $w,b$ to get the dual (an optimization in $\alpha$ only). Compute:

$$L(w,b,\alpha) = \frac12\|w\|^2 - \sum_i \alpha_i\left[y_i(w\cdot x_i + b) - 1\right]$$

But after substitution and simplification, the dual becomes

**Dual problem (quadratic program):**

$$\max_{\alpha \ge 0}\ W(\alpha) = \sum_{i=1}^{n} \alpha_i - \frac12\sum_{i=1}^{n}\sum_{j=1}^{n} \alpha_i\alpha_j\,y_iy_j\,(x_i\cdot x_j) \quad \text{subject to} \quad \sum_{i=1}^{n} \alpha_i y_i = 0$$

This is a convex QP in $\alpha$. The kernelized version will replace $x_i\cdot x_j$ by $K(x_i,x_j)$.

#### 5. KKT conditions and support vectors

Karush–Kuhn–Tucker (KKT) complementary slackness tells us:

- $\alpha_i \ge 0$
- $y_i(w\cdot x_i + b) - 1 \ge 0$
- $\alpha_i\left[y_i(w\cdot x_i + b) - 1\right] = 0$ (complementary slackness)

Thus either $\alpha_i = 0$ (point is not a support vector) or $y_i(w\cdot x_i + b) = 1$ (point lies exactly on the margin). The points with $\alpha_i > 0$ are support vectors; they determine $w$ and $b$.

#### 6. Recover w and b

Once $\alpha^*$ solved:

$$w^* = \sum_i \alpha^*_i y_i x_i$$

To find $b$, pick any support vector $x_s$ with $0 < \alpha_s$:

$$y_s(w^*\cdot x_s + b) = 1 \;\Rightarrow\; b = y_s - w^*\cdot x_s$$

If multiple support vectors exist, average $b$ over them for numerical stability.

#### 7. Prediction

For a new point $x$:

$$f(x) = \operatorname{sign}(w^*\cdot x + b) = \operatorname{sign}\left(\sum_i \alpha^*_i y_i (x_i\cdot x) + b\right)$$

---

#### A worked linear example (simple 2-point symmetric case, solved fully)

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

##### Soft-margin remark

If data is not perfectly separable introduce slack variables $\xi_i \ge 0$ and $C > 0$ and solve:

$$\min\ \frac12\|w\|^2 + C\sum_i \xi_i \quad \text{subject to} \quad y_i(w\cdot x_i + b) \ge 1 - \xi_i$$

This gives box constraints $0 \le \alpha_i \le C$ in the dual.

---

#### Kernel SVM — how the kernel trick arises (mathematical steps)

##### 1. Motivation

If data is not linearly separable in input space, map each input $x$ to a feature space via $\varphi: \mathbb{R}^d \to H$ (possibly high- or infinite-dimensional). Solve linear SVM in $H$. But explicitly computing $\varphi$ and inner-products in $H$ may be expensive or impossible. The kernel trick avoids explicit $\varphi$ by using $K(x, z) = \varphi(x)\cdot\varphi(z)$.

##### 2. Dual in the feature space

Everything in the dual depends only on dot-products $x_i\cdot x_j$. Replace $x_i\cdot x_j$ by $\varphi(x_i)\cdot\varphi(x_j) = K(x_i, x_j)$. The dual becomes:

$$\max_{\alpha \ge 0}\ W(\alpha) = \sum_i \alpha_i - \frac12\sum_i\sum_j \alpha_i\alpha_j\,y_iy_j\,K(x_i, x_j) \quad \text{subject to} \quad \sum_i \alpha_i y_i = 0$$

##### 3. Classifier using kernels

After solving for $\alpha^*$, the classifier for a test point $x$ is:

$$f(x) = \operatorname{sign}\left(\sum_i \alpha^*_i y_i K(x_i, x) + b\right)$$

Again only support vectors ($\alpha^*_i > 0$) contribute.

##### 4. Common kernels and their feature maps (examples)

| Kernel | Formula | Feature map |
|---|---|---|
| Linear | $K(x,z) = x\cdot z$ | $\varphi$ is identity |
| Polynomial degree $p$ with constant $c$ | $K(x,z) = (x\cdot z + c)^p$ | explicit $\varphi$ has monomials up to degree $p$ |
| Radial Basis Function (RBF, Gaussian) | $K(x,z) = \exp\left(-\|x-z\|^2 / (2\sigma^2)\right)$ | corresponds to an infinite-dimensional $\varphi$ |

##### 5. KKT carries through

KKT and complementary slackness carry through; $\alpha$ bounded by $C$ for soft-margin versions.

---

#### Simple kernel example (polynomial kernel degree 2)

*Illustrative mapping and kernel equality*

Take 2-d inputs $x = (x_1, x_2)$. Consider polynomial kernel with $c = 0$ and degree 2:

$$K(x, z) = (x\cdot z)^2.$$

Define explicit feature map $\varphi(x)$ that realizes $K$:

$$\varphi(x) = (x_1^2,\ \sqrt2\,x_1x_2,\ x_2^2) \quad \text{(a 3-dimensional vector)}$$

Compute $\varphi(x)\cdot\varphi(z)$:

$$= x_1^2z_1^2 + 2x_1x_2z_1z_2 + x_2^2z_2^2 = (x_1z_1 + x_2z_2)^2 = (x\cdot z)^2 = K(x,z)$$

So evaluating $K(x,z)$ is equivalent to taking inner products in feature space without explicitly mapping to $\varphi$ if you compute $(x\cdot z)^2$.

#### Worked kernel toy example (XOR-like separability via degree-2 polynomial)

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

##### Dual with kernel (symbolic)

Dual objective becomes:

$$\max_\alpha\ \sum_i \alpha_i - \frac12\sum_{i,j} \alpha_i\alpha_j\,y_iy_j\,K(x_i, x_j)$$

subject to $\sum_i \alpha_i y_i = 0$, $\alpha_i \ge 0$ (and $\le C$ if soft-margin).

Solve this QP numerically (e.g., with any QP solver or libsvm/scikit-learn). The important point is: every occurrence of inner-product $x_i\cdot x_j$ is replaced by $K(x_i,x_j)$. The solution $\alpha^*$ then yields classifier:

$$f(x) = \operatorname{sign}\left(\sum_i \alpha^*_i y_i K(x_i, x) + b\right)$$

---

#### Interpretation & insights (why kernel trick is powerful)

- The primal SVM in feature space might be an enormous or infinite-dimensional optimization; the dual depends only on inner products, so replacing inner products with kernels avoids explicit high-dimensional computations.
- Support vectors are those training points that are "critical" — they lie on or inside the margin. Complexity at prediction time depends on number of support vectors, not original dimensionality.
- Kernel choice encodes prior assumptions about which functions separate the classes (e.g., RBF gives very flexible non-linear boundaries; polynomial gives specific polynomial decision boundaries).

#### KKT conditions, geometric margin, and complementary slackness — recap mathematically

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

#### Practical notes for application

- Solve the dual QP using standard solvers; libraries (libsvm, scikit-learn) use efficient SMO-like algorithms.
- Scale features (standardize) before SVM training — SVM is sensitive to scale because it uses dot-products and distances.
- Tune kernel hyperparameters (e.g., $C$, $\gamma$ for RBF, degree for polynomial) with cross-validation.
- For very large datasets, linear SVM variants (e.g., LIBLINEAR) or approximate methods are used because solving quadratic programs with $n$ large is expensive.

#### Concise summary of math flow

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
