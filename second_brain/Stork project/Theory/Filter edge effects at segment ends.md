---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/3_convolution_and_lti.md
part_of: "[[Theory 03 - Convolution and LTI systems]]"
tags: [stork-project/theory, level/2-core]
---
# Filter edge effects at segment ends

From [[Theory 03 - Convolution and LTI systems]] (section: 7. Edges: what happens at the ends of a segment)

At $n < K$ or $n > N-1-K$ the window needs samples that don't exist. Options:
zero-padding (biases towards 0), mirroring, shrinking the window, or simply
dropping the first/last $K$ outputs (`mode="valid"`). In this project every
day is a separate segment (night gap), so edge effects occur **twice a day**:
worth knowing which option the code uses.

## Topics

[[Convolution]]
