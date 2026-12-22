---
type: concept
subject: Probability and statistics
---
# Probability definitions

Index: [[Mathematics/Probability and statistics/index|Probability and statistics]]

> [!abstract] ⁂
> The formal starting point of probability: a **sample space** $\Omega$ (all possible outcomes), **events** (subsets of $\Omega$), and a **probability function** $P$ that assigns each event a number in $[0, 1]$ with $P(\Omega) = 1$ and additivity for disjoint events. The note then builds product sample spaces for repeated independent experiments, with a biased-coin example.

> [!warning] ⁂ !
> Product of sample spaces: an outcome is an **element** of a sample space, so $\omega_1 \in \Omega_1$ (not $\omega_1 \subset \Omega_1$).

### Sample spaces:
Sample spaces are sets that contain all the possible outcomes of an experiment or random process we are analyzing.

If we consider the number of ways to arrange $n$ objects in order, we observe that:

When we add the $n$th object, it can be inserted into any of the $n$ positions in each of the permutations of the remaining $n - 1$ objects.

Therefore, the total number of possible permutations of $n$ distinct objects is:

$$n! = n \cdot (n - 1) \cdot (n - 2) \cdots 3 \cdot 2 \cdot 1$$

![[venn_events.png|440]]
*Figure: Events are subsets of the sample space Ω. Adding P(A) and P(B) counts the overlap A ∩ B twice, hence P(A ∪ B) = P(A) + P(B) − P(A ∩ B); for disjoint events the overlap is empty and probabilities simply add.*

## Key idea

### Events

Subsets of the sample space are called **events**. An event $A$ occurs if the outcome of the experiment is an element of the set $A$.

Consider the experiment of rolling a fair six-sided die. The sample space is:

$$\Omega = \{1, 2, 3, 4, 5, 6\}$$

- Let $E$ be the event that an **even number** is rolled:
  $$E = \{2, 4, 6\}$$

- Let $G$ be the event that the outcome is **greater than 3**:
  $$G = \{4, 5, 6\}$$

These events can be combined using standard set operations. For example, the intersection $E \cap G$ (i.e., even numbers greater than 3) is:

$$E \cap G = \{4, 6\}$$

**DeMorgan's laws:** For any two events A and B:
$$(A \cup B)^c = A^c \cap B^c  \text{  and  } (A \cap B)^c = A^c \cup B^c$$

### Probability Function $P$

A **probability function** $P$ on a finite or infinite sample space $\Omega$ assigns to each event $A \subseteq \Omega$ a number $P(A) \in [0, 1]$ such that:

1. $P(\Omega) = 1$

2. If $A_1, A_2, A_3, \dots$ are disjoint events (i.e., no two events share an outcome), then:
$$P(A_1 \cup A_2 \cup A_3 \cup \dots) = P(A_1) + P(A_2) + P(A_3) + \dots$$

The value $P(A)$ represents the **probability that event $A$ occurs**.

Example: The experiments with two outcomes failure and success have probability 1 - p and p to occur,
where p is a number between 0 and 1.

We can write A as a disjoint union:
$P(A) = P(A \cap B) + P(A \cap B^c)$

The probability of union: $P(A \cup B) = P(A) + P(B) - P (A \cap B)$ 
The probability of complement: $A \cup A^c = \Omega$,  $P(A^c) = 1 - P(A)$

#### Product of sample spaces

$$\Omega = \Omega_1 \times \Omega_2 \times \Omega_3 = \{(\omega_1, \omega_2, \omega_3): \omega_1 \subset \Omega_1, \omega_2 \subset \Omega_2, \omega_3 \subset \Omega_3\}$$

### General Probability Function for Independent Events

More generally, if the sample space $\Omega$ is the Cartesian product of $n$ independent sample spaces:

$$\Omega = \Omega_1 \times \Omega_2 \times \dots \times \Omega_n$$

Then the probability of an outcome $(\omega_1, \omega_2, \dots, \omega_n)$ is the product of the probabilities of each individual outcome:

$$P((\omega_1, \omega_2, \dots, \omega_n)) = p_1 \cdot p_2 \cdot \dots \cdot p_n$$

where each $\omega_i$ has probability $p_i$.

## Example

### Example: Tossing a Biased Coin Three Times

Suppose we repeat an experiment three times—flipping a biased coin—where the outcome of each flip is either 1 (heads/success) or 0 (tails/failure). Let the probability of heads be $p$, and tails be $1 - p$.

Now consider the event $A$: *"Exactly one of the three flips results in heads."*  
This event consists of the following outcomes:

$$A = \{(1, 0, 0), (0, 1, 0), (0, 0, 1)\}$$

The sample space is:

$$\Omega = \{0,1\} \times \{0,1\} \times \{0,1\}$$

Each outcome in $A$ has a probability of $p(1 - p)^2$, since one flip is a success (heads) and the other two are failures (tails).

There are 3 such outcomes in total, so the probability of event $A$ is:

$$P(A) = 3 \cdot p \cdot (1 - p)^2$$
