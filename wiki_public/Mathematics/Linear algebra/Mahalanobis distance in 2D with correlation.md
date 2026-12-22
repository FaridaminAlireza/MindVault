---
type: concept
level: 3-advanced
subject: Linear algebra
source: mathematical_concepts/linalg_stochastic_mahalanobis_dist.py
part_of: "[[Mahalanobis distance]]"
tags: [math/linear-algebra, level/3-advanced]
---
# Mahalanobis distance in 2D with correlation

Part 7 of [[Mahalanobis distance]] · Map: [[Linear algebra (map)]]

> [!abstract] Overview *(added)*
> A worked 2D case of the [[Mahalanobis distance]]: with standard deviations $\sigma_1, \sigma_2$ and correlation $\rho$, it writes out $d^2 = \mathbf{x}^\top \Sigma^{-1} \mathbf{x}$ term by term, to show exactly where $\rho$ enters — a cross term that discounts distance along the direction in which the two variables tend to move together. Background: [[Mahalanobis distance - introduction and properties]].

## 1. Covariance (2D), parameters

$$\Sigma = \begin{bmatrix} \sigma_1^2 & \rho\,\sigma_1\sigma_2 \\ \rho\,\sigma_1\sigma_2 & \sigma_2^2 \end{bmatrix}, \quad \text{with } -1 < \rho < 1$$

$$\det(\Sigma) = \sigma_1^2 \sigma_2^2 (1 - \rho^2)$$

$$\Sigma^{-1} = \frac{1}{\sigma_1^2 \sigma_2^2 (1 - \rho^2)} \begin{bmatrix} \sigma_2^2 & -\rho\,\sigma_1\sigma_2 \\ -\rho\,\sigma_1\sigma_2 & \sigma_1^2 \end{bmatrix}$$

## 2. Mahalanobis squared for $x = (x_1, x_2)$ and mean 0

$$d_M^2(x) = x^T \Sigma^{-1} x$$

Compute numerator $N = x^T (\text{unscaled matrix})\, x$:

$$
\begin{aligned}
N &= x_1(\sigma_2^2 x_1 - \rho\,\sigma_1\sigma_2 x_2) + x_2(-\rho\,\sigma_1\sigma_2 x_1 + \sigma_1^2 x_2) \\
  &= \sigma_2^2 x_1^2 - 2 \rho\, \sigma_1 \sigma_2 x_1 x_2 + \sigma_1^2 x_2^2
\end{aligned}
$$

Therefore

$$d_M^2(x) = \frac{N}{\sigma_1^2 \sigma_2^2 (1 - \rho^2)}$$

Divide numerator and denominator by $\sigma_1^2 \sigma_2^2$ to expose scaled terms:

$$d_M^2(x) = \frac{1}{1 - \rho^2} \left( \frac{x_1^2}{\sigma_1^2} - \frac{2 \rho\, x_1 x_2}{\sigma_1 \sigma_2} + \frac{x_2^2}{\sigma_2^2} \right)$$

## 3. The correlation term (exact place $\rho$ appears)

The only $\rho$-dependent pieces are:

- a) the global scale factor $1 / (1 - \rho^2)$
- b) the cross term $-2 \rho\, x_1 x_2 / (\sigma_1 \sigma_2)$

Isolated middle term (inside parentheses):

$$-\frac{2 \rho\, x_1 x_2}{\sigma_1 \sigma_2}$$

**Interpretation:**

- If $\rho > 0$ and $x_1, x_2$ have same sign, the middle term is negative and reduces $d_M^2$.
- If $\rho > 0$ and $x_1, x_2$ have opposite signs, the middle term is positive and increases $d_M^2$.
- The factor $1/(1-\rho^2)$ slightly amplifies the whole expression (important for large $|\rho|$).

## 4. Numeric check (matches earlier example)

Let $\sigma_1 = \sigma_2 = 2$ (so variances = 4), $\rho = 3/4 = 0.75$, $x_1 = x_2 = 3$.

**Compute inside parentheses:**

- $x_1^2 / \sigma_1^2 = 9 / 4$
- $x_2^2 / \sigma_2^2 = 9 / 4$
- $-2 \rho\, x_1 x_2 / (\sigma_1 \sigma_2) = -2 \cdot 0.75 \cdot 9 / 4 = -13.5 / 4$

$$\text{Sum} = 9/4 + 9/4 - 13.5/4 = 18/4 - 13.5/4 = 4.5/4 = 18/16 = 9/8$$

(keep fractional steps below)

**Now**

$$\frac{1}{1 - \rho^2} = \frac{1}{1 - 0.75^2} = \frac{1}{1 - 0.5625} = \frac{1}{0.4375} = 16/7$$

**Thus**

$$d_M^2 = (16/7) \cdot (18/16) = 18/7$$

So $d_M = \sqrt{18/7} \approx 1.603$ (Which equals the manual result 18/7 under the square root.)

> **Final scalar formula:**
> $$d_M^2 = \frac{1}{1-\rho^2} \left(\frac{x_1^2}{\sigma_1^2} - \frac{2\rho\, x_1 x_2}{\sigma_1\sigma_2} + \frac{x_2^2}{\sigma_2^2}\right)$$

← [[Inverse covariance and its eigenvectors]]

## Topics

[[Covariance]] · [[Mahalanobis distance (topic)]] · [[Variance and standard deviation (topic)]]

## See also (other sources)

- [[PCA = eigen-decomposition of the covariance]]
