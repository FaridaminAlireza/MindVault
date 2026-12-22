---
type: concept
subject: Probability and statistics
---
# Histogram moments, uniformity and entropy

Index: [[Mathematics/Probability and statistics/index|Probability and statistics]]

![[histogram_moments.png|680]]
*Figure: Normalised gray-level histograms of three synthetic images with their mean, standard deviation and entropy: dark, low contrast: mean 60, σ 12, 5.63 bits; high contrast: mean 119, σ 82, 7.14 bits; near uniform: mean 127, σ 74, 8.00 bits. The flattest histogram has the highest entropy (at most 8 bits for 256 levels).*

## Key idea

### Introduction

A normalized image histogram can be treated as a probability distribution.

Suppose an image has gray levels $z_i$, where $i$ goes from 0 to $L-1$. The normalized histogram is:

$$p(z_i) = \frac{\text{number of pixels with gray level } z_i}{\text{total number of pixels}}$$

Because $p(z_i)$ represents probabilities: $\sum p(z_i) = 1$

Once we interpret the histogram as a probability distribution, we can calculate statistical quantities such as:

1. **Mean:** where the histogram is centered
2. **Variance:** how spread out the histogram is
3. **Third moment:** how asymmetric the histogram is
4. **Uniformity:** how concentrated or spread out the histogram is
5. **Entropy:** how uncertain or unpredictable the gray level is

---

### 1. First moment: mean

The mean gray level is:

$$m = \sum z_i\, p(z_i)$$

The mean tells us where the histogram is centered. For example, if most pixels are around gray level 100, then the mean will be around 100.

---

### 2. Second moment: variance

Variance measures how far the gray levels are spread around the mean.

$$\text{variance} = \sum (z_i - m)^2\, p(z_i)$$

The square is important because otherwise positive and negative deviations would cancel.

**For example:**

- A pixel 10 units below the mean has $(z_i - m) = -10$
- A pixel 10 units above the mean has $(z_i - m) = +10$
- After squaring: $(-10)^2 = 100$, $(+10)^2 = 100$

Therefore both contribute positively to the variance.

---

### 3. Third central moment: skewness

The third central moment is:

$$\mu_3 = \sum (z_i - m)^3\, p(z_i)$$

The important difference from variance is the power of 3. Because the exponent is odd:

- positive deviations remain positive
- negative deviations remain negative

For example: $(+2)^3 = +8$, $(-2)^3 = -8$

Therefore the third moment preserves information about which side of the mean contains more of the tail of the distribution.

#### Positive skewness

If the histogram has a longer tail toward higher gray levels, then the third moment tends to be positive.

**Example:** Most pixels are relatively dark, but a smaller number of very bright pixels extend the right side. Those bright pixels have $z_i - m > 0$ and therefore $(z_i - m)^3 > 0$. So $\mu_3 > 0$.

> Positive skewness means a longer/right-side positive tail.

#### Negative skewness

If the histogram has a longer tail toward lower gray levels, then the third moment tends to be negative.

**Example:** The dark pixels extending toward the left have $z_i - m < 0$ and therefore $(z_i - m)^3 < 0$. So $\mu_3 < 0$.

> Negative skewness means a longer/left-side negative tail.

#### Symmetric histogram

For a symmetric histogram, positive and negative contributions cancel. Therefore $\mu_3 = 0$.

Conceptually: negative contribution + positive contribution = 0

**So:**

| Third moment | Shape |
|---|---|
| positive | longer right tail |
| negative | longer left tail |
| zero | symmetric distribution |

---

### 4. Uniformity

A common histogram measure called uniformity is:

$$U = \sum p(z_i)^2$$

It measures how concentrated the probability mass is.

The important idea is: large probability values become even larger when squared.

For a gray level image, the more gray levels you spread the probability across, the less concentrated the distribution becomes. And because uniformity uses squares, spreading the probability out makes the sum smaller.

For example: $0.8^2 = 0.64$, $0.1^2 = 0.01$, $0.05^2 = 0.0025$

Therefore a histogram with one dominant gray level produces a large uniformity value.

#### Extreme case 1: all pixels have one gray level

Suppose $p(z_1) = 1$ and every other probability is zero. Then:

$$U = 1^2 + 0^2 + 0^2 + \dots = 1$$

This is maximum concentration.

#### Extreme case 2: perfectly uniform histogram

Suppose there are $L$ gray levels and every gray level is equally likely. Then $p(z_i) = 1/L$. Therefore:

$$U = L \cdot (1/L)^2 = 1/L$$

This is the minimum uniformity value.

For example, if there are 8 equally likely gray levels: $p(z_i) = 1/8$, $U = 8 \cdot (1/8)^2 = 1/8$

- **High U:** probability is concentrated in a small number of gray levels.
- **Low U:** probability is distributed across many gray levels.

> → So uniformity is essentially measuring concentration.

---

### 5. Entropy

Entropy is:

$$H = -\sum p(z_i)\log_2 p(z_i)$$

Entropy measures the average information or uncertainty associated with the random variable.

To understand this formula, first understand the information contained in one outcome.

#### Information content of one outcome

