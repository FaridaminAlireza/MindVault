---
type: theory
subject: Stork project theory
---
# Theory 07a - Proofs for note 7

Project: [[White stork GPS project]] · Main note: [[Theory 07 - Statistical classification]]

**7a · Proofs for note 7 (MLE, truncation, von Mises, EM/GMM, BIC, kappa, PCA)**

Uses 1a Section 0 (probability review) and Section 4 (circular mean), 4a Section 0 (least squares). Every proof writes out each step, followed by a numeric check.

---

## 0. Prerequisites (review)

- **Likelihood.** For independent observations $x_1, \dots, x_N$ from a density $f(x;\theta)$, the likelihood is $L(\theta) = \prod_i f(x_i;\theta)$. Taking logs turns the product into a sum: $\ell(\theta) = \log L = \sum_i\log f(x_i;\theta)$. The **maximum likelihood estimate (MLE)** $\hat\theta$ maximises $\ell$; we find it by setting the derivatives to 0. (log is increasing, so maximising $\ell$ = maximising $L$.)
- **Densities used:**
  - Gamma (shape $k$, scale $\theta$): $f(x) = \frac{x^{k-1}e^{-x/\theta}}{\Gamma(k)\,\theta^k}$, $x > 0$; mean $k\theta$.
  - Von Mises (mean $\mu$, concentration $\kappa$): $f(\phi) = \frac{e^{\kappa\cos(\phi - \mu)}}{2\pi I_0(\kappa)}$ on a circle.
  - Normal: 1a Section 0.
