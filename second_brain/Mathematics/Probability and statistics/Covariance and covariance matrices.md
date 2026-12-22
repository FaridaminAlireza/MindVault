---
type: concept
subject: Probability and statistics
---
# Covariance and covariance matrices

Index: [[Mathematics/Probability and statistics/index|Probability and statistics]]

![[covariance.png|680]]
*Figure: Covariance shows how X and Y move together. Each panel has 200 samples with unit variances; the sample covariances are 0.87, 0.10 and -0.70. Points in the top-right and bottom-left quadrants add positive products (X − μ)(Y − μ).*

## Key idea

### Covariance - definition and matrices

*Covariance and covariance matrices*

#### Covariance — what and why

Covariance measures how two random variables move together.

Let $X$ and $Y$ be random variables. The **population covariance** is:

$$\operatorname{Cov}(X, Y) = E\left[(X - \mu_X)(Y - \mu_Y)\right]$$

Where:

- $\mu_X = E[X]$ (mean of $X$)
- $\mu_Y = E[Y]$ (mean of $Y$)

**Interpretation:**

| | |
|---|---|
| Cov > 0 | When $X$ is above average, $Y$ tends to be above average → positive relationship |
| Cov < 0 | When $X$ is above average, $Y$ tends to be below average → negative relationship |
| Cov ≈ 0 | No linear relationship |

**Unit:** The units of covariance are the product of units of $X$ and $Y$ (e.g. meters × seconds), so raw covariance can be difficult to interpret directly.

---

#### Derivation of sample covariance formula

Given $n$ paired samples $(x_i, y_i)$ for $i = 1..n$, we estimate covariance using:

$$\operatorname{Cov}(X, Y) \approx \frac{1}{n - 1}\sum (x_i - \bar{x})(y_i - \bar{y})$$

**Why $(n - 1)$ instead of $n$?**

- Using $n$ → biased estimator for finite samples
- $(n - 1)$ corrects this via Bessel's correction to keep expected covariance unbiased

**Mean subtraction is crucial because:**

- It centers the data
- Measures co-variability from the "average behavior" rather than absolute values

---

#### Self-covariance = variance

$$\operatorname{Cov}(X, X) = \operatorname{Var}(X)$$

Thus covariance generalizes variance.

---

#### Covariance matrix

For a vector random variable

$$X = [X_1, X_2, \dots, X_d]^T$$

the covariance matrix $\Sigma$ is:

$$\Sigma = E\left[(X - \mu)(X - \mu)^T\right]$$

Expanding produces a $d \times d$ matrix:

$$\Sigma = \begin{bmatrix}
\operatorname{Cov}(X_1,X_1) & \operatorname{Cov}(X_1,X_2) & \cdots & \operatorname{Cov}(X_1,X_d) \\
\operatorname{Cov}(X_2,X_1) & \operatorname{Cov}(X_2,X_2) & \cdots & \operatorname{Cov}(X_2,X_d) \\
\vdots & \vdots & \ddots & \vdots \\
\operatorname{Cov}(X_d,X_1) & \operatorname{Cov}(X_d,X_2) & \cdots & \operatorname{Cov}(X_d,X_d)
\end{bmatrix}$$

**Properties:**

- $\Sigma$ is symmetric → $\operatorname{Cov}(X_i, X_j) = \operatorname{Cov}(X_j, X_i)$
- $\Sigma$ is positive semidefinite
- Diagonal entries = variances
- Off-diagonal entries = cross-covariances

---

#### Insightful numerical example

Suppose we measure height (cm) and weight (kg) for 3 people:

- $X$ = height = [170, 180, 160]
- $Y$ = weight = [65, 80, 60]

**Step 1: Means**

$$\bar{x} = \frac{170 + 180 + 160}{3} = 170, \qquad \bar{y} = \frac{65 + 80 + 60}{3} = 68.\overline{33}$$

**Step 2: Deviations**

| i | $x_i$ | $x_i - \bar{x}$ | $y_i$ | $y_i - \bar{y}$ | $(x_i-\bar{x})(y_i-\bar{y})$ |
|---|---|---|---|---|---|
| 1 | 170 | 0 | 65 | −3.33 | 0 |
| 2 | 180 | 10 | 80 | 11.67 | 116.7 |
| 3 | 160 | −10 | 60 | −8.33 | 83.3 |

Sum of cross-products = 200

**Step 3: Sample covariance**

$$\operatorname{Cov}(X, Y) = \frac{200}{3 - 1} = 100$$

→ Positive covariance → Taller people weigh more in this sample

**Step 4: We also need variances for the matrix**

$$\operatorname{Var}(X) = \frac{\sum(x_i - \bar{x})^2}{n-1} = \frac{0^2 + 10^2 + (-10)^2}{2} = \frac{200}{2} = 100$$

$$\operatorname{Var}(Y) = \frac{\sum(y_i - \bar{y})^2}{n-1} = \frac{(-3.33)^2 + (11.67)^2 + (-8.33)^2}{2} \approx \frac{216.67}{2} = 108.33$$

**Step 5: Covariance matrix**

