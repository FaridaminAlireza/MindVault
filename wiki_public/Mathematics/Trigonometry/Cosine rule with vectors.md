---
type: concept
level: 2-core
subject: Trigonometry
source: mathematical_concepts/trig_cosine_formula_on_vectors.py
tags: [math/trigonometry, level/2-core]
---
# Cosine rule with vectors

Map: [[Trigonometry (map)]] · Source: `mathematical_concepts/trig_cosine_formula_on_vectors.py`


From the Law of Cosines, in any triangle with sides of lengths $a$, $b$, and $c$, and with angle $\theta$ between sides $a$ and $b$, the relationship is:

$$c^2 = a^2 + b^2 - 2ab\cos\theta$$

Now consider two vectors $A$ and $B$ drawn from the same origin. The angle between them is $\theta$, and the third side of the triangle formed by their tips is $A - B$.

The sides of the triangle have lengths:

- $|A|$ (length of vector $A$)
- $|B|$ (length of vector $B$)
- $|A - B|$ (distance between the tips of $A$ and $B$ (from $B$ to $A$))

Applying the Law of Cosines to this triangle gives:

$$|A - B|^2 = |A|^2 + |B|^2 - 2|A||B|\cos\theta$$
