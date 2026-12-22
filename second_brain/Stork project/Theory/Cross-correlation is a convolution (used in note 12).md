---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/3a_proofs_convolution.md
part_of: "[[Theory 03a - Proofs for note 3]]"
tags: [stork-project/theory, level/2-core]
---
# Cross-correlation is a convolution (used in note 12)

From [[Theory 03a - Proofs for note 3]] (section: 9. Cross-correlation is a convolution (used in note 12))

**Claim.** $r_{ab}[\tau] = \sum_n a[n]\,b[n+\tau]$ equals $(\tilde a * b)[\tau]$, where $\tilde a[n] = a[-n]$
(time-reversed $a$).
**Proof.**
1. $(\tilde a * b)[\tau] = \sum_k\tilde a[k]\,b[\tau - k] = \sum_k a[-k]\,b[\tau - k]$.
2. Re-index with $n = -k$ (so $k = -n$ and $\tau - k = \tau + n$):
   $= \sum_n a[n]\,b[\tau + n] = r_{ab}[\tau]$. ∎

**Check:** $a = [1, 2]$, $b = [0, 1, 2]$. Directly:
$r[0] = 1\cdot0 + 2\cdot1 = 2$, $r[1] = 1\cdot1 + 2\cdot2 = 5$, $r[2] = 1\cdot2 = 2$, $r[-1] = 2\cdot0 = 0$.
Convolving the reversed $a = [2, 1]$ with $b$: $[0, 2, 5, 2]$, the same values ✓.
In frequency (Section 7 plus time reversal), $R_{ab} = \overline{A}\,B$ for real signals.

## Topics

[[Convolution]] · [[Cross-correlation]]

## See also (other sources)

- [[Correlation theorem]]