The information associated with an outcome having probability $p$ is:

$$I(p) = -\log_2(p)$$

The rarer an event is, the more information its occurrence gives us.

**Examples:**

| p | I = −log₂(p) |
|---|---|
| 1/2 | 1 bit |
| 1/4 | 2 bits |
| 1/8 | 3 bits |
| 1/16 | 4 bits |

The reason is: $1/2 = 1/2^1$, $1/4 = 1/2^2$, $1/8 = 1/2^3$, $1/16 = 1/2^4$. Therefore $p = 1/2^k$ gives $I(p) = k$ bits.

#### Why does a bit correspond to dividing possibilities by two

A bit corresponds to a binary decision. A binary question has two possible answers: YES, NO. Therefore one question can distinguish between 2 possibilities.

- Two questions can distinguish between $2 \cdot 2 = 4$ possibilities
- Three questions: $2 \cdot 2 \cdot 2 = 8$ possibilities

In general: number of possibilities $= 2^n$, where $n$ is the number of binary questions/bits.

#### What if the probability is not a power of two?

The logarithm still works. For example, $p = 1/10$. Then:

$$I(p) = -\log_2(1/10) = \log_2(10) \approx 3.32 \text{ bits}$$

This means that a probability of 1/10 contains the same amount of information as approximately 3.32 binary decisions. The value does not have to be an integer because information is an average/ideal quantity.

> If the result is 3.32 bits, it does NOT mean you can literally ask 3.32 questions. The 3.32 bits is the ideal amount of binary information represented by one observation. Over many observations, an average of 3.32 bits per observation can be approached using efficient coding.

**Another example:** $p = 0.3$, $I(p) = -\log_2(0.3) \approx 1.737$ bits. A 0.3-probability event therefore carries about 1.737 bits of information.

The general relationship is:

$$I(p) = -\log_2(p) \qquad \text{or equivalently} \qquad I(p) = \log_2(1/p)$$

The second form makes the interpretation especially clear.

#### From information to entropy

Information tells us how much information ONE particular outcome carries: $I(p_i) = -\log_2(p_i)$

But a random variable has multiple possible outcomes. Some outcomes are common. Some outcomes are rare. Therefore we want the AVERAGE information. The average of a quantity is:

$$\text{average} = \sum \text{probability} \times \text{value}$$

Therefore:

$$H = \sum p_i\, I(p_i)$$

Substitute $I(p_i) = -\log_2(p_i)$ and we get:

$$H = \sum p_i\left(-\log_2 p_i\right) \quad\Rightarrow\quad H = -\sum p_i\log_2 p_i$$

> This is the entropy formula.

#### Example of entropy

Suppose a random variable has four outcomes:

| Outcome | p | Information |
|---|---|---|
| A | 1/2 | $-\log_2(1/2) = 1$ bit |
| B | 1/4 | $-\log_2(1/4) = 2$ bits |
| C | 1/8 | $-\log_2(1/8) = 3$ bits |
| D | 1/8 | $-\log_2(1/8) = 3$ bits |

First check that the probabilities add to 1: $1/2 + 1/4 + 1/8 + 1/8 = 1$

Now calculate the average information:

$$H = (1/2)(1) + (1/4)(2) + (1/8)(3) + (1/8)(3) = 0.5 + 0.5 + 0.375 + 0.375 = 1.75 \text{ bits}$$

Therefore $H = 1.75$ bits per observation. This means that although individual outcomes contain 1, 2, or 3 bits of information, the average information is 1.75 bits.

#### Entropy and a uniform distribution

Suppose there are $L$ equally likely outcomes. Then $p_i = 1/L$. Entropy becomes:

$$H = -\sum \frac1L\log_2\frac1L$$

There are $L$ identical terms:

$$H = -L \cdot \frac1L\log_2\frac1L = -\log_2\frac1L$$

Since $1/L = L^{-1}$, we get $H = \log_2(L)$.

Therefore the maximum entropy for $L$ equally likely outcomes is:

$$H_{\max} = \log_2(L)$$

**Example:**

| Equally likely outcomes | H |
|---|---|
| 2 | $\log_2(2) = 1$ bit |
| 4 | $\log_2(4) = 2$ bits |
| 8 | $\log_2(8) = 3$ bits |
| 10 | $\log_2(10) = 3.32$ bits |

> So entropy reaches its maximum when the probability is distributed uniformly across the possible outcomes.

---

### Entropy vs uniformity

- **Uniformity:** $U = \sum p_i^2$
- **Entropy:** $H = -\sum p_i\log_2 p_i$

They behave in opposite directions with respect to concentration.

| | U | H |
|---|---|---|
| If one gray level dominates | high | low |
| If probability is spread evenly across many gray levels | low | high |

For example, with two gray levels:

- **Case 1:** $p = [1, 0]$: $U = 1^2 + 0^2 = 1$, $H = 0$
- **Case 2:** $p = [1/2, 1/2]$: $U = (1/2)^2 + (1/2)^2 = 1/2$, $H = 1$ bit

> **Therefore:**
> - more concentration → higher uniformity, lower entropy
> - more spread → lower uniformity, higher entropy
