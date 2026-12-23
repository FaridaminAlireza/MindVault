---
type: theory
subject: Stork project theory
---
# Theory 08a - Proofs for note 8

Project: [[White stork GPS project]] · Main note: [[Theory 08 - Markov chains and agent-based models]]

**8a · Proofs for notes 8 and 10 (Markov chains, bouts, CRW, HMM forward algorithm)**

Uses 5a Section 5 (CRW displacement), 7a Section 3 (von Mises mean cosine). Every proof writes out each step, followed by a numeric check.

---

## 0. Prerequisites (review)

- **The chain used throughout** (GMM, 5-min steps, states R = resting, F = foraging, T = travelling; DATA_SUMMARY "Behaviour classification: GMM"):

  $$P = \begin{pmatrix}P_{RR}&P_{RF}&P_{RT}\\P_{FR}&P_{FF}&P_{FT}\\P_{TR}&P_{TF}&P_{TT}\end{pmatrix} = \begin{pmatrix}0.807&0.170&0.024\\0.302&0.639&0.059\\0.050&0.288&0.661\end{pmatrix},$$

  $P_{ij} = P(z_{t+1} = j\mid z_t = i)$. Each row sums to 1 (up to rounding: the printed rows sum to 1.001, 1.000, 0.999; computations below re-normalise them).

- **Law of total probability:** if $B_1, B_2, \dots$ split all possibilities into non-overlapping cases, $P(A) = \sum_lP(A\mid B_l)\,P(B_l)$. Conditioned on $C$ too: $P(A\mid C) = \sum_lP(A\mid B_l, C)\,P(B_l\mid C)$.
- **Markov property:** the next state depends only on the current one: $P(z_{t+1}\mid z_t, z_{t-1}, \dots) = P(z_{t+1}\mid z_t)$.
- **Matrix product:** $(AB)_{ij} = \sum_lA_{il}B_{lj}$; a row vector times a matrix: $(\mathbf v^\top P)_j = \sum_iv_iP_{ij}$.
- **Geometric series and its derivative** ($\lvert q\rvert < 1$): $\sum_{\ell\ge0}q^\ell = \frac{1}{1-q}$; differentiating term by term, $\sum_{\ell\ge1}\ell q^{\ell-1} = \frac{d}{dq}\frac{1}{1-q} = \frac{1}{(1-q)^2}$.
- **Ergodic theorem for Markov chains** (stated, not proved): for a finite chain that can reach every state from every state (irreducible) and doesn't cycle with a fixed period (aperiodic), the stationary distribution $\boldsymbol\pi$ is unique and the long-run fraction of time in state $i$ tends to $\pi_i$.

---

## 1. Multi-step transitions: $P^n$ (Chapman–Kolmogorov)

**Claim.** $P(z_{t+n} = j\mid z_t = i) = (P^n)_{ij}$. **Proof for $n = 2$.**

1. Split on the intermediate state $z_{t+1} = l$ (law of total probability, conditioned on $z_t = i$): $P(z_{t+2} = j\mid z_t = i) = \sum_lP(z_{t+2} = j\mid z_{t+1} = l, z_t = i)\,P(z_{t+1} = l\mid z_t = i)$.
2. Markov property: $P(z_{t+2} = j\mid z_{t+1} = l, z_t = i) = P(z_{t+2} = j\mid z_{t+1} = l) = P_{lj}$.
3. And $P(z_{t+1} = l\mid z_t = i) = P_{il}$. So the sum is $\sum_lP_{il}P_{lj} = (P^2)_{ij}$. **General $n$ (induction):** if it holds for $n$, split on $z_{t+n}$ the same way: $P(z_{t+n+1} = j\mid z_t = i) = \sum_l(P^n)_{il}P_{lj} = (P^{n+1})_{ij}$. ∎

**Check:** $P(z_{t+2} = T\mid z_t = R) = P_{RR}P_{RT} + P_{RF}P_{FT} + P_{RT}P_{TT}$ $= 0.807(0.024) + 0.170(0.059) + 0.024(0.661) = 0.0194 + 0.0100 + 0.0159 = 0.045$ ✓ (matrix power gives 0.0452). **Corollary.** A chain observed every $M$ steps is again a Markov chain, with matrix $P^M$ (e.g. $P^{12}$ for 60-min sampling of a 5-min chain).

---

## 2. Stationary distribution

**Definition.** $\boldsymbol\pi = (\pi_R, \pi_F, \pi_T)$ is stationary if $\boldsymbol\pi^\top P = \boldsymbol\pi^\top$ and $\sum_i\pi_i = 1$. **Claim.** If $z_0 \sim \boldsymbol\pi$, then every $z_t \sim \boldsymbol\pi$. **Proof.**

