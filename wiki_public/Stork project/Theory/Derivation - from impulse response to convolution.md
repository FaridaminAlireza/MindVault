---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/3_convolution_and_lti.md
part_of: "[[Theory 03 - Convolution and LTI systems]]"
tags: [stork-project/theory, level/3-advanced]
---
# Derivation - from impulse response to convolution

From [[Theory 03 - Convolution and LTI systems]] (section: 3. Derivation: from impulse response to convolution)

**Idea:** any discrete-time signal can be written as a sum of **scaled and
shifted unit impulses**. Because an LTI system is linear and time-invariant,
we can find its response to each impulse separately and add the results.

Notation follows Section 1a: $\mathcal{T}\{s\}[n]$ = "apply the system to the whole
signal $s$, then read the output at index $n$". (Many textbooks write
$\mathcal{T}\{s[n]\}$ as shorthand for the same thing; Section 1a explains why the
longer form is more precise.)

### Step 1. Represent the input as individual impulses
Take the short signal

$$
s = [\,2,\ 3,\ 1\,] \qquad (s[0]=2,\ s[1]=3,\ s[2]=1)
$$

Instead of treating it as one signal, decompose it into three impulses:
- an impulse at position 0 with amplitude 2,
- an impulse at position 1 with amplitude 3,
- an impulse at position 2 with amplitude 1.

Mathematically:

$$
s[n] = 2\,\delta[n] + 3\,\delta[n-1] + 1\,\delta[n-2]
$$

(Check: at $n=1$ only $\delta[n-1]$ is nonzero, giving $s[1] = 3$.)

### Step 2. Apply the system to this representation
We want the output

$$
y[n] = \mathcal{T}\{s\}[n] = \mathcal{T}\big\{\,2\delta + 3\delta[\cdot-1] + \delta[\cdot-2]\,\big\}[n]
$$

### Step 3. Use linearity
Because the system is linear, the system operation **distributes over the
sum**, and the amplitudes come **outside**:

$$
y[n] = 2\,\mathcal{T}\{\delta\}[n] + 3\,\mathcal{T}\{\delta[\cdot-1]\}[n] + 1\,\mathcal{T}\{\delta[\cdot-2]\}[n]
$$

### Step 4. Use time invariance
By definition, the response to an impulse at position zero is the
**impulse response**:

$$
\mathcal{T}\{\delta\}[n] = h[n]
$$

Because the system is time-invariant, shifting the input impulse by one or two
positions shifts its output by exactly the same amount:

$$
\mathcal{T}\{\delta[\cdot-1]\}[n] = h[n-1], \qquad \mathcal{T}\{\delta[\cdot-2]\}[n] = h[n-2]
$$

(Time invariance means the same filtering rule is applied regardless of when
the input occurs.)

#### Why is the response to a shifted impulse the shifted impulse response?

In general, $\mathcal{T}\{\delta[\cdot-m]\}[n] = h[n-m]$. Here is a worked
example.

**A concrete system, defined by its rule.** Take a simple "echo" filter: the
output is the current value plus half of the previous value:

$$
y[n] = s[n] + 0.5\,s[n-1]
$$

Note that the rule uses the **same coefficients (1 and 0.5) at every $n$**, and
only looks at **relative** positions ($n$ and $n-1$). That is what makes it
time-invariant.

**(a) Input: impulse at position 0**, $s = \delta$ (1 at $n=0$, else 0).
Apply the rule at each $n$:

| $n$ | $s[n]$ | $s[n-1]$ | $y[n] = s[n] + 0.5\,s[n-1]$ |
|---|---|---|---|
| 0 | 1 | 0 | **1** |
| 1 | 0 | 1 | **0.5** |
| 2 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 |

So the impulse response is $h = [\,1,\ 0.5\,]$, i.e. $h[0] = 1$, $h[1] = 0.5$.

**(b) Input: impulse at position 2**, $s = \delta[\cdot-2]$ (1 at $n=2$, else 0).
Apply the **same** rule:

| $n$ | $s[n]$ | $s[n-1]$ | $y[n]$ | $h[n-2]$ |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | $h[-2] = 0$ |
| 1 | 0 | 0 | 0 | $h[-1] = 0$ |
| 2 | 1 | 0 | **1** | $h[0] = 1$ |
| 3 | 0 | 1 | **0.5** | $h[1] = 0.5$ |
| 4 | 0 | 0 | 0 | $h[2] = 0$ |

The output is **the same shape $[1, 0.5]$, just starting at position 2**. The
last column shows that this is exactly $h[n-2]$.