$$\Sigma = \begin{bmatrix} 100 & 100 \\ 100 & 108.33 \end{bmatrix}$$

**Interpretation:**

- Diagonal: height variance = 100, weight variance = 108.33
- Off-diagonals: covariance = 100 → linear positive relationship

---

#### Key intuitions at a glance

| Term | Why it exists |
|---|---|
| $(x_i - \bar{x})(y_i - \bar{y})$ | Measures co-movement from average |
| Sum of those terms | Aggregates relationships from each point |
| Divide by $(n - 1)$ | Makes unbiased estimator |
| Matrix form | Stores all pairwise covariance relations |
| Diagonal = variances | Each variable with itself |
| Symmetry of matrix | Cov(X,Y) must equal Cov(Y,X) |

---

#### Short takeaway

> Covariance quantifies how variables move together. Covariance matrices extend that idea to many variables, forming the foundation of:
>
> - Principal Component Analysis (PCA)
> - Multivariate Gaussian distributions
> - Portfolio optimization
> - State estimation (Kalman Filters)
> - Machine learning representations

### Expanding the covariance matrix formula

*Expansion of $\Sigma = E[(X - \mu)(X - \mu)^T]$, an algebraic derivation*

#### 1. Algebraic expansion (symbolic)

Let $X$ be a $d$-dimensional random vector

$$X = [X_1, X_2, \dots, X_d]^T$$

and $\mu = E[X] = [\mu_1, \mu_2, \dots, \mu_d]^T$.

Form the centered vector:

$$X - \mu = [X_1 - \mu_1,\ X_2 - \mu_2,\ \dots,\ X_d - \mu_d]^T.$$

The outer product $(X - \mu)(X - \mu)^T$ is the $d \times d$ matrix whose $(i,j)$ entry is

$$(X - \mu)_i \cdot (X - \mu)_j = (X_i - \mu_i)(X_j - \mu_j).$$

> **Outer product:** The outer product of two vectors is a matrix formed by multiplying each element of one vector by each element of the other vector. More formally: if $a$ is an $m \times 1$ column vector and $b$ is an $n \times 1$ column vector, then their outer product $ab^T$ is an $m \times n$ matrix where the $(i,j)$ entry is:
> $$(ab^T)_{ij} = a_i \cdot b_j$$
> **Intuition:** It captures pairwise relationships between components of two vectors — which is why covariance matrices are built from outer products of centered data vectors.

Taking expectation elementwise, $\Sigma = E[(X - \mu)(X - \mu)^T]$ means the $(i,j)$ entry of $\Sigma$ is

$$\Sigma_{ij} = E[(X_i - \mu_i)(X_j - \mu_j)].$$

But by definition that scalar is exactly $\operatorname{Cov}(X_i, X_j)$. Therefore

$$\Sigma_{ij} = \operatorname{Cov}(X_i, X_j).$$

So $\Sigma = \left[\operatorname{Cov}(X_i, X_j)\right]_{i=1..d,\ j=1..d}$.

**Properties visible from this expansion:**

- **Symmetry:** $\Sigma_{ij} = E[(X_i-\mu_i)(X_j-\mu_j)] = E[(X_j-\mu_j)(X_i-\mu_i)] = \Sigma_{ji}$.
- **Diagonal entries:** $\Sigma_{ii} = E[(X_i-\mu_i)^2] = \operatorname{Var}(X_i)$.
- **Positive semidefinite:** for any vector $a$, $a^T\Sigma a = E[(a^T(X-\mu))^2] \ge 0$.

---

#### 2. Concrete numeric example (full arithmetic)

Two-dimensional example ($d = 2$). Three samples ($n = 3$).

**Samples** (each $x_k$ is a column vector):

$$x_1 = [170, 65]^T, \qquad x_2 = [180, 80]^T, \qquad x_3 = [160, 60]^T$$

**Compute the sample mean $\mu$ (componentwise):**

- $\mu_1$ = mean of first components (heights) $= (170 + 180 + 160)/3 = 510/3 = 170$.
- $\mu_2$ = mean of second components (weights) $= (65 + 80 + 60)/3 = 205/3$. (Keep exact fraction: 205/3.)

So $\mu = [170,\ 205/3]^T$.

**Compute centered vectors $s_k = x_k - \mu$:**

$$
\begin{aligned}
s_1 &= x_1 - \mu = [170 - 170,\ 65 - 205/3]^T = [0,\ (195/3 - 205/3)]^T = [0,\ -10/3]^T \\
s_2 &= x_2 - \mu = [180 - 170,\ 80 - 205/3]^T = [10,\ (240/3 - 205/3)]^T = [10,\ 35/3]^T \\
s_3 &= x_3 - \mu = [160 - 170,\ 60 - 205/3]^T = [-10,\ (180/3 - 205/3)]^T = [-10,\ -25/3]^T
\end{aligned}
$$

**Form the outer products $s_ks_k^T$** for each sample ($2 \times 2$ matrices). Compute exactly:

