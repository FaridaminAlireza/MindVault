---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/3_convolution_and_lti.md
part_of: "[[Theory 03 - Convolution and LTI systems]]"
tags: [stork-project/theory, level/1-foundation]
---
# The setting - a system acting on a signal

From [[Theory 03 - Convolution and LTI systems]] (section: 1. The setting: a system acting on a signal)

A **system** $\mathcal{T}$ takes an input signal and produces an output:

$$
s[n] \;\longrightarrow\; \boxed{\mathcal{T}} \;\longrightarrow\; y[n] = \mathcal{T}\{s\}[n]
$$

Here $s[n]$ is e.g. the 5-min speed series ([[Theory 01 - Signals and variables|note 1]]) and $\mathcal{T}$ is a
smoother. The question is: **when can $\mathcal{T}$ be written as $s * h$?**
Answer: exactly when it is **linear** and **time-invariant (LTI)**.

### 1a. Notation: what the brackets mean (and why $\mathcal{T}\{s\}[n]$, not $\mathcal{T}\{s[n]\}$)

**Square brackets $[\,n\,]$: discrete-time index.**
$s[n]$ means "the value of signal $s$ at sample number $n$". Signals & Systems
(Oppenheim & Willsky) uses $[\,\cdot\,]$ for **discrete** time (integer $n$:
fix 0, 1, 2, …) and $(\,\cdot\,)$ for **continuous** time (real $t$), e.g.
$x(t)$. So $s[3]$ = the speed of the 4th 5-min step; $\mathbf{p}(t)$ = the
bird's true continuous path, of which the tag only sees samples.

**$s$ vs $s[n]$: the whole signal vs one number.**
- $s$ (no index) = the **entire sequence** $(\dots, s[0], s[1], s[2], \dots)$:
  one object, like a whole column of the table.
- $s[n]$ = **one number** from it: one cell of that column.

**Curly braces $\{\,\cdot\,\}$: the input of the system.**
$\mathcal{T}\{\cdot\}$ reads "apply system $\mathcal{T}$ to …". Braces are just
a convention to distinguish "a system acting on a signal" from ordinary
grouping parentheses.

**So $\mathcal{T}\{s\}[n]$ reads in two steps:**
1. $\mathcal{T}\{s\}$: give the system the **whole** input signal; the result
   is a whole output signal, call it $y$.
2. $[\,n\,]$: then read off that output **at index $n$**: $y[n]$.

$$
y = \mathcal{T}\{s\}, \qquad y[n] = \big(\mathcal{T}\{s\}\big)[n]
$$

**Why not $\mathcal{T}\{s[n]\}$?** That would mean "feed the system the single
number $s[n]$". But a filter's output at $n$ depends on **several** input
values, not just $s[n]$. A 5-point moving average:

$$
y[3] = \tfrac15\big(s[1] + s[2] + s[3] + s[4] + s[5]\big)
$$

needs $s[1]$ to $s[5]$. Knowing only $s[3]$ is not enough, so the system must
receive the whole signal (or at least the window). Writing $\mathcal{T}\{s[n]\}$
would wrongly suggest a **memoryless** system, like $y[n] = s[n]^2$ or
the activity indicator $a[n] = \mathbb{1}(d[n] \ge 15\ \text{m})$, where only
the current sample matters. Those are the only cases where the sloppier
notation is harmless.

| Notation | Meaning | Example |
|---|---|---|
| $s$ | the whole signal | all 5-min speeds of one segment |
| $s[n]$ | one value, discrete index | speed at step 3 |
| $x(t)$ | one value, continuous time | true position at 10:02:17 |
| $\mathcal{T}\{s\}$ | output signal of system $\mathcal{T}$ for input $s$ | smoothed speed series |
| $\mathcal{T}\{s\}[n]$ | that output at index $n$ | smoothed speed at step 3 |
| $(s * h)[n]$ | the convolution of $s$ and $h$ (a signal), at index $n$ | an LTI $\mathcal{T}$ |
| $\delta[\cdot - m]$ | the signal "impulse shifted to position $m$"; $\cdot$ marks the free index | spike at step $m$ |

The same logic explains $(s * h)[n]$: the parentheses group "$s * h$" into one
new signal, and $[n]$ evaluates it at $n$. $s[n] * h[n]$ is common shorthand in
textbooks, but strictly it's the signals $s$ and $h$ that are convolved, not
two numbers.

## Topics

[[Convolution]]