**Why it must happen.** The output at $n$ depends only on the input at $n$
and $n-1$, i.e. on the **distance from the spike**, not on the absolute time.
Moving the spike from 0 to 2 moves every "distance from the spike" by 2, so the
whole output pattern moves by 2. With a general shift $m$, the response is
the impulse response delayed by $m$: $h[n-m]$.

**How to read $h[n-m]$.** It is $h$ shifted **right** by $m$: at $n = m$ it
gives $h[0]$ (the start of the response), at $n = m+1$ it gives $h[1]$, and so
on. For $n < m$ it reads $h$ at negative indices, which is 0 for a causal
response: nothing happens before the spike.

**Counterexample: a time-varying system.** Suppose the gain changes with time,
like a sensor whose amplification drifts:

$$
y[n] = (n+1)\,s[n]
$$

- Impulse at 0: $y[0] = 1 \cdot 1 = 1$, so "$h$" $= [\,1\,]$.
- Impulse at 2: $y[2] = 3 \cdot 1 = 3$.

If time invariance held, the second output would be $h[n-2]$, i.e. 1 at $n=2$.
It is 3. **The shifted impulse does *not* give the shifted impulse response**,
so Step 4 fails and this system **cannot** be written as a convolution. Its
response to each impulse depends on *when* the impulse arrives.

**In this project:** the moving average and Savitzky–Golay filters apply the
same 5 coefficients at every 5-min point, at 08:00 or at 15:00, in summer or
in winter. So they are time-invariant, and a GPS spike at any time is smeared
in exactly the same way. (This is about the **filter**, not the bird: the
storks' *behaviour* is clearly not time-invariant, as the daily cycle in
[[Theory 06 - Spectral analysis|note 6]] shows.)

Back to the derivation. Substituting:

$$
y[n] = 2\,h[n] + 3\,h[n-1] + 1\,h[n-2]
$$

**Numerical check.** Take a simple impulse response $h = [\,1,\ 0.5\,]$
($h[0]=1$, $h[1]=0.5$, zero elsewhere):

| $n$ | $2h[n]$ | $3h[n-1]$ | $1h[n-2]$ | $y[n]$ |
|---|---|---|---|---|
| 0 | 2 | 0 | 0 | **2** |
| 1 | 1 | 3 | 0 | **4** |
| 2 | 0 | 1.5 | 1 | **2.5** |
| 3 | 0 | 0 | 0.5 | **0.5** |

Each row of the middle columns is one impulse's (scaled, shifted) response;
the output is their sum. `np.convolve([2, 3, 1], [1, 0.5])` gives
`[2, 4, 2.5, 0.5]`. Note the output has $3 + 2 - 1 = 4$ samples (Section 6).

### Step 5. Generalise to any signal
The same reasoning works for a signal with any number of samples. Every
signal can be written as

$$
s[n] = \sum_{k=-\infty}^{\infty} s[k]\,\delta[n-k]
$$

(sample $k$ is an impulse at position $k$ with amplitude $s[k]$). Each sample
contributes a **scaled and shifted copy of the impulse response**,
$s[k]\,h[n-k]$. Therefore:

$$
\boxed{\; y[n] = \sum_{k=-\infty}^{\infty} s[k]\,h[n-k] = (s * h)[n] \;}
$$

This is the **convolution equation**.

### The reasoning in one sentence
We decompose the input into individual impulses, use **linearity** to separate
their contributions, use **time invariance** to shift the known impulse
response, and add all contributions to obtain the output.

### One important point
**Both** linearity and time invariance are needed for this derivation.
Knowing the impulse response alone does **not** characterise an arbitrary
system; it completely characterises an **LTI** system. Example: the median
filter ([[Theory 02 - Median filter and outliers|note 2]]) maps $\delta$ to all zeros ($\operatorname{median}\{0,0,1,0,0\} = 0$),
so its "impulse response" is $h = 0$, yet it does not map every signal to zero
(it leaves a straight line unchanged). It is not linear, so $h$ says nothing
about it.

### From "sum over samples" to "sliding window"
Substituting $m = n - k$ gives the equivalent form

$$
y[n] = \sum_m h[m]\,s[n-m] = (h * s)[n]
$$

(**commutative**: $s * h = h * s$). For a centred filter with taps
$m = -K..K$, this is a **weighted sum of the window around $n$**:

$$
y[n] = h[-K]\,s[n+K] + \dots + h[0]\,s[n] + \dots + h[K]\,s[n-K]
$$

For symmetric $h$ (moving average, Savitzky–Golay), the flip in $n-m$ makes no
difference. That is why "convolution" and "sliding weighted average" are the
same thing here.

## Topics

[[Convolution]] · [[Moving average]] · [[Variance and standard deviation (topic)]]
