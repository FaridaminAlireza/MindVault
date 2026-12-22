---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/5a_proofs_resampling_aliasing.md
part_of: "[[Theory 05a - Proofs for note 5]]"
tags: [stork-project/theory, level/2-core]
---
# Probability that a short bout gets a fix

From [[Theory 05a - Proofs for note 5]] (section: 3. Probability that a short bout gets a fix)

**Claim.** Fixes at times $\phi_{\text{phase}} + i\Delta$ ($i$ = whole numbers) with a random phase
$\phi_{\text{phase}} \sim \text{Uniform}[0, \Delta)$. A bout $[t_0, t_0 + D)$ with $D \le \Delta$ contains a fix with
probability $D/\Delta$.
**Proof.**
1. Fixes are $\Delta$ apart and the bout is at most $\Delta$ long, so it contains at most
   one fix.
2. Measure the first fix at or after $t_0$: it is at $t_0 + u$ with
   $u = (\phi_{\text{phase}} - t_0) \bmod \Delta$, a number in $[0, \Delta)$.
3. The bout contains a fix iff $u < D$.
4. Shifting a uniform variable by a constant and wrapping it modulo $\Delta$ keeps
   it uniform on $[0, \Delta)$ (the circle has no preferred point). So $u \sim \text{Uniform}[0, \Delta)$.
5. $P(u < D) = D/\Delta$. ∎

**Example:** mean travel bout $D = 13$ min, $\Delta = 60$ min: $13/60 = 0.217$, so only
≈ 22 % of such bouts get any fix (a simulation with $10^6$ random phases gives
0.217). For $D > \Delta$ at least one fix is certain.
