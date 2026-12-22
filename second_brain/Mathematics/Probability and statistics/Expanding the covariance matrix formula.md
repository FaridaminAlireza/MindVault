---
type: concept
level: 2-core
subject: Probability and statistics
source: mathematical_concepts/stochastic_covariance.py
part_of: "[[Covariance and covariance matrices]]"
tags: [math/probability-statistics, level/2-core]
---
# Expanding the covariance matrix formula

Part 2 of [[Covariance and covariance matrices]] · Map: [[Probability and statistics (map)]]


*Expansion of $\Sigma = E[(X - \mu)(X - \mu)^T]$, an algebraic derivation*

## 1. Algebraic expansion (symbolic)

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

## 2. Concrete numeric example (full arithmetic)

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

## 3. Summary of connection to the symbolic expansion

- The outer product $(X - \mu)(X - \mu)^T$ has $(i,j)$ entry $(X_i - \mu_i)(X_j - \mu_j)$.
- Taking expectation $E[\cdot]$ converts each entry to $E[(X_i - \mu_i)(X_j - \mu_j)]$, which is exactly $\operatorname{Cov}(X_i, X_j)$.
- With finite samples, replacing expectation by an empirical average over samples gives either the population empirical covariance ($1/n$) or the unbiased sample covariance ($1/(n-1)$) depending on convention. The numeric example above demonstrates both.

← [[Covariance - definition and matrices]]

## Topics

[[Covariance]] · [[Variance and standard deviation (topic)]]

## See also (other sources)

- [[PCA = eigen-decomposition of the covariance]]
- [[PCA (principal component analysis)]]
