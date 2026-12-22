---
type: theory
subject: Stork project theory
---
# Theory 03 - Convolution and LTI systems

Project: [[White stork GPS project]] · Proofs: [[Theory 03a - Proofs for note 3]]

**3 · Review: why filtering is a convolution, $y = s * h$**

This note reviews the maths behind writing a filter as $y = s * h$: where the formula comes from, what each term means, and how it applies to this project's speed signal $s[n]$. Notes 2 (median filter, **not** a convolution), 03 (smoothing) and 05 (spectra) build on it.

---

## 1. The setting: a system acting on a signal

A **system** $\mathcal{T}$ takes an input signal and produces an output:

$$
s[n] \;\longrightarrow\; \boxed{\mathcal{T}} \;\longrightarrow\; y[n] = \mathcal{T}\{s\}[n]
$$

Here $s[n]$ is e.g. the 5-min speed series (note 1) and $\mathcal{T}$ is a smoother. The question is: **when can $\mathcal{T}$ be written as $s * h$?** Answer: exactly when it is **linear** and **time-invariant (LTI)**.

### 1a. Notation: what the brackets mean (and why $\mathcal{T}\{s\}[n]$, not $\mathcal{T}\{s[n]\}$)

**Square brackets $[\,n\,]$: discrete-time index.** $s[n]$ means "the value of signal $s$ at sample number $n$". Signals & Systems (Oppenheim & Willsky) uses $[\,\cdot\,]$ for **discrete** time (integer $n$: fix 0, 1, 2, …) and $(\,\cdot\,)$ for **continuous** time (real $t$), e.g. $x(t)$. So $s[3]$ = the speed of the 4th 5-min step; $\mathbf{p}(t)$ = the bird's true continuous path, of which the tag only sees samples.

**$s$ vs $s[n]$: the whole signal vs one number.**

- $s$ (no index) = the **entire sequence** $(\dots, s[0], s[1], s[2], \dots)$: one object, like a whole column of the table.
- $s[n]$ = **one number** from it: one cell of that column.

**Curly braces $\{\,\cdot\,\}$: the input of the system.** $\mathcal{T}\{\cdot\}$ reads "apply system $\mathcal{T}$ to …". Braces are just a convention to distinguish "a system acting on a signal" from ordinary grouping parentheses.

**So $\mathcal{T}\{s\}[n]$ reads in two steps:**

1. $\mathcal{T}\{s\}$: give the system the **whole** input signal; the result is a whole output signal, call it $y$.
2. $[\,n\,]$: then read off that output **at index $n$**: $y[n]$.

$$
y = \mathcal{T}\{s\}, \qquad y[n] = \big(\mathcal{T}\{s\}\big)[n]
$$

**Why not $\mathcal{T}\{s[n]\}$?** That would mean "feed the system the single number $s[n]$". But a filter's output at $n$ depends on **several** input values, not just $s[n]$. A 5-point moving average:

$$
y[3] = \tfrac15\big(s[1] + s[2] + s[3] + s[4] + s[5]\big)
$$

needs $s[1]$ to $s[5]$. Knowing only $s[3]$ is not enough, so the system must receive the whole signal (or at least the window). Writing $\mathcal{T}\{s[n]\}$ would wrongly suggest a **memoryless** system, like $y[n] = s[n]^2$ or the activity indicator $a[n] = \mathbb{1}(d[n] \ge 15\ \text{m})$, where only the current sample matters. Those are the only cases where the sloppier notation is harmless.

| Notation | Meaning | Example |
|---|---|---|
| $s$ | the whole signal | all 5-min speeds of one segment |
| $s[n]$ | one value, discrete index | speed at step 3 |
| $x(t)$ | one value, continuous time | true position at 10:02:17 |
| $\mathcal{T}\{s\}$ | output signal of system $\mathcal{T}$ for input $s$ | smoothed speed series |
| $\mathcal{T}\{s\}[n]$ | that output at index $n$ | smoothed speed at step 3 |
| $(s * h)[n]$ | the convolution of $s$ and $h$ (a signal), at index $n$ | an LTI $\mathcal{T}$ |
| $\delta[\cdot - m]$ | the signal "impulse shifted to position $m$"; $\cdot$ marks the free index | spike at step $m$ |