1. $P(z_1 = j) = \sum_iP(z_1 = j\mid z_0 = i)P(z_0 = i) = \sum_i\pi_iP_{ij} = (\boldsymbol\pi^\top P)_j = \pi_j$.
2. So $z_1 \sim \boldsymbol\pi$; repeating the argument from $z_1$ to $z_2$, and so on, gives every $z_t \sim \boldsymbol\pi$ (induction). ∎

So starting each simulated day from $\boldsymbol\pi$ needs no burn-in. **Computing it.** Write $\boldsymbol\pi^\top P = \boldsymbol\pi^\top$ column by column:

- column R: $0.807\pi_R + 0.302\pi_F + 0.050\pi_T = \pi_R$,
- column F: $0.170\pi_R + 0.639\pi_F + 0.288\pi_T = \pi_F$,
- column T: $0.024\pi_R + 0.059\pi_F + 0.661\pi_T = \pi_T$.

Because each row of $P$ sums to 1, the three equations add up to $\pi_R + \pi_F + \pi_T = \pi_R + \pi_F + \pi_T$: one of them is redundant. Keep two of them and add $\pi_R + \pi_F + \pi_T = 1$; solving gives

$$\boldsymbol\pi = (0.559,\ 0.342,\ 0.099).$$

Check: $\boldsymbol\pi^\top P$ returns $(0.559, 0.342, 0.099)$ ✓. All entries of $P$ are positive, so the chain is irreducible and aperiodic: $\boldsymbol\pi$ is unique and gives the long-run time shares (56 % resting, 34 % foraging, 10 % travelling). **Mixing:** every row of $P^{12}$ is already close to $\boldsymbol\pi$: (0.560, 0.341, 0.098), (0.558, 0.342, 0.099), (0.550, 0.345, 0.104). After one hour, the chain has almost forgotten where it started.

---

## 3. Bout lengths are geometric

**Claim.** In state $i$ with stay probability $q = P_{ii}$, the bout length $L$ (in steps) has $P(L = \ell) = q^{\ell-1}(1-q)$ and $P(L > \ell) = q^\ell$. **Proof.**

1. A bout lasts exactly $\ell$ steps iff, after the first step, the chain stays $\ell - 1$ times in a row and then leaves.
2. By the Markov property each stay has probability $q$ and the leave has probability $1 - q$, independently of what happened before, so the probability is $q\cdot q\cdots q\cdot(1 - q) = q^{\ell-1}(1-q)$.
3. $L > \ell$ iff the first $\ell$ transitions are all stays: $q^\ell$. ∎

**Mean.** $\mathbb E[L] = \sum_{\ell\ge1}\ell\,q^{\ell-1}(1-q) = (1-q)\sum_{\ell\ge1}\ell q^{\ell-1} = (1-q)\cdot\frac{1}{(1-q)^2} = \frac{1}{1-q}$. ∎ **Check:** travelling, $q = 0.661$: $\frac{1}{0.339} = 2.95$ steps = 14.7 min. **Memoryless.** $P(L > a + b\mid L > a) = \frac{P(L > a + b)}{P(L > a)} = \frac{q^{a+b}}{q^a} = q^b = P(L > b)$ (the event $L > a + b$ is inside $L > a$): a bout that has lasted 30 min is as likely to end now as one that just started. ∎

---

## 4. Share of time spent in long bouts (length-biased sampling)

**Claim.** The fraction of time in state $i$ that falls in bouts of length $\ge L_0$ is

$$\frac{\sum_{\ell\ge L_0}\ell\,P(L = \ell)}{\mathbb E[L]} = q^{L_0-1}\big[L_0(1-q) + q\big].$$

**Why the left side.** Over many bouts, bouts of length $\ell$ occur with frequency $P(L = \ell)$ and each covers $\ell$ time steps. So the time they cover is proportional to $\ell\,P(L = \ell)$, and the total time is proportional to $\sum_\ell\ell\,P(L = \ell) = \mathbb E[L]$. (Long bouts cover more moments: a random moment is more likely to fall in a long bout.) **Proof of the closed form.**

1. Numerator: $\sum_{\ell\ge L_0}\ell\,q^{\ell-1}(1-q) = (1-q)\sum_{\ell\ge L_0}\ell q^{\ell-1}$.
2. $\sum_{\ell\ge L_0}\ell q^{\ell-1}$ is the derivative of $\sum_{\ell\ge L_0}q^\ell = \frac{q^{L_0}}{1-q}$ (geometric series starting at $L_0$). Quotient rule: $\frac{d}{dq}\frac{q^{L_0}}{1-q} = \frac{L_0q^{L_0-1}(1-q) + q^{L_0}}{(1-q)^2}$.
3. Multiply by $(1-q)$: numerator $= \frac{L_0q^{L_0-1}(1-q) + q^{L_0}}{1-q}$.
4. Divide by $\mathbb E[L] = \frac{1}{1-q}$ (i.e. multiply by $1 - q$): $L_0q^{L_0-1}(1-q) + q^{L_0} = q^{L_0-1}\big[L_0(1-q) + q\big]$. ∎

