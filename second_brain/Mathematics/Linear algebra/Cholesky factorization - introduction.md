---
type: concept
level: 2-core
subject: Linear algebra
source: mathematical_concepts/linalg_cholesky_factorization.py
part_of: "[[Cholesky factorization]]"
tags: [math/linear-algebra, level/2-core]
---
# Cholesky factorization: introduction

Part 1 of [[Cholesky factorization]] · Map: [[Linear algebra (map)]]


## Introduction

**Cholesky factorization** (or Cholesky decomposition) is a way to write a real symmetric positive-definite matrix $A$ as

$$A = L L^T$$

where $L$ is a real lower-triangular matrix with positive diagonal entries. Equivalently one may use an upper-triangular factor $U$ and write $A = U^T U$; here I will use the lower-triangular $L$ convention.

Cholesky is a constructive and numerically stable method to solve linear systems, compute determinants, and perform other matrix computations for symmetric positive-definite matrices.

## Step-by-step constructive algorithm ($n \times n$ case)

Let $A = (a_{ij})$ be real, symmetric, and positive-definite. We compute $L = (\ell_{ij})$ lower-triangular ($\ell_{ij} = 0$ for $j>i$) by the following formulas, proceeding column by column (or row by row):

**For $k$ from 1 to $n$:**

1. Compute the diagonal entry
   $$\ell_{kk} = \sqrt{a_{kk} - \sum_{j=1}^{k-1} \ell_{kj}^2}$$
   (Note: the expression under the square root must be positive for positive-definite $A$.)
2. For each row $i = k+1, \dots, n$ compute the subdiagonal entries in column $k$:
   $$\ell_{ik} = \frac{a_{ik} - \sum_{j=1}^{k-1} \ell_{ij} \ell_{kj}}{\ell_{kk}}$$

All other $\ell_{ij}$ with $j>i$ remain zero; after finishing $k=n$ we have $L$.

### Comments on the formulas

- The formulas come from equating $A = L L^T$ and comparing entries.
- Entry $(i,k)$ of $L L^T$ is $\sum_{j=1}^{\min(i,k)} \ell_{ij} \ell_{kj}$;
- for $i=k$ that gives $a_{kk} = \sum_{j=1}^{k} \ell_{kj}^2$, hence $\ell_{kk}^2 = a_{kk} - \sum_{j=1}^{k-1} \ell_{kj}^2$.
- For $i>k$ the same comparison gives $a_{ik} = \sum_{j=1}^{k} \ell_{ij} \ell_{kj}$, which rearranges to the formula for $\ell_{ik}$.

## Concrete insightful example (3×3, classic)

Let

$$A = \begin{bmatrix} 4 & 12 & -16 \\ 12 & 37 & -43 \\ -16 & -43 & 98 \end{bmatrix}$$

$A$ is symmetric. We will compute $L$.

**$k = 1$:** $a_{11} = 4$, $\ \ell_{11} = \sqrt{4} = 2$.

For $i = 2,3$:

- $\ell_{21} = a_{21} / \ell_{11} = 12 / 2 = 6$.
- $\ell_{31} = a_{31} / \ell_{11} = (-16) / 2 = -8$.

So first column of $L$: $[2, 6, -8]^T$.

**$k = 2$:** Compute $\ell_{22}$ from

$$\ell_{22}^2 = a_{22} - \ell_{21}^2 = 37 - 6^2 = 37 - 36 = 1,$$

so $\ell_{22} = 1$ (we take positive root).

For $i = 3$:

$$\ell_{32} = \frac{a_{32} - \ell_{31} \ell_{21}}{\ell_{22}} = \frac{-43 - (-8)\cdot 6}{1} = (-43 + 48) = 5.$$

**$k = 3$:**

$$\ell_{33}^2 = a_{33} - (\ell_{31}^2 + \ell_{32}^2) = 98 - ((-8)^2 + 5^2) = 98 - (64 + 25) = 98 - 89 = 9,$$

so $\ell_{33} = 3$.

**Thus**

$$L = \begin{bmatrix} 2 & 0 & 0 \\ 6 & 1 & 0 \\ -8 & 5 & 3 \end{bmatrix}$$

Check quickly: $L L^T$ reproduces $A$.

Determinant of $A$ equals product of $\ell_{ii}^2 = 2^2 \cdot 1^2 \cdot 3^2 = 36$; indeed $\det(A)=36$.

[[Cholesky factorization - geometric interpretation]] →

## Topics

[[Determinant]] · [[LU and Cholesky decomposition]]