$$s_1s_1^T = \begin{bmatrix} 0 \cdot 0 & 0 \cdot (-10/3) \\ (-10/3) \cdot 0 & (-10/3)(-10/3) \end{bmatrix} = \begin{bmatrix} 0 & 0 \\ 0 & 100/9 \end{bmatrix}$$

(Explanation: $(-10/3)^2 = 100/9$.)

$$s_2s_2^T = \begin{bmatrix} 10 \cdot 10 & 10 \cdot (35/3) \\ (35/3) \cdot 10 & (35/3)(35/3) \end{bmatrix} = \begin{bmatrix} 100 & 350/3 \\ 350/3 & 1225/9 \end{bmatrix}$$

(Explanation: $35^2 = 1225$, so $(35/3)^2 = 1225/9$.)

$$s_3s_3^T = \begin{bmatrix} (-10)(-10) & (-10)(-25/3) \\ (-25/3)(-10) & (-25/3)(-25/3) \end{bmatrix} = \begin{bmatrix} 100 & 250/3 \\ 250/3 & 625/9 \end{bmatrix}$$

(Explanation: $(-25)^2 = 625$, so $(-25/3)^2 = 625/9$. Note signs: products are positive here.)

**Sum these outer-product matrices elementwise:**

$$\sum_{k=1}^{3} s_ks_k^T = \begin{bmatrix} 0 + 100 + 100 & 0 + 350/3 + 250/3 \\ 0 + 350/3 + 250/3 & 100/9 + 1225/9 + 625/9 \end{bmatrix}$$

Compute each entry:

- (1,1): $0 + 100 + 100 = 200$.
- (1,2) and (2,1): $0 + 350/3 + 250/3 = (350 + 250)/3 = 600/3 = 200$.
- (2,2): $(100 + 1225 + 625)/9 = 1950/9 = 650/3$. (Because 1950/9 simplifies dividing numerator and denominator by 3 → 650/3.)

So the sum matrix is:

$$\begin{bmatrix} 200 & 200 \\ 200 & 1950/9 \end{bmatrix} \qquad (1950/9 = 650/3 \approx 216.6666667)$$

**Now apply expectation / averaging.** Two common conventions:

**A) Population covariance formula (using $1/n$):**

$$\Sigma_{\text{population estimate}} = \frac1n\sum_{k=1}^{n} s_ks_k^T = \frac13 (\text{sum matrix}).$$

Divide each entry by 3:

$$\Sigma_{\text{population estimate}} = \begin{bmatrix} 200/3 & 200/3 \\ 200/3 & (1950/9)/3 \end{bmatrix}$$

Simplify $(1950/9)/3 = 1950/27 = 650/9$. So

$$\Sigma_{\text{population estimate}} = \begin{bmatrix} 200/3 & 200/3 \\ 200/3 & 650/9 \end{bmatrix}$$

Numerical approximations: $200/3 \approx 66.6666667$, $650/9 \approx 72.2222222$

**B) Sample (unbiased) covariance formula (using $1/(n-1)$):**

$$\Sigma_{\text{sample unbiased}} = \frac{1}{n - 1}\sum_{k=1}^{n} s_ks_k^T = \frac12 (\text{sum matrix}).$$

Divide each entry by 2:

$$\Sigma_{\text{sample unbiased}} = \begin{bmatrix} 200/2 & 200/2 \\ 200/2 & (1950/9)/2 \end{bmatrix}$$

Simplify: $200/2 = 100$; $(1950/9)/2 = 1950/18 = 325/3 \approx 108.3333333$. So

$$\Sigma_{\text{sample unbiased}} = \begin{bmatrix} 100 & 100 \\ 100 & 325/3 \end{bmatrix}$$

Numerical approximations: 100.0, $325/3 \approx 108.3333333$

**Verification with scalar formula:**

- Cov(sample X, sample Y) (unbiased) $= \sum_i (x_i - \bar{x})(y_i - \bar{y})/(n - 1) = 200/2 = 100$. (Matches off-diagonal.)
- $\operatorname{Var}(X) = 200/2 = 100$. (Matches $\Sigma_{11}$.)
- $\operatorname{Var}(Y) = (1950/9)/2 = 325/3 \approx 108.3333$. (Matches $\Sigma_{22}$.)

---

#### 3. Summary of connection to the symbolic expansion

- The outer product $(X - \mu)(X - \mu)^T$ has $(i,j)$ entry $(X_i - \mu_i)(X_j - \mu_j)$.
- Taking expectation $E[\cdot]$ converts each entry to $E[(X_i - \mu_i)(X_j - \mu_j)]$, which is exactly $\operatorname{Cov}(X_i, X_j)$.
- With finite samples, replacing expectation by an empirical average over samples gives either the population empirical covariance ($1/n$) or the unbiased sample covariance ($1/(n-1)$) depending on convention. The numeric example above demonstrates both.

## Related

- [[Theory 07a - Proofs for note 7#10. PCA = eigen-decomposition of the covariance|PCA = eigen-decomposition of the covariance]]
- [[Theory 07 - Statistical classification#6. PCA (principal component analysis)|PCA (principal component analysis)]]
