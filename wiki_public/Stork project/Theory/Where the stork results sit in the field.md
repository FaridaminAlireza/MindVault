---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/10_movement_ecology_context.md
part_of: "[[Theory 10 - Movement ecology context]]"
tags: [stork-project/theory, level/1-foundation]
---
# Where the stork results sit in the field

From [[Theory 10 - Movement ecology context]] (section: 6. Where your results sit)

- **Known in the field:** sampling interval affects step-length and
  turning-angle distributions and HMM results; coarse sampling underestimates
  distance travelled. Key references: Postlethwaite & Dennis (2013, *PLOS ONE*;
  5-min tracks sub-sampled to 10–60 min, an almost identical design), the 2025
  caribou GPS video-collar validation (*Movement Ecology*; 20/60/120 min vs
  observed behaviour), Schlägel & Lewis (2016) and McClintock et al. (2014).
  Full list and comparison: `../RELATED_WORK.md`.
- **What your project adds** (in its own small way): a clean, reproducible
  comparison with **known truth** showing that the **direction of the
  time-budget bias depends on the method** (speed thresholds under-count
  travel; unadapted thresholds and refitted mixtures over-count it), and
  that the size of the effect depends on the **bout-length distribution**
  (heavy-tailed real travel vs memoryless simulated travel).
- **Practical message for study design:** match the GPS interval to the
  behaviour's bout length (≥ ~2 fixes per bout), and report interval + method
  with every time budget.

## Topics

[[Hidden Markov models]] · [[Mixture models and EM]] · [[Sampling interval]]
