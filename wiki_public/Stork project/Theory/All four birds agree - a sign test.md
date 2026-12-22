---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/9a_proofs_evaluation.md
part_of: "[[Theory 09a - Proofs for note 9]]"
tags: [stork-project/theory, level/2-core]
---
# All four birds agree - a sign test

From [[Theory 09a - Proofs for note 9]] (section: 6. "All four birds agree": a sign test)

**Claim.** Under the null "no systematic effect", the chance that all four
birds shift in the predicted direction is $\frac{1}{16}$.
**Proof.**
1. Under the null, each bird's shift is equally likely up or down:
   $P(\text{bird matches prediction}) = \frac12$.
2. Birds are independent, so multiply:
   $P(\text{all 4 match}) = \frac12\cdot\frac12\cdot\frac12\cdot\frac12 = \frac{1}{16} = 0.0625$. ∎

Weak alone (above 0.05), but stronger because it holds for **every** method,
with the direction predicted *before* looking (from the simulation).
Combining methods isn't a simple product, since all methods use the same four
birds (not independent).
