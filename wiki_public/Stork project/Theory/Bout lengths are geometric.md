---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/8a_proofs_markov_abm_hmm.md
part_of: "[[Theory 08a - Proofs for note 8]]"
tags: [stork-project/theory, level/2-core]
---
# Bout lengths are geometric

From [[Theory 08a - Proofs for note 8]] (section: 3. Bout lengths are geometric)

**Claim.** In state $i$ with stay probability $q = P_{ii}$, the bout length $L$ (in
steps) has $P(L = \ell) = q^{\ell-1}(1-q)$ and $P(L > \ell) = q^\ell$.
**Proof.**
1. A bout lasts exactly $\ell$ steps iff, after the first step, the chain stays
   $\ell - 1$ times in a row and then leaves.
2. By the Markov property each stay has probability $q$ and the leave has
   probability $1 - q$, independently of what happened before, so the
   probability is $q\cdot q\cdots q\cdot(1 - q) = q^{\ell-1}(1-q)$.
3. $L > \ell$ iff the first $\ell$ transitions are all stays: $q^\ell$. ∎

**Mean.**
$\mathbb E[L] = \sum_{\ell\ge1}\ell\,q^{\ell-1}(1-q) = (1-q)\sum_{\ell\ge1}\ell q^{\ell-1} = (1-q)\cdot\frac{1}{(1-q)^2} = \frac{1}{1-q}$. ∎
**Check:** travelling, $q = 0.661$: $\frac{1}{0.339} = 2.95$ steps = 14.7 min.
**Memoryless.** $P(L > a + b\mid L > a) = \frac{P(L > a + b)}{P(L > a)} = \frac{q^{a+b}}{q^a} = q^b = P(L > b)$ (the event
$L > a + b$ is inside $L > a$): a bout that has lasted 30 min is as likely to end
now as one that just started. ∎

## Topics

[[Markov chain]]
