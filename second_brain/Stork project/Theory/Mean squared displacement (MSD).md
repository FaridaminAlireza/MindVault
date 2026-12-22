---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/5a_proofs_resampling_aliasing.md
part_of: "[[Theory 05a - Proofs for note 5]]"
tags: [stork-project/theory, level/2-core]
---
# Mean squared displacement (MSD)

From [[Theory 05a - Proofs for note 5]] (section: 5. Mean squared displacement (MSD))

### 5.1 Uncorrelated directions: grows like $M$
**Claim.** If the fine steps are independent with mean $\mathbf 0$ and length $d$,
$\mathbb E\lVert\mathbf D_M\rVert^2 = Md^2$.
**Proof.**
1. $\lVert\mathbf D_M\rVert^2 = \mathbf D_M\cdot\mathbf D_M = \big(\sum_i\Delta\mathbf p_i\big)\cdot\big(\sum_j\Delta\mathbf p_j\big) = \sum_i\sum_j\Delta\mathbf p_i\cdot\Delta\mathbf p_j$.
2. Split into $i = j$ terms and $i \ne j$ terms:
   $= \sum_i\lVert\Delta\mathbf p_i\rVert^2 + \sum_{i\ne j}\Delta\mathbf p_i\cdot\Delta\mathbf p_j$.
3. Take expectations. For $i \ne j$, independence gives
   $\mathbb E[\Delta\mathbf p_i\cdot\Delta\mathbf p_j] = \mathbb E[\Delta\mathbf p_i]\cdot\mathbb E[\Delta\mathbf p_j] = \mathbf 0\cdot\mathbf 0 = 0$.
4. Each $\lVert\Delta\mathbf p_i\rVert^2 = d^2$, and there are $M$ of them: $\mathbb E\lVert\mathbf D_M\rVert^2 = Md^2$. ∎

So the typical (root-mean-square) displacement is $d\sqrt M$.

### 5.2 Correlated random walk: the formula in [[Theory 05 - Resampling, interpolation and aliasing|note 5]]
**Set-up.** Constant step length $d$; headings $\theta_{i+1} = \theta_i + \phi_{\text{turn},i}$ with
independent, identically distributed, symmetric turns; $c = \mathbb E[\cos\phi_{\text{turn}}]$.
**Claim.**
$$\mathbb E\lVert\mathbf D_M\rVert^2 = Md^2\left[\frac{1+c}{1-c} - \frac{2c(1-c^M)}{M(1-c)^2}\right].$$
**Proof.**
1. Each step is $\Delta\mathbf p_i = d(\cos\theta_i, \sin\theta_i)$, so
   $\Delta\mathbf p_i\cdot\Delta\mathbf p_j = d^2(\cos\theta_i\cos\theta_j + \sin\theta_i\sin\theta_j) = d^2\cos(\theta_j - \theta_i)$
   (difference formula, [[Theory 01a - Proofs for note 1|1a Section 0]]).
2. For $j > i$, $\theta_j - \theta_i = \phi_{\text{turn},i} + \phi_{\text{turn},i+1} + \dots + \phi_{\text{turn},j-1}$: a sum of $k = j - i$
   independent turns.
3. Use complex exponentials to turn the sum into a product:
   $e^{j(\theta_j - \theta_i)} = e^{j\phi_{\text{turn},i}}\cdots e^{j\phi_{\text{turn},j-1}}$. Independence ⇒ the expectation of
   the product is the product of expectations: $\mathbb E[e^{j(\theta_j - \theta_i)}] = c\cdot c\cdots c = c^k$.
4. Real parts: $\mathbb E[\cos(\theta_j - \theta_i)] = c^k$ (since $c^k$ is real). By symmetry the same
   holds for $j < i$ with $k = \lvert j - i\rvert$, and for $j = i$ ($c^0 = 1$).
5. From Section 5.1 Step 1, $\mathbb E\lVert\mathbf D_M\rVert^2 = d^2\sum_i\sum_jc^{\lvert j-i\rvert}$. Count the pairs: $M$
   pairs with $\lvert j - i\rvert = 0$; for lag $k \ge 1$ there are $M - k$ ordered pairs with
   $j - i = k$ and $M - k$ with $i - j = k$. So
   $$\mathbb E\lVert\mathbf D_M\rVert^2 = d^2\Big[M + 2\sum_{k=1}^{M-1}(M - k)c^k\Big].$$
6. Evaluate the sum. Split it: $\sum_{k=1}^{M-1}(M-k)c^k = M\sum_{k=1}^{M-1}c^k - \sum_{k=1}^{M-1}k\,c^k$.
   - First part: $\sum_{k=1}^{M-1}c^k = \frac{c - c^M}{1 - c}$ (geometric series from $k = 1$).
   - Second part: $\sum_{k=1}^{M-1}k\,c^k = c\frac{d}{dc}\sum_{k=0}^{M-1}c^k = c\frac{d}{dc}\frac{1 - c^M}{1 - c}
     = c\,\frac{-Mc^{M-1}(1-c) + (1 - c^M)}{(1 - c)^2}$ (quotient rule).
   - Combine and simplify (the $c^M$ terms collect):
     $\sum_{k=1}^{M-1}(M-k)c^k = \frac{Mc}{1 - c} - \frac{c(1 - c^M)}{(1 - c)^2}$.
7. Substitute into Step 5:
   $d^2\Big[M + \frac{2Mc}{1-c} - \frac{2c(1-c^M)}{(1-c)^2}\Big]$. Combine the first two terms:
   $M + \frac{2Mc}{1-c} = M\frac{(1 - c) + 2c}{1 - c} = M\frac{1 + c}{1 - c}$. Take $Md^2$ out:
   $\mathbb E\lVert\mathbf D_M\rVert^2 = Md^2\Big[\frac{1+c}{1-c} - \frac{2c(1-c^M)}{M(1-c)^2}\Big]$. ∎

**Checks.**
- $c = 0$: bracket $= 1 - 0$, so $Md^2$, matching Section 5.1 ✓.
- $c \to 1$ (straight line): the displacement is $Md$, so $M^2d^2$ (the formula
  approaches this as $c \to 1$).
- Numeric: $M = 12$, $c = 0.34$ (foraging, κ = 0.73). Formula: $22.80\,d^2$; the
  direct sum of Step 5 gives the same $22.80\,d^2$; a simulation with
  200,000 von Mises walks gives $22.96\,d^2$ (sampling noise). Root-mean-square
  displacement $\sqrt{22.80}\,d = 4.78\,d$, i.e. **40 %** of the path length $12d$: a
  60-min step "sees" less than half of a foraging hour's movement.

### 5.3 Resting: displacement doesn't grow
For a still bird, all fine steps are noise, and the telescoping sum of
Section 4 leaves only the two end errors:
$\mathbf D_M = \boldsymbol\varepsilon_{(n+1)M} - \boldsymbol\varepsilon_{nM}$. That is the same as a single 5-min step of a still bird,
so it has the same Rayleigh distribution ([[Theory 01a - Proofs for note 1|1a Section 5]]), whatever $M$ is. ∎

## Topics

[[Sampling and aliasing]]
