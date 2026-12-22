---
type: topic
subject: Stork project theory
source: animal_tracking/docs/theory/1_signals_and_variables.md
tags: [stork-project/theory, hub]
---
# Theory 01 - Signals and variables

Project: [[White stork GPS project]] · Original: `animal_tracking/docs/theory/1_signals_and_variables.md` · Proofs: [[Theory 01a - Proofs for note 1]]

**1 · What is the signal?**

## Sections

- [[The raw signal - positions over time]]
- [[Measuring movement from GPS fixes - step length, speed, bearing, turning angle, activity and behaviour state]]
- [[Why angles are special (circular signals)]]
- [[Signals as noise + truth]]
- [[Stork data units and scales]]

## Interview questions

- What is your signal, and why is it irregularly sampled?
- Why haversine and not Euclidean distance on lat/lon?
- Why is the turning angle undefined below 50 m?
- Why can't you average turning angles?
- What does the ~3 m mode in step lengths represent?

## Topics

[[Angles and bearings]] · [[Circular statistics]] · [[Distance on a sphere]]

## See also (other sources)

- [[Principal curvatures]]
