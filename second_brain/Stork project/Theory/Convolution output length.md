---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/3a_proofs_convolution.md
part_of: "[[Theory 03a - Proofs for note 3]]"
tags: [stork-project/theory, level/1-foundation]
---
# Convolution output length

From [[Theory 03a - Proofs for note 3]] (section: 4. Output length $N + L - 1$)

**Claim.** If $s$ is nonzero only for $n = 0, \dots, N-1$ and $h$ only for
$n = 0, \dots, L-1$, then $y = s*h$ can be nonzero only for $n = 0, \dots, N+L-2$:
$N + L - 1$ samples.
**Proof.**
1. A term $s[k]\,h[n-k]$ can be nonzero only if both factors can be:
   $0 \le k \le N-1$ and $0 \le n - k \le L-1$.
2. From the second: $k \le n \le k + L - 1$.
3. Smallest possible $n$: take $k = 0$ and $n - k = 0$, giving $n = 0$.
4. Largest possible $n$: take $k = N-1$ and $n - k = L-1$, giving $n = N + L - 2$.
5. The indices $0, 1, \dots, N+L-2$ are $N + L - 1$ values. ∎

**Check:** $N = 3$, $L = 2$: $3 + 2 - 1 = 4$ samples, $y = [2, 4, 2.5, 0.5]$ ✓.
(`np.convolve` mode `full` returns all $N+L-1$; `same` crops to $N$; `valid`
keeps only the $N - L + 1$ outputs that never touch the zero padding.)

## Topics

[[Convolution]]