The same logic explains $(s * h)[n]$: the parentheses group "$s * h$" into one new signal, and $[n]$ evaluates it at $n$. $s[n] * h[n]$ is common shorthand in textbooks, but strictly it's the signals $s$ and $h$ that are convolved, not two numbers.

---

## 2. Main terms

| Term | Definition | In this project |
|---|---|---|
| **Signal** | a sequence $s[n]$, one value per sample index $n$ | speed, step length, lat/lon per 5-min point |
| **Unit impulse** $\delta[n]$ | $\delta[0]=1$, $\delta[n]=0$ otherwise | a single "spike" at one time step |
| **Linearity** | $\mathcal{T}\{a s_1 + b s_2\} = a\,\mathcal{T}\{s_1\} + b\,\mathcal{T}\{s_2\}$ | doubling speeds doubles the smoothed speeds |
| **Time invariance** | if $s[n] \to y[n]$ then $s[n-n_0] \to y[n-n_0]$ | the filter behaves the same at 08:00 and 15:00 |
| **Impulse response** $h[n]$ | the output when the input is $\delta[n]$: $h = \mathcal{T}\{\delta\}$ | what the filter does to a single isolated spike |
| **Kernel / filter coefficients** | another name for $h[m]$ | MA: $\tfrac15(1,1,1,1,1)$; SG: $\tfrac1{35}(-3,12,17,12,-3)$ |
| **Convolution** | $(s*h)[n] = \sum_m s[m]\,h[n-m]$ | sliding weighted sum over the window |
| **FIR** (finite impulse response) | $h[m] \ne 0$ only for finitely many $m$ | both MA and SG: 5 nonzero taps |
| **Causal** | $h[m] = 0$ for $m < 0$ (uses only past and present) | not ours: our filters are **centred** (use future points too) |
| **Symmetric / zero-phase** | $h[m] = h[-m]$ | MA and SG: no time shift of features |
| **DC gain** | $\sum_m h[m]$: output for a constant input of 1 | must be 1 for a smoother (constants unchanged) |
| **Frequency response** $H(e^{j\omega})$ | $\sum_m h[m]e^{-j\omega m}$: how much each frequency passes | low-pass: slow changes pass, fast are damped |
| **Edge / boundary effects** | the window runs past the data at the ends | handled per segment; first/last $k$ points are less reliable |

---

## 3. Derivation: from impulse response to convolution

**Idea:** any discrete-time signal can be written as a sum of **scaled and shifted unit impulses**. Because an LTI system is linear and time-invariant, we can find its response to each impulse separately and add the results.

Notation follows Section 1a: $\mathcal{T}\{s\}[n]$ = "apply the system to the whole signal $s$, then read the output at index $n$". (Many textbooks write $\mathcal{T}\{s[n]\}$ as shorthand for the same thing; Section 1a explains why the longer form is more precise.)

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

Because the system is linear, the system operation **distributes over the sum**, and the amplitudes come **outside**:

$$
y[n] = 2\,\mathcal{T}\{\delta\}[n] + 3\,\mathcal{T}\{\delta[\cdot-1]\}[n] + 1\,\mathcal{T}\{\delta[\cdot-2]\}[n]
$$

### Step 4. Use time invariance

By definition, the response to an impulse at position zero is the **impulse response**:

$$
\mathcal{T}\{\delta\}[n] = h[n]
$$

Because the system is time-invariant, shifting the input impulse by one or two positions shifts its output by exactly the same amount:

$$
\mathcal{T}\{\delta[\cdot-1]\}[n] = h[n-1], \qquad \mathcal{T}\{\delta[\cdot-2]\}[n] = h[n-2]
$$

(Time invariance means the same filtering rule is applied regardless of when the input occurs.)

#### Why is the response to a shifted impulse the shifted impulse response?

In general, $\mathcal{T}\{\delta[\cdot-m]\}[n] = h[n-m]$. Here is a worked example.

