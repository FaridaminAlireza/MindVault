---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/6a_proofs_spectral.md
part_of: "[[Theory 06a - Proofs for note 6]]"
tags: [stork-project/theory, level/1-foundation]
---
# Prerequisites for proofs 6a

From [[Theory 06a - Proofs for note 6]] (section: 0. Prerequisites (review))

- **DFT** of $N$ samples $y[0], \dots, y[N-1]$: $Y[k] = \sum_{n=0}^{N-1}y[n]\,e^{-j2\pi kn/N}$, $k = 0, \dots, N-1$.
- **Orthogonality of complex exponentials:**
  $$\sum_{n=0}^{N-1}e^{j2\pi(k-l)n/N} = \begin{cases}N & k = l,\\ 0 & k \ne l \ (0 \le k, l < N).\end{cases}$$
  *Why:* if $k = l$ every term is $e^0 = 1$. If $k \ne l$, it is a geometric series with
  ratio $w = e^{j2\pi(k-l)/N} \ne 1$ and $w^N = e^{j2\pi(k-l)} = 1$, so the sum is $\frac{1 - w^N}{1 - w} = 0$
  ([[Theory 05a - Proofs for note 5|5a Section 0]]).
- **Complex magnitude:** $\lvert z\rvert^2 = z\,\overline z$, and $\overline{e^{j\theta}} = e^{-j\theta}$.
- **Least squares with orthogonal regressors.** Fit $\mathbf y \approx \alpha\mathbf a + \beta\mathbf b$ by minimising
  $E = \lVert\mathbf y - \alpha\mathbf a - \beta\mathbf b\rVert^2$. Setting $\partial E/\partial\alpha = 0$ and $\partial E/\partial\beta = 0$:
  $(\mathbf a\cdot\mathbf a)\alpha + (\mathbf a\cdot\mathbf b)\beta = \mathbf y\cdot\mathbf a$ and $(\mathbf a\cdot\mathbf b)\alpha + (\mathbf b\cdot\mathbf b)\beta = \mathbf y\cdot\mathbf b$.
  If $\mathbf a\cdot\mathbf b = 0$ the equations separate:
  $\hat\alpha = \frac{\mathbf y\cdot\mathbf a}{\mathbf a\cdot\mathbf a}$, $\hat\beta = \frac{\mathbf y\cdot\mathbf b}{\mathbf b\cdot\mathbf b}$.
- **Residual is orthogonal to the fit:** at the least-squares solution the
  residual $\mathbf r = \mathbf y - \hat{\mathbf y}$ satisfies $\mathbf r\cdot\mathbf a = \mathbf r\cdot\mathbf b = 0$ (these are the two
  equations above), so also $\mathbf r\cdot\hat{\mathbf y} = 0$.
- **Exchangeability:** random variables $T_0, \dots, T_n$ are exchangeable if
  their joint distribution doesn't change when you permute them (relabel
  which is "observed" and which are "null").

## Topics

[[Least squares]] · [[Orthogonality]]

## See also (other sources)

- [[QR factorization]]
