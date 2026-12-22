---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/7a_proofs_statistics.md
part_of: "[[Theory 07a - Proofs for note 7]]"
tags: [stork-project/theory, level/3-advanced]
---
# Truncated likelihood

From [[Theory 07a - Proofs for note 7]] (section: 2. Truncated likelihood)

**Claim.** If $X$ has density $f$ and CDF $F$ but is only observed when
$a \le X \le b$, the density of what we see is
$$f(x\mid a\le X\le b) = \frac{f(x)}{F(b) - F(a)}\quad\text{for } a \le x \le b.$$
**Proof.**
1. For $a \le x_1 < x_2 \le b$, conditional probability gives
   $P(x_1 \le X \le x_2\mid a \le X \le b) = \frac{P(x_1 \le X \le x_2)}{P(a \le X \le b)} = \frac{\int_{x_1}^{x_2}f(x)dx}{F(b) - F(a)}$
   (the event $x_1 \le X \le x_2$ lies inside $a \le X \le b$).
2. So the conditional density is $f(x)/(F(b) - F(a))$ on $[a, b]$. ∎

**Check:** it integrates to 1: $\int_a^b\frac{f(x)}{F(b) - F(a)}dx = \frac{F(b) - F(a)}{F(b) - F(a)} = 1$.
Without the denominator the observed data's "density" integrates to less
than 1, and the fit is pushed to put all its mass inside $[a, b]$, which
biases the parameters (e.g. a state cut off at a hard threshold looks
narrower than it is).

## Topics

[[Maximum likelihood]]