**Check:** travel, $q = 0.661$, $L_0 = 12$ (≥ 60 min): $0.661^{11}\times(12\times0.339 + 0.661) = 0.0105\times4.729 = 0.0498$ ≈ **5 %**; summing the series directly gives 0.0498 ✓. (The simulation measured 3.7 %, partly because bouts are cut at day ends.) Real storks: **23.5 %**. This formula is the quantitative reason geometric bouts can't reproduce long migration flights.

---

## 5. Correlated random walk

**Model.** Heading recursion $\beta_{t+1} = \beta_t + \phi_{\text{turn},t}$ (turns from a von Mises with mean 0, concentration $\kappa$), position update by step $d_t$ along $\beta_{t+1}$: $\mathbf x_{t+1} = \mathbf x_t + d_t(\sin\beta_{t+1}, \cos\beta_{t+1})$ (east, north). Its displacement statistics are 5a Section 5.2 with $c = \mathbb E[\cos\phi_{\text{turn}}] = I_1(\kappa)/I_0(\kappa)$ (7a Section 3). With $\kappa = 0$, $I_1(0) = 0$, so $c = 0$: a simple random walk (resting jitter). ∎

---

## 6. HMM forward algorithm (note 10)

**Model.** Hidden states $z_1, \dots, z_T$ form a Markov chain (matrix $P$, initial distribution $\boldsymbol\pi$). Observations $x_t$ (step, turn) have density $f_j(x_t) = f(x_t\mid z_t = j)$ and are independent of everything else once $z_t$ is known. **Goal.** The likelihood $p(x_1, \dots, x_T)$, without summing over all $K^T$ state sequences. **Define** $\alpha_t(j) = p(x_1, \dots, x_t, z_t = j)$ (probability of the first $t$ observations and being in state $j$ at time $t$).

**Recursion.**

1. **Start:** $\alpha_1(j) = P(z_1 = j)\,f(x_1\mid z_1 = j) = \pi_jf_j(x_1)$.
2. **Step.** Split on the previous state (total probability): $\alpha_t(j) = \sum_ip(x_1, \dots, x_{t-1}, z_{t-1} = i, z_t = j, x_t)$.
3. Factor each term by the chain rule of probability: $p(x_{1..t-1}, z_{t-1} = i)\cdot P(z_t = j\mid z_{t-1} = i, x_{1..t-1})\cdot f(x_t\mid z_t = j, z_{t-1} = i, x_{1..t-1})$.
4. Simplify: the first factor is $\alpha_{t-1}(i)$; the second is $P_{ij}$ (Markov property: the past observations add nothing once $z_{t-1}$ is known); the third is $f_j(x_t)$ (the observation depends only on its own state). So

   $$\alpha_t(j) = f_j(x_t)\sum_i\alpha_{t-1}(i)\,P_{ij}.$$

5. **End:** sum out the last state: $p(x_1, \dots, x_T) = \sum_j\alpha_T(j)$. ∎

Cost: each step is $K$ sums of $K$ terms, so $O(TK^2)$, instead of $K^T$ sequences. In practice $\alpha$ is rescaled each step to avoid numerical underflow. **Check** (2 states, 3 observations): $\boldsymbol\pi = (0.6, 0.4)$, $P = \begin{pmatrix}0.9&0.1\\0.2&0.8\end{pmatrix}$, emission values $f_j(x_t)$: $t = 1$: (0.5, 0.1); $t = 2$: (0.4, 0.3); $t = 3$: (0.1, 0.6).

- $\alpha_1 = (0.6\times0.5,\ 0.4\times0.1) = (0.30, 0.04)$.
- $\alpha_2(1) = 0.4\,(0.30\times0.9 + 0.04\times0.2) = 0.4\times0.278 = 0.1112$; $\alpha_2(2) = 0.3\,(0.30\times0.1 + 0.04\times0.8) = 0.3\times0.062 = 0.0186$.
- Continuing to $t = 3$ and summing gives 0.02598, the same as adding up all $2^3 = 8$ state sequences one by one ✓.

**Why an HMM doesn't escape sampling effects** (note 10 Section 2): by Section 1 the state chain at 60 min is Markov with $P^{12}$, but a 60-min step's distribution depends on **all 12** fine states it spans, not on one state, so the emission assumption ($x_t$ depends only on $z_t$) breaks. ∎

---

## Exercises

1. Compute $P^3$ for the GMM matrix and read off the probability of being in T three steps after R.
2. Verify Section 4's closed form numerically for $q = 0.618$, $L_0 = 6$.