- **Gamma and digamma functions:** $\Gamma(k) = \int_0^\infty t^{k-1}e^{-t}dt$ (so $\Gamma(n) = (n-1)!$), $\psi(k) = \frac{d}{dk}\log\Gamma(k)$.
- **Modified Bessel functions (integral form):** $I_0(\kappa) = \frac1{2\pi}\int_0^{2\pi}e^{\kappa\cos\theta}d\theta$, $I_1(\kappa) = \frac1{2\pi}\int_0^{2\pi}\cos\theta\,e^{\kappa\cos\theta}d\theta$. Differentiating under the integral, $\frac{d}{d\kappa}e^{\kappa\cos\theta} = \cos\theta\,e^{\kappa\cos\theta}$, so $I_0'(\kappa) = I_1(\kappa)$.
- **Conditional probability:** $P(A\mid B) = P(A\cap B)/P(B)$.
- **Jensen's inequality:** $\log$ is concave (curves downward), so for weights $w_j \ge 0$ with $\sum_jw_j = 1$ and positive $z_j$: $\log\sum_jw_jz_j \ge \sum_jw_j\log z_j$, with equality iff all $z_j$ with $w_j > 0$ are equal. ("The log of an average ≥ the average of the logs.")
- **Lagrange multipliers:** to maximise $f(\mathbf x)$ subject to $g(\mathbf x) = 0$, solve $\nabla f = \lambda_{\text{Lagr}}\nabla g$ together with $g = 0$. (At the best point, the objective can't increase along the constraint, so the two gradients are parallel.)

---

## 1. Gamma MLE

**Step 1: log-likelihood.** $\log f(x_i) = (k-1)\log x_i - \frac{x_i}{\theta} - \log\Gamma(k) - k\log\theta$. Summing over $i$:

$$\ell(k, \theta) = (k-1)\sum_i\log x_i - \frac{1}{\theta}\sum_i x_i - N\log\Gamma(k) - Nk\log\theta.$$

**Step 2: derivative in θ.** Only the 2nd and 4th terms depend on $\theta$: $\frac{\partial\ell}{\partial\theta} = \frac{1}{\theta^2}\sum_ix_i - \frac{Nk}{\theta}$. Set to 0 and multiply by $\theta^2$: $\sum_ix_i = Nk\theta$, so $\hat\theta = \frac{\bar x}{k}$ (with $\bar x = \frac1N\sum x_i$). This makes the model mean $k\hat\theta$ equal the sample mean.

**Step 3: derivative in k.** Only the 1st, 3rd and 4th terms depend on $k$: $\frac{\partial\ell}{\partial k} = \sum_i\log x_i - N\psi(k) - N\log\theta = 0$. Divide by $N$: $\overline{\log x} - \psi(k) - \log\theta = 0$, where $\overline{\log x} = \frac1N\sum\log x_i$.

**Step 4: substitute $\hat\theta = \bar x/k$**, i.e. $\log\hat\theta = \log\bar x - \log k$: $\overline{\log x} - \psi(k) - \log\bar x + \log k = 0$, so

$$\log\hat k - \psi(\hat k) = \log\bar x - \overline{\log x}. \qquad\blacksquare$$

No closed form, so it is solved numerically (`scipy.stats.gamma.fit`). By Jensen, $\log\bar x \ge \overline{\log x}$, so the right side is ≥ 0, and a solution exists. **Check:** $x = [1, 2, 4]$: $\bar x = 2.3333$, $\log\bar x = 0.8473$, $\overline{\log x} = 0.6931$, right side $0.1542$. Solving gives $\hat k = 3.4012$, $\hat\theta = 2.3333/3.4012 = 0.6860$; `scipy` gives the same.

**Weighted version** (used for soft fits, Section 6): with weights $w_i$, maximise $\sum_iw_i\log f(x_i)$. Every step is the same with $\sum_i$ replaced by $\sum_iw_i$ and $N$ by $\sum_iw_i$.

---

## 2. Truncated likelihood

**Claim.** If $X$ has density $f$ and CDF $F$ but is only observed when $a \le X \le b$, the density of what we see is

$$f(x\mid a\le X\le b) = \frac{f(x)}{F(b) - F(a)}\quad\text{for } a \le x \le b.$$

**Proof.**

1. For $a \le x_1 < x_2 \le b$, conditional probability gives $P(x_1 \le X \le x_2\mid a \le X \le b) = \frac{P(x_1 \le X \le x_2)}{P(a \le X \le b)} = \frac{\int_{x_1}^{x_2}f(x)dx}{F(b) - F(a)}$ (the event $x_1 \le X \le x_2$ lies inside $a \le X \le b$).
2. So the conditional density is $f(x)/(F(b) - F(a))$ on $[a, b]$. ∎

**Check:** it integrates to 1: $\int_a^b\frac{f(x)}{F(b) - F(a)}dx = \frac{F(b) - F(a)}{F(b) - F(a)} = 1$. Without the denominator the observed data's "density" integrates to less than 1, and the fit is pushed to put all its mass inside $[a, b]$, which biases the parameters (e.g. a state cut off at a hard threshold looks narrower than it is).

---

## 3. Von Mises facts

**Normalisation.** $\int_0^{2\pi}e^{\kappa\cos(\phi - \mu)}d\phi = 2\pi I_0(\kappa)$.

1. Substitute $\theta = \phi - \mu$ ($d\theta = d\phi$); the integral covers one full turn.
2. A periodic function integrates to the same value over any full turn, so $= \int_0^{2\pi}e^{\kappa\cos\theta}d\theta = 2\pi I_0(\kappa)$ (Section 0). ∎

**Mean resultant length.** $\mathbb E[\cos(\phi - \mu)] = \frac{I_1(\kappa)}{I_0(\kappa)}$.

1. Definition of expectation: $\mathbb E[\cos(\phi - \mu)] = \int_0^{2\pi}\cos(\phi - \mu)\,\frac{e^{\kappa\cos(\phi - \mu)}}{2\pi I_0(\kappa)}d\phi$.
2. Same substitution: $= \frac{1}{2\pi I_0(\kappa)}\int_0^{2\pi}\cos\theta\,e^{\kappa\cos\theta}d\theta = \frac{2\pi I_1(\kappa)}{2\pi I_0(\kappa)} = \frac{I_1(\kappa)}{I_0(\kappa)}$. ∎

$\mathbb E[\sin(\phi - \mu)] = 0$: the density is symmetric about $\mu$, and $\sin$ is odd. This $I_1/I_0$ is the $c$ used in 5a Section 5. **Numbers:** κ = 0.73 → 0.343; κ = 1.07 → 0.471.

**MLE.**

1. $\log f(\phi_i) = \kappa\cos(\phi_i - \mu) - \log(2\pi I_0(\kappa))$, so $\ell(\mu, \kappa) = \kappa\sum_i\cos(\phi_i - \mu) - N\log(2\pi I_0(\kappa))$.
2. **μ:** $\frac{\partial}{\partial\mu}\cos(\phi_i - \mu) = \sin(\phi_i - \mu)$ (chain rule: inner derivative −1). So $\frac{\partial\ell}{\partial\mu} = \kappa\sum_i\sin(\phi_i - \mu) = 0$.
3. Expand with the difference formula: $\sin(\phi_i - \mu) = \sin\phi_i\cos\mu - \cos\phi_i\sin\mu$. So $\cos\mu\sum_i\sin\phi_i - \sin\mu\sum_i\cos\phi_i = 0$, i.e. $\cos\mu\sum\sin\phi_i = \sin\mu\sum\cos\phi_i$.
4. Divide by $\cos\mu\sum\cos\phi_i$: $\tan\hat\mu = \frac{\sum\sin\phi_i}{\sum\cos\phi_i}$; choosing the quadrant with atan2 gives $\hat\mu = \operatorname{atan2}(\sum\sin\phi_i, \sum\cos\phi_i)$: the **circular mean** (1a Section 4).
5. **κ:** $\frac{\partial\ell}{\partial\kappa} = \sum_i\cos(\phi_i - \hat\mu) - N\frac{I_0'(\kappa)}{I_0(\kappa)} = \sum_i\cos(\phi_i - \hat\mu) - N\frac{I_1(\kappa)}{I_0(\kappa)} = 0$.
6. At the circular mean, $\frac1N\sum_i\cos(\phi_i - \hat\mu) = \bar R$ (the mean vector, rotated so that it points along $\hat\mu$, has length $\bar R$). So

   $$\frac{I_1(\hat\kappa)}{I_0(\hat\kappa)} = \bar R. \qquad\blacksquare$$

κ is fitted by matching the model's mean resultant length to the data's.

---

## 4. KS statistic and AIC (definitions, why they're used)

- **KS distance:** $D = \sup_x\lvert F_N(x) - F(x)\rvert$, the largest vertical gap between the empirical CDF $F_N$ and the fitted CDF $F$: an effect size between 0 and 1. Its p-value depends on $\sqrt N\,D$, so with $N \sim 10^5$ even $D = 0.01$ gives $\sqrt N D \approx 3$ and a tiny p-value. That's why the project reports $D$, not p.
- **AIC** $= 2p - 2\hat\ell$ ($p$ = number of parameters): the $-2\hat\ell$ part rewards fit, $2p$ penalises complexity; it estimates out-of-sample fit (lower = better).

---

## 5. EM for a Gaussian mixture never decreases the likelihood

**Set-up.** $K$ components, weights $\pi_j$ ($\sum\pi_j = 1$), means $\mu_j$, variances $\sigma_j^2$. Write $\mathcal N_j(u) = \mathcal N(u;\mu_j, \sigma_j^2)$. Log-likelihood: $\ell(\theta) = \sum_i\log\sum_j\pi_j\mathcal N_j(u_i)$. The log of a sum has no closed-form maximum; EM goes around this.

**Step 1 (a lower bound).** Pick any weights $r_{ij} \ge 0$ with $\sum_jr_{ij} = 1$ for each $i$. Multiply and divide by $r_{ij}$ inside the sum, then apply Jensen with weights $r_{ij}$ and $z_j = \pi_j\mathcal N_j(u_i)/r_{ij}$:

$$\log\sum_j\pi_j\mathcal N_j(u_i) = \log\sum_jr_{ij}\frac{\pi_j\mathcal N_j(u_i)}{r_{ij}} \ \ge\ \sum_jr_{ij}\log\frac{\pi_j\mathcal N_j(u_i)}{r_{ij}}.$$

Sum over $i$ and call the right side $Q(\theta, r)$: $\ell(\theta) \ge Q(\theta, r)$ for every $\theta$ and $r$.

**Step 2 (E-step: make the bound touch).** Jensen is an equality when all $z_j = \pi_j\mathcal N_j(u_i)/r_{ij}$ are equal across $j$, i.e. $r_{ij} \propto \pi_j\mathcal N_j(u_i)$. Normalising so $\sum_jr_{ij} = 1$:

$$r_{ij} = \frac{\pi_j\mathcal N_j(u_i)}{\sum_l\pi_l\mathcal N_l(u_i)},$$

the **responsibilities** (the posterior probability that point $i$ came from component $j$). With these, computed at the current parameters $\theta^{\text{old}}$, $\ell(\theta^{\text{old}}) = Q(\theta^{\text{old}}, r)$.

**Step 3 (M-step: push the bound up).** Keep $r$ fixed and choose $\theta^{\text{new}}$ to maximise $Q(\cdot, r)$. Then, in order: Step 1, the M-step's choice, Step 2:

$$\ell(\theta^{\text{new}}) \ \ge\ Q(\theta^{\text{new}}, r) \ \ge\ Q(\theta^{\text{old}}, r) \ =\ \ell(\theta^{\text{old}}). \qquad\blacksquare$$

**M-step formulas.** Split the log in $Q$: $Q = \sum_i\sum_jr_{ij}\log\pi_j + \sum_i\sum_jr_{ij}\log\mathcal N_j(u_i) - \sum_i\sum_jr_{ij}\log r_{ij}$; the last term doesn't depend on $\theta$. With $\log\mathcal N_j(u) = -\frac12\log(2\pi) - \frac12\log\sigma_j^2 - \frac{(u - \mu_j)^2}{2\sigma_j^2}$:

- **Weights.** Maximise $\sum_jN_j\log\pi_j$, where $N_j = \sum_ir_{ij}$, subject to $\sum_j\pi_j = 1$. Lagrange: $\frac{\partial}{\partial\pi_j}$: $\frac{N_j}{\pi_j} = \lambda_{\text{Lagr}}$, so $\pi_j = N_j/\lambda_{\text{Lagr}}$. Sum over $j$: $1 = \sum_jN_j/\lambda_{\text{Lagr}} = N/\lambda_{\text{Lagr}}$ (since $\sum_j\sum_ir_{ij} = \sum_i1 = N$), so $\lambda_{\text{Lagr}} = N$ and $\pi_j = \frac{N_j}{N}$.
- **Means.** $\frac{\partial Q}{\partial\mu_j} = \sum_ir_{ij}\frac{u_i - \mu_j}{\sigma_j^2} = 0$ ⇒ $\sum_ir_{ij}u_i = \mu_j\sum_ir_{ij}$ ⇒ $\mu_j = \frac{\sum_ir_{ij}u_i}{N_j}$ (a responsibility-weighted mean).
- **Variances.** Write $v = \sigma_j^2$. $\frac{\partial Q}{\partial v} = \sum_ir_{ij}\Big(-\frac{1}{2v} + \frac{(u_i - \mu_j)^2}{2v^2}\Big) = 0$. Multiply by $2v^2$: $-v\,N_j + \sum_ir_{ij}(u_i - \mu_j)^2 = 0$ ⇒ $\sigma_j^2 = \frac{\sum_ir_{ij}(u_i - \mu_j)^2}{N_j}$. ∎

**Check:** 6 numbers $u = [0, 0.3, 0.5, 2.0, 2.4, 2.9]$, two components started at $\pi = (0.5, 0.5)$, $\mu = (0.5, 1.5)$, $\sigma = (1, 1)$. Log-likelihood $-9.464$ → $-9.101$ → $-8.977$ → $-8.592$ over three EM iterations, never decreasing ✓ (means move to 0.50 and 2.00).

---

## 6. Soft (posterior-weighted) per-state fits

Fitting state $j$'s gamma by maximising $\sum_ir_{ij}\log f(d_i;\theta_j)$ (the weighted version of Section 1, with weights $r_{ij}$) is exactly the M-step of Section 5 for a mixture of **gammas**, with responsibilities taken from the log-normal GMM. Every observation contributes to every state with weight $r_{ij}$, so no state is cut off at a hard boundary and Section 2's truncation never arises. ∎

---

## 7. Hard labels of a 1-D GMM are thresholds

**Claim.** Assigning each point to its most likely component splits the line into intervals: the boundaries are the solutions of a quadratic equation. **Proof.**

1. Point $u$ goes to the component with the largest $\pi_j\mathcal N_j(u)$, equivalently the largest $\log(\pi_j\mathcal N_j(u)) = \log\pi_j - \log\sigma_j - \frac12\log2\pi - \frac{(u - \mu_j)^2}{2\sigma_j^2}$.
2. The boundary $u^*$ between components 1 and 2 is where they are equal (the $\frac12\log2\pi$ cancels):

   $$\log\pi_1 - \log\sigma_1 - \frac{(u - \mu_1)^2}{2\sigma_1^2} = \log\pi_2 - \log\sigma_2 - \frac{(u - \mu_2)^2}{2\sigma_2^2}.$$

3. Expand $(u - \mu_j)^2 = u^2 - 2\mu_ju + \mu_j^2$ and collect powers of $u$:

   $$\Big(\frac{1}{2\sigma_2^2} - \frac{1}{2\sigma_1^2}\Big)u^2 + \Big(\frac{\mu_1}{\sigma_1^2} - \frac{\mu_2}{\sigma_2^2}\Big)u + \Big(\frac{\mu_2^2}{2\sigma_2^2} - \frac{\mu_1^2}{2\sigma_1^2} + \log\frac{\pi_1\sigma_2}{\pi_2\sigma_1}\Big) = 0,$$

   a **quadratic** in $u$ (linear if $\sigma_1 = \sigma_2$): at most two crossing points. ∎

With three ordered, well-separated components this gives two thresholds. Back-transforming $d^* = 10^{u^*} - 1$ (the features are $u = \log_{10}(d + 1)$) gives **9.7 m and 159 m** in this project.

---

## 8. BIC

**Formula.** $\text{BIC} = -2\hat\ell + p\ln N$; choose the model with the smallest BIC. **Where it comes from (Laplace approximation, sketch with all steps):**

1. The evidence for a model is $p(\text{data}) = \int L(\theta)\,\pi(\theta)\,d\theta$ (likelihood averaged over a prior $\pi$).
2. Near the MLE, a second-order Taylor expansion (1a Section 0) of $\ell = \log L$: $\ell(\theta) \approx \hat\ell - \frac12(\theta - \hat\theta)^\top H(\theta - \hat\theta)$, where $H$ (the negative second derivative matrix) grows like $N$: $H \approx N\,\bar H$.
3. Then $L(\theta) \approx e^{\hat\ell}e^{-\frac12(\theta - \hat\theta)^\top H(\theta - \hat\theta)}$, a Gaussian bump. Its integral is $e^{\hat\ell}(2\pi)^{p/2}\det(H)^{-1/2}$, and $\det(H) = N^p\det(\bar H)$.
4. Taking logs (and treating the prior as roughly constant near $\hat\theta$): $\log p(\text{data}) \approx \hat\ell - \frac p2\ln N + \text{(terms that don't grow with } N)$.
5. Multiply by $-2$: $-2\log p(\text{data}) \approx -2\hat\ell + p\ln N = \text{BIC}$.

**Parameter count** for a 1-D GMM with $K$ components: $K$ means + $K$ variances + $(K - 1)$ free weights (the last is fixed by $\sum\pi_j = 1$) $= 3K - 1$. For $K = 3$: 8.

---

## 9. Cohen's kappa

**Claim.** $\kappa = \frac{p_o - p_e}{1 - p_e}$ is 0 for chance agreement and 1 for perfect agreement.

1. Observed agreement $p_o$ = fraction of items given the same label by both labellings.
2. If the two labellings were independent with label shares $p^A_c$ and $p^B_c$, then $P(\text{both say } c) = p^A_cp^B_c$, and the chance agreement is $p_e = \sum_cp^A_cp^B_c$.
3. Rescale: $p_o = p_e$ gives $\kappa = 0$; $p_o = 1$ gives $\kappa = \frac{1 - p_e}{1 - p_e} = 1$. ∎

**Check:** 100 items, two classes, both labellings 50/50, agreeing on 80: $p_o = 0.8$, $p_e = 0.5\cdot0.5 + 0.5\cdot0.5 = 0.5$, $\kappa = \frac{0.8 - 0.5}{1 - 0.5} = 0.6$.

---

## 10. PCA = eigen-decomposition of the covariance

**Set-up.** $Z$ = data matrix ($n$ rows, standardised features as columns, each column mean 0). Covariance $C = \frac{1}{n-1}Z^\top Z$ (symmetric). **Step 1: variance along a direction.** Projecting each row onto a unit vector $\mathbf w$ gives scores $Z\mathbf w$ (mean 0). Their variance: $\operatorname{Var}(Z\mathbf w) = \frac{1}{n-1}(Z\mathbf w)^\top(Z\mathbf w) = \mathbf w^\top\Big(\frac{1}{n-1}Z^\top Z\Big)\mathbf w = \mathbf w^\top C\mathbf w$. **Step 2: maximise it subject to $\mathbf w^\top\mathbf w = 1$.** Gradients: $\nabla(\mathbf w^\top C\mathbf w) = 2C\mathbf w$ (because $C$ is symmetric), $\nabla(\mathbf w^\top\mathbf w) = 2\mathbf w$. Lagrange: $2C\mathbf w = \lambda_{\text{eig}}\cdot2\mathbf w$, so

$$C\mathbf w = \lambda_{\text{eig}}\mathbf w:$$

$\mathbf w$ must be an eigenvector of $C$. **Step 3: which one.** For such a $\mathbf w$, $\mathbf w^\top C\mathbf w = \mathbf w^\top(\lambda_{\text{eig}}\mathbf w) = \lambda_{\text{eig}}\mathbf w^\top\mathbf w = \lambda_{\text{eig}}$: the variance equals the eigenvalue. So the best direction (PC1) is the eigenvector with the **largest** eigenvalue. PC2 maximises the same subject to also being perpendicular to PC1 → the next eigenvector, and so on. ∎

**Explained variance.** The eigenvalues sum to the trace of $C$ (sum of its diagonal). Standardised features have variance 1, so the diagonal is all 1s and $\operatorname{trace}(C)$ = number of features = 3 here. PC1's share is $\lambda_{\text{eig},1}/3$: 70.6 % + 24.5 % + 4.9 % = 100 %. **Check:** two standardised features with correlation 0.8, $C = \begin{pmatrix}1&0.8\\0.8&1\end{pmatrix}$: eigenvalues 1.8 and 0.2 (sum 2 = trace), eigenvectors $\frac{1}{\sqrt2}(1, 1)$ and $\frac{1}{\sqrt2}(-1, 1)$; PC1 explains $1.8/2 = 90$ %.

---

## Exercises

1. Show the gamma MLE equation in Section 1 has a solution by checking the limits of $\log k - \psi(k)$ as $k \to 0$ and $k \to \infty$.
2. Run 3 EM iterations by hand on $u = [0, 1, 4, 5]$ and check $\ell$ increases.
3. Compute $I_1/I_0$ for κ = 1.82 and 0.63 (`scipy.special.i0, i1`).

## See also (other sources)

- [[Integration vs differentiation of signals]]
- [[Integration rules#Introduction to integration|Introduction to integration]]
- [[Integration rules and proofs#General integration rules and proofs|General integration rules and proofs]]
- [[Variance and standard deviation]]
- [[Correlation#Variance, covariance and covariance functions|Variance, covariance and covariance functions]]
- [[Principal component analysis (PCA)]]
- [[Covariance and covariance matrices#Covariance - definition and matrices|Covariance - definition and matrices]]
- [[Determinant - geometric interpretation]]
