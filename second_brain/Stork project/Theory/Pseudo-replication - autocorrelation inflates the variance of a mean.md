---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/9a_proofs_evaluation.md
part_of: "[[Theory 09a - Proofs for note 9]]"
tags: [stork-project/theory, level/3-advanced]
---
# Pseudo-replication - autocorrelation inflates the variance of a mean

From [[Theory 09a - Proofs for note 9]] (section: 4. Pseudo-replication: autocorrelation inflates the variance of a mean)

**Set-up.** A stationary series $x_1, \dots, x_n$ with variance $\sigma^2$ and
autocorrelation $\rho_k = \operatorname{Corr}(x_i, x_{i+k})$, so $\operatorname{Cov}(x_i, x_j) = \sigma^2\rho_{\lvert i-j\rvert}$.
**Claim.** $\operatorname{Var}(\bar x) = \frac{\sigma^2}{n}\Big[1 + 2\sum_{k=1}^{n-1}\big(1 - \frac kn\big)\rho_k\Big]$.
**Proof.**
1. $\operatorname{Var}(\bar x) = \operatorname{Var}\big(\frac1n\sum_ix_i\big) = \frac{1}{n^2}\sum_i\sum_j\operatorname{Cov}(x_i, x_j) = \frac{\sigma^2}{n^2}\sum_i\sum_j\rho_{\lvert i-j\rvert}$.
2. Group the $n^2$ pairs $(i, j)$ by lag $k = \lvert i - j\rvert$:
   - $k = 0$: the $n$ pairs with $i = j$, each $\rho_0 = 1$: contributes $n$.
   - $k \ge 1$: $n - k$ pairs with $j = i + k$ and $n - k$ with $i = j + k$: contributes
     $2(n - k)\rho_k$.
3. So $\sum_i\sum_j\rho_{\lvert i-j\rvert} = n + 2\sum_{k=1}^{n-1}(n - k)\rho_k$.
4. Multiply by $\frac{\sigma^2}{n^2}$ and take $\frac1n$ inside:
   $\operatorname{Var}(\bar x) = \frac{\sigma^2}{n}\Big[1 + 2\sum_{k=1}^{n-1}\frac{n - k}{n}\rho_k\Big] = \frac{\sigma^2}{n}\Big[1 + 2\sum_{k=1}^{n-1}\big(1 - \frac kn\big)\rho_k\Big]$. ∎

With $\rho_k = 0$ (independent data) the bracket is 1: the familiar $\sigma^2/n$.
**AR(1)-like decay** $\rho_k = \rho^k$, large $n$:
1. For fixed $k$, $1 - \frac kn \to 1$, and the terms with $k$ near $n$ are negligible
   because $\rho^k \to 0$. So the bracket $\to 1 + 2\sum_{k\ge1}\rho^k$.
2. Geometric series: $\sum_{k\ge1}\rho^k = \frac{\rho}{1 - \rho}$.
3. Bracket $= 1 + \frac{2\rho}{1 - \rho} = \frac{1 - \rho + 2\rho}{1 - \rho} = \frac{1 + \rho}{1 - \rho}$.
4. So $\operatorname{Var}(\bar x) \approx \frac{\sigma^2}{n}\cdot\frac{1+\rho}{1-\rho} = \frac{\sigma^2}{n_{\text{eff}}}$ with the **effective sample size**
   $n_{\text{eff}} = n\,\frac{1 - \rho}{1 + \rho}$.

**Check:** $\rho = 0.8$: $\frac{1 + 0.8}{1 - 0.8} = 9$, so $n_{\text{eff}} = n/9$. For $n = 1000$ the exact
bracket is 8.96, and 4000 simulated AR(1) series give $n\operatorname{Var}(\bar x)/\sigma^2 = 8.65$ (sampling
noise). Treating 129,600 autocorrelated steps as independent would make
confidence intervals $\sqrt9 = 3\times$ too narrow. Using agents (or days) as units
avoids this.

## Topics

[[Variance and standard deviation (topic)]]
