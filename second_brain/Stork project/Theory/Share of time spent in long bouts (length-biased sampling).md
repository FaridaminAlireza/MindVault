---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/8a_proofs_markov_abm_hmm.md
part_of: "[[Theory 08a - Proofs for note 8]]"
tags: [stork-project/theory, level/3-advanced]
---
# Share of time spent in long bouts (length-biased sampling)

From [[Theory 08a - Proofs for note 8]] (section: 4. Share of time spent in long bouts (length-biased sampling))

**Claim.** The fraction of time in state $i$ that falls in bouts of length $\ge L_0$ is
$$\frac{\sum_{\ell\ge L_0}\ell\,P(L = \ell)}{\mathbb E[L]} = q^{L_0-1}\big[L_0(1-q) + q\big].$$
**Why the left side.** Over many bouts, bouts of length $\ell$ occur with
frequency $P(L = \ell)$ and each covers $\ell$ time steps. So the time they cover is
proportional to $\ell\,P(L = \ell)$, and the total time is proportional to
$\sum_\ell\ell\,P(L = \ell) = \mathbb E[L]$. (Long bouts cover more moments: a random moment is
more likely to fall in a long bout.)
**Proof of the closed form.**
1. Numerator: $\sum_{\ell\ge L_0}\ell\,q^{\ell-1}(1-q) = (1-q)\sum_{\ell\ge L_0}\ell q^{\ell-1}$.
2. $\sum_{\ell\ge L_0}\ell q^{\ell-1}$ is the derivative of $\sum_{\ell\ge L_0}q^\ell = \frac{q^{L_0}}{1-q}$ (geometric series
   starting at $L_0$). Quotient rule:
   $\frac{d}{dq}\frac{q^{L_0}}{1-q} = \frac{L_0q^{L_0-1}(1-q) + q^{L_0}}{(1-q)^2}$.
3. Multiply by $(1-q)$: numerator $= \frac{L_0q^{L_0-1}(1-q) + q^{L_0}}{1-q}$.
4. Divide by $\mathbb E[L] = \frac{1}{1-q}$ (i.e. multiply by $1 - q$):
   $L_0q^{L_0-1}(1-q) + q^{L_0} = q^{L_0-1}\big[L_0(1-q) + q\big]$. ∎

**Check:** travel, $q = 0.661$, $L_0 = 12$ (≥ 60 min):
$0.661^{11}\times(12\times0.339 + 0.661) = 0.0105\times4.729 = 0.0498$ ≈ **5 %**; summing the
series directly gives 0.0498 ✓. (The simulation measured 3.7 %, partly because
bouts are cut at day ends.) Real storks: **23.5 %**. This formula is the
quantitative reason geometric bouts can't reproduce long migration flights.
