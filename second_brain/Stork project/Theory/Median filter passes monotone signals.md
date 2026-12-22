---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/2a_proofs_median_filter.md
part_of: "[[Theory 02a - Proofs for note 2]]"
tags: [stork-project/theory, level/2-core]
---
# Median filter passes monotone signals

From [[Theory 02a - Proofs for note 2]] (section: 4. Monotone signals pass unchanged)

*Uses: P-a, P-b, P-e.*

**Claim.** If the window $x[n-k], \dots, x[n+k]$ is monotone, then
$\tilde x[n] = x[n]$.

**Proof.**
1. Non-decreasing case: the window is already sorted, so
   $x_{(j)} = x[n-k+j-1]$.
2. The median is $x_{(k+1)} = x[n-k+k] = x[n]$.
3. Non-increasing case: sorting reverses the window; the middle element is
   still position $k+1$ from either end, i.e. $x[n]$. ∎

**Corollary 4a (straight, constant-velocity movement).** If the bird moves in a
straight line at any speed profile that doesn't reverse direction along each
axis, then $x[n]$ (east) and $y[n]$ (north) are each monotone over the window
(possibly constant), so the component-wise median returns the point itself.
Real flight segments are therefore never altered, however fast.

## Topics

[[Median filter (topic)]] · [[Sorting algorithms]]
