---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/2a_proofs_median_filter.md
part_of: "[[Theory 02a - Proofs for note 2]]"
tags: [stork-project/theory, level/2-core]
---
# Numbers in the speed and excursion rules

From [[Theory 02a - Proofs for note 2]] (section: 9. Numbers in the speed / excursion rules)

- 5 km in 5 min: $5000 / 300 = 16.7$ m/s < 30 m/s → the speed rule **misses**
  it; Section 8.3 (with $D = 5$ km, neighbours close) → the median rule **catches** it.
- 20 km in 5 min: $20000 / 300 = 66.7$ m/s > 30 m/s → speed rule catches it
  (jump away **and** back); median rule catches it too.
- Excursion of 3 bad fixes: Section 3 → median misses; excursion rule (jump away
  > 30 m/s, return within 30 min to < 1/3 of the jump) catches it.

| Case | Median rule | Excursion rule | Proof |
|---|---|---|---|
| single 5 km spike | ✅ | ❌ | Section 8.3, Section 9 |
| single 20 km spike | ✅ | ✅ | Section 8.3, Section 9 |
| 3 consecutive bad fixes | ❌ | ✅ | Section 3 |
| straight fast flight | not flagged | not flagged | Section 8.1 |
| 90° turn | not flagged | not flagged | Section 8.2 |
| 180° turn, steps > 1 km | **flagged (false positive)** | not flagged | Section 8.4 |