**A concrete system, defined by its rule.** Take a simple "echo" filter: the output is the current value plus half of the previous value:

$$
y[n] = s[n] + 0.5\,s[n-1]
$$

Note that the rule uses the **same coefficients (1 and 0.5) at every $n$**, and only looks at **relative** positions ($n$ and $n-1$). That is what makes it time-invariant.

**(a) Input: impulse at position 0**, $s = \delta$ (1 at $n=0$, else 0). Apply the rule at each $n$:

| $n$ | $s[n]$ | $s[n-1]$ | $y[n] = s[n] + 0.5\,s[n-1]$ |
|---|---|---|---|
| 0 | 1 | 0 | **1** |
| 1 | 0 | 1 | **0.5** |
| 2 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 |

So the impulse response is $h = [\,1,\ 0.5\,]$, i.e. $h[0] = 1$, $h[1] = 0.5$.

**(b) Input: impulse at position 2**, $s = \delta[\cdot-2]$ (1 at $n=2$, else 0). Apply the **same** rule:

| $n$ | $s[n]$ | $s[n-1]$ | $y[n]$ | $h[n-2]$ |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | $h[-2] = 0$ |
| 1 | 0 | 0 | 0 | $h[-1] = 0$ |
| 2 | 1 | 0 | **1** | $h[0] = 1$ |
| 3 | 0 | 1 | **0.5** | $h[1] = 0.5$ |
| 4 | 0 | 0 | 0 | $h[2] = 0$ |

The output is **the same shape $[1, 0.5]$, just starting at position 2**. The last column shows that this is exactly $h[n-2]$.

**Why it must happen.** The output at $n$ depends only on the input at $n$ and $n-1$, i.e. on the **distance from the spike**, not on the absolute time. Moving the spike from 0 to 2 moves every "distance from the spike" by 2, so the whole output pattern moves by 2. With a general shift $m$, the response is the impulse response delayed by $m$: $h[n-m]$.

**How to read $h[n-m]$.** It is $h$ shifted **right** by $m$: at $n = m$ it gives $h[0]$ (the start of the response), at $n = m+1$ it gives $h[1]$, and so on. For $n < m$ it reads $h$ at negative indices, which is 0 for a causal response: nothing happens before the spike.

**Counterexample: a time-varying system.** Suppose the gain changes with time, like a sensor whose amplification drifts:

$$
y[n] = (n+1)\,s[n]
$$

- Impulse at 0: $y[0] = 1 \cdot 1 = 1$, so "$h$" $= [\,1\,]$.
- Impulse at 2: $y[2] = 3 \cdot 1 = 3$.

If time invariance held, the second output would be $h[n-2]$, i.e. 1 at $n=2$. It is 3. **The shifted impulse does *not* give the shifted impulse response**, so Step 4 fails and this system **cannot** be written as a convolution. Its response to each impulse depends on *when* the impulse arrives.

