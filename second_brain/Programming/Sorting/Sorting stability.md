---
type: concept
subject: Sorting
---
# Sorting stability

Index: [[Programming/Sorting/index|Sorting]]

![[sorting_stability.png|560]]
*Figure: Sorting stability: a stable sort keeps records with equal keys in their input order (Bob before Dee, Ann before Cid); an unstable sort may swap them. This is what makes sorting by a secondary key first and then stably by the primary key work.*

## Key idea

### What is stability in sorting?

A sorting algorithm is said to be **stable** if elements with equal values appear in the same order in the output as they did in the input.

#### Example

Input: `[(3, 'a'), (1, 'b'), (3, 'c'), (2, 'd')]` sorted by the first element:

| Sort | Output |
|---|---|
| Stable | `[(1, 'b'), (2, 'd'), (3, 'a'), (3, 'c')]` |
| Unstable | `[(1, 'b'), (2, 'd'), (3, 'c'), (3, 'a')]` |

Here, the relative order of the two elements with value `3` is preserved in a stable sort.

### Why stability matters

1. **Maintaining extra information:** When elements carry additional information (like tuples), stability preserves the original order of duplicates.
2. **Multi-key sorting:** Stability is crucial when sorting by multiple keys sequentially (e.g., first by age, then by name).
3. **Consistency:** Stable sorting ensures predictable results for repeated values.

> **When stability doesn't matter:** If all elements are plain numbers and duplicates are indistinguishable, stability has no visible effect on the final sorted array.

### Common sorting algorithms and stability

| Algorithm                | Stable? |     |
| ------------------------ | ------- | --- |
| [[Bubble sort]]          | Yes     |     |
| [[Insertion sort]]       | Yes     |     |
| [[Merge sort]]           | Yes     |     |
| [[Count sort]]           | Yes     |     |
| [[Radix sort]]           | Yes     |     |
| [[Quick sort]] (typical) | No      |     |
| [[Heap sort]]            | No      |     |
| [[Selection sort]]       | No      |     |

### Notes

- Stability is often important in applications like databases, multi-field sorting, and maintaining input order when keys are equal.
- Some unstable algorithms can be made stable with modifications, but usually at extra space or performance cost.

> [!abstract] ⁂
> Stability only matters when elements carry more than the sort key — records, tuples, rows of a table. It is what makes sorting by several keys in turn work: sort by the secondary key first, then **stably** by the primary key, and ties in the primary key keep their secondary order. Python's `sorted()` and `list.sort()` are stable.
