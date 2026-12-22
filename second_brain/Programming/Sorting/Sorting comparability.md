---
type: concept
level: 1-foundation
subject: Sorting
source: programming_cookbook/sort/comprability.txt
tags: [programming/sort, level/1-foundation]
---
# Sorting comparability

Map: [[Sorting (map)]] · Source: `programming_cookbook/sort/comprability.txt`

> [!warning] Check *(added)*
> A lower bound is written $\Omega(n \log n)$: any comparison sort needs at least about $n \log_2 n$ comparisons in the worst case, because it must distinguish $n!$ possible orders and each comparison has only two outcomes ($\log_2 n! = \Theta(n \log n)$).

*Comparability in sorting algorithms*

A sorting algorithm is called **comparison-based** if it determines the order of elements solely by comparing them (e.g., using `<`, `>`, or `==`). These algorithms make decisions based on pairwise comparisons between elements.

## Comparison-based vs non-comparison-based

| | Comparison-based | Non-comparison-based |
|---|---|---|
| How they work | These rely on element-to-element comparison. | These use numerical properties, hashing, or digit/character positions rather than direct comparisons. |
| Algorithms | [[Bubble sort]], [[Insertion sort]], [[Selection sort]], [[Merge sort]], [[Quick sort]], [[Heap sort]], Shell sort | [[Count sort|Counting sort]], [[Radix sort]], Bucket sort |
| Time complexity | Lower bound: $O(n \log n)$ for comparison-based sorting. | Can achieve $O(n)$ time complexity under certain constraints. |
| Requirements | Works on any data type that supports comparison operators. | Require that input data has a limited range or numeric structure (e.g., integers, digits, fixed-length strings). |

## Topics

[[Algorithm complexity]] · [[Hash tables]] · [[Sorting algorithms]] · [[Trees]]