**In this project:** the moving average and Savitzky–Golay filters apply the same 5 coefficients at every 5-min point, at 08:00 or at 15:00, in summer or in winter. So they are time-invariant, and a GPS spike at any time is smeared in exactly the same way. (This is about the **filter**, not the bird: the storks' *behaviour* is clearly not time-invariant, as the daily cycle in note 6 shows.)

Back to the derivation. Substituting:

$$
y[n] = 2\,h[n] + 3\,h[n-1] + 1\,h[n-2]
$$

**Numerical check.** Take a simple impulse response $h = [\,1,\ 0.5\,]$ ($h[0]=1$, $h[1]=0.5$, zero elsewhere):

| $n$ | $2h[n]$ | $3h[n-1]$ | $1h[n-2]$ | $y[n]$ |
|---|---|---|---|---|
| 0 | 2 | 0 | 0 | **2** |
| 1 | 1 | 3 | 0 | **4** |
| 2 | 0 | 1.5 | 1 | **2.5** |
| 3 | 0 | 0 | 0.5 | **0.5** |

Each row of the middle columns is one impulse's (scaled, shifted) response; the output is their sum. `np.convolve([2, 3, 1], [1, 0.5])` gives `[2, 4, 2.5, 0.5]`. Note the output has $3 + 2 - 1 = 4$ samples (Section 6).

### Step 5. Generalise to any signal

The same reasoning works for a signal with any number of samples. Every signal can be written as

$$
s[n] = \sum_{k=-\infty}^{\infty} s[k]\,\delta[n-k]
$$

(sample $k$ is an impulse at position $k$ with amplitude $s[k]$). Each sample contributes a **scaled and shifted copy of the impulse response**, $s[k]\,h[n-k]$. Therefore:

$$
\boxed{\; y[n] = \sum_{k=-\infty}^{\infty} s[k]\,h[n-k] = (s * h)[n] \;}
$$

This is the **convolution equation**.

### The reasoning in one sentence

We decompose the input into individual impulses, use **linearity** to separate their contributions, use **time invariance** to shift the known impulse response, and add all contributions to obtain the output.

### One important point

**Both** linearity and time invariance are needed for this derivation. Knowing the impulse response alone does **not** characterise an arbitrary system; it completely characterises an **LTI** system. Example: the median filter (note 2) maps $\delta$ to all zeros ($\operatorname{median}\{0,0,1,0,0\} = 0$), so its "impulse response" is $h = 0$, yet it does not map every signal to zero (it leaves a straight line unchanged). It is not linear, so $h$ says nothing about it.

### From "sum over samples" to "sliding window"

Substituting $m = n - k$ gives the equivalent form

$$
y[n] = \sum_m h[m]\,s[n-m] = (h * s)[n]
$$

(**commutative**: $s * h = h * s$). For a centred filter with taps $m = -K..K$, this is a **weighted sum of the window around $n$**:

$$
y[n] = h[-K]\,s[n+K] + \dots + h[0]\,s[n] + \dots + h[K]\,s[n-K]
$$

For symmetric $h$ (moving average, Savitzky–Golay), the flip in $n-m$ makes no difference. That is why "convolution" and "sliding weighted average" are the same thing here.

---

## 4. Worked example on a speed signal

5-min speeds (m/s) around a short flight:

```
n    : 0     1     2     3     4     5     6
s[n] : 0.02  0.03  0.02  9.0   0.05  0.02  0.03
```

**Moving average, $h = \tfrac15(1,1,1,1,1)$**, at $n = 3$:

$$
y[3] = \tfrac15(0.03 + 0.02 + 9.0 + 0.05 + 0.02) = 1.82\ \text{m/s}
$$

and $y[1] = y[2] = y[4] = y[5] \approx 1.8$ as well: the 9 m/s flight becomes five points of ~1.8 m/s. **The impulse response tells you this in advance:** a spike of height 9 becomes $9 \cdot h = (1.8, 1.8, 1.8, 1.8, 1.8)$.

**Savitzky–Golay, $h = \tfrac1{35}(-3,12,17,12,-3)$**, the spike becomes $9 \cdot h \approx (-0.77,\ 3.09,\ 4.37,\ 3.09,\ -0.77)$: still smeared (peak 4.4 instead of 9), plus **negative** speeds next to it, which are physically impossible. That's one reason the project computes features on raw positions and applies SG to **positions** (not to speeds) only as a sensitivity variant.

**Median filter** (window 5) at $n=3$: median$\{0.03, 0.02, 9.0, 0.05, 0.02\} = 0.03$. The flight **disappears**. It is not linear (no impulse response), so this can't be predicted with $h$. Useful for GPS spikes in positions, harmful if applied to real short flights in speed: which is why it's only used as a **detector** on positions with the shape condition (note 2).

| Filter | Output at the spike | Behaviour |
|---|---|---|
| none | 9.0 | real flight kept |
| moving average | 1.82 (spread over 25 min) | flight smeared, looks like slow movement |
| Savitzky–Golay | 4.37, with negative side lobes | less smeared, artefacts |
| median | 0.03 | flight erased |

---

## 5. Convolution theorem: the link to frequencies

Convolution in time is **multiplication in frequency**:

$$
y = s * h \quad\Longleftrightarrow\quad Y(e^{j\omega}) = S(e^{j\omega})\,H(e^{j\omega})
$$

**Why:** a complex exponential $e^{j\omega n}$ is an **eigenfunction** of every LTI system:

$$
\sum_k h[k]\,e^{j\omega(n-k)} = e^{j\omega n}\underbrace{\sum_k h[k]e^{-j\omega k}}_{H(e^{j\omega})}
$$

so each frequency component is just multiplied by the number $H(e^{j\omega})$.

- $\lvert H\rvert \approx 1$: that frequency passes (slow behaviour, daily trend).
- $\lvert H\rvert \approx 0$: it is removed (fast changes: noise **and** short flights).
- DC gain $H(e^{j0}) = \sum_k h[k] = 1$ for both MA and SG.

On the 5-min grid, $\omega = \pi$ ↔ a period of 2 samples (10 min). A 5-point MA has $H = 0$ at $\omega = 2\pi/5$ (period 25 min). **A flight lasting 1–2 samples is mostly high-frequency content, so a low-pass filter must damp it.** That is the frequency-domain explanation of the Day 4 decision not to smooth.

The same theorem explains:

- **leakage** in spectra (note 6): a finite record is $s \cdot w$ (multiplied by a window), so its spectrum is $S$ *convolved* with $W$;
- **aliasing** (note 5): sampling multiplies by an impulse train, so the spectrum is convolved with an impulse train → copies that overlap.

---

## 6. Properties worth knowing

| Property | Statement | Use |
|---|---|---|
| Commutative | $s*h = h*s$ | either view: "signal through filter" or "filter through signal" |
| Associative | $(s*h_1)*h_2 = s*(h_1*h_2)$ | two filters in series = one filter with kernel $h_1*h_2$ |
| Distributive | $s*(h_1+h_2) = s*h_1 + s*h_2$ | parallel filters add |
| Identity | $s*\delta = s$ | "no filter" |
| Shift | $s*\delta[\cdot-n_0] = s[n-n_0]$ | a pure delay is a convolution |
| Output length (full) | $N + L - 1$ for lengths $N$, $L$ | why `np.convolve` has modes `full`/`same`/`valid` |
| Noise variance (white input, var $\sigma^2$) | $\sigma^2\sum_k h[k]^2$ | MA5: ×0.20; SG5: ×0.49 (note 4) |

---

## 7. Edges: what happens at the ends of a segment

At $n < K$ or $n > N-1-K$ the window needs samples that don't exist. Options: zero-padding (biases towards 0), mirroring, shrinking the window, or simply dropping the first/last $K$ outputs (`mode="valid"`). In this project every day is a separate segment (night gap), so edge effects occur **twice a day**: worth knowing which option the code uses.

---

## Try it

```python
import numpy as np
s = np.array([0.02, 0.03, 0.02, 9.0, 0.05, 0.02, 0.03])
h_ma = np.ones(5)/5
h_sg = np.array([-3, 12, 17, 12, -3])/35
np.convolve(s, h_ma, mode="same").round(2)
np.convolve(s, h_sg, mode="same").round(2)      # note the negative values
# impulse response = response to delta
d = np.zeros(9); d[4] = 1
np.convolve(d, h_sg, mode="same")               # returns h itself
# linearity check
a, b = 2.0, -1.0; s2 = np.random.rand(7)
lhs = np.convolve(a*s + b*s2, h_ma, "same")
rhs = a*np.convolve(s, h_ma, "same") + b*np.convolve(s2, h_ma, "same")
np.allclose(lhs, rhs)                           # True; try with medfilt -> False
```

---

## Interview questions

- Why can an LTI system be written as a convolution? (Impulse decomposition + linearity + time invariance.)
- What is the impulse response, and what does it tell you about a smoother?
- Why is the median filter not a convolution? How would you show it?
- What does the convolution theorem say, and why are complex exponentials special for LTI systems?
- What happens to a 1-sample flight under a 5-point MA? Under SG? Under a median?
- Why can SG produce negative speeds, and why doesn't that matter for this project's default pipeline?

## See also (other sources)

- [[Spatial vs frequency-domain filtering]]
- [[Laplacian in the frequency domain (discrete)]]
