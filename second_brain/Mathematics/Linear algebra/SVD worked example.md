---
type: concept
level: 3-advanced
subject: Linear algebra
source: mathematical_concepts/linalg_svd_decomposition_example.py
tags: [math/linear-algebra, level/3-advanced]
---
# SVD worked example

Map: [[Linear algebra (map)]] · Source: `mathematical_concepts/linalg_svd_decomposition_example.py`


*Example — k-rank SVD for Image Compression*

## Overview

- We show how to compress a grayscale image using a truncated (rank-$k$) SVD.
- The idea: compute $A = U \Sigma V^T$, keep only the largest $k$ singular values/vectors, form $A_k = U_k \Sigma_k V_k^T$. $A_k$ is the best rank-$k$ approximation to $A$ (Eckart–Young theorem).
- This reduces storage from $m \times n$ to $k(m + n + 1)$ numbers (approx), and often preserves perceptually important features.

## Example setup (small grayscale image)

- Suppose we have a small $6 \times 6$ grayscale image matrix $A$ (pixel intensities 0–255). For clarity we show a toy matrix:

$$A = \begin{bmatrix}
52 & 55 & 61 & 66 & 70 & 61 \\
63 & 59 & 55 & 90 & 109 & 85 \\
62 & 59 & 68 & 113 & 144 & 104 \\
63 & 58 & 71 & 122 & 154 & 106 \\
67 & 61 & 68 & 104 & 126 & 88 \\
68 & 65 & 60 & 70 & 77 & 68
\end{bmatrix}$$

- (This is small enough to think about but large enough to show low-rank structure.)

## Step 1 — Compute SVD of A

- Compute $A = U \Sigma V^T$.
  - $U$ is $6 \times 6$ orthogonal (columns = left singular vectors).
  - $\Sigma$ is $6 \times 6$ diagonal with singular values $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_6 \ge 0$.
  - $V$ is $6 \times 6$ orthogonal (columns = right singular vectors).
- In practice, use a numeric library (`numpy.linalg.svd`, LAPACK, MATLAB, etc.). Do not form $A^TA$ explicitly if precision matters.

## Step 2 — Inspect singular values

- Look at the diagonal of $\Sigma$: $\sigma_1, \sigma_2, \sigma_3, \dots$
- Often the first few $\sigma_i$ are large and the rest decay rapidly (image has redundancy).
- Example (schematic only): $\Sigma_{\text{diagonal}} \approx [400, 80, 20, 5, 1, 0.5]$
  - Here $\sigma_1$ is dominant; $\sigma_2$ still significant; remaining are small.

## Step 3 — Choose k

- Choose $k$ according to:
  - Desired compression ratio/storage budget; or
  - **Energy threshold:** keep the smallest $k$ such that
    $$\frac{\sigma_1^2 + \dots + \sigma_k^2}{\sigma_1^2 + \dots + \sigma_r^2} \ge \tau$$
    for some $\tau$ (e.g., $\tau = 0.90$ or $0.95$).
- **Example:** with the schematic singular values above,
  - $\sigma_1^2 = 160000$, $\sigma_2^2 = 6400$, $\sigma_3^2 = 400$, $\sigma_4^2 = 25$, ...
  - Total energy ≈ 167000. To capture 95% energy you might need $k = 2$ ($160000+6400 = 166400 \approx 99.6\%$).

## Step 4 — Form truncated matrices U_k, Σ_k, V_k

- $U_k$: first $k$ columns of $U$ (size $6 \times k$).
- $\Sigma_k$: top-left $k \times k$ block of $\Sigma$ (diagonal with $\sigma_1..\sigma_k$).
- $V_k$: first $k$ columns of $V$ (size $6 \times k$).
- Then $A_k = U_k \Sigma_k V_k^T$ (size $6 \times 6$), rank $\le k$.

## Step 5 — Reconstruct approximation A_k and visualize

- **For $k = 1$:** $A_1 = \sigma_1 u_1 v_1^T$ (outer product). This captures the dominant structure (global contrast, main gradient).
- **For $k = 2$:** $A_2 = \sigma_1 u_1 v_1^T + \sigma_2 u_2 v_2^T$. This adds finer structure/texture.
- Compare $A$ and $A_k$ visually: often $A_2$ or $A_5$ looks almost as good as $A$ for many natural images.

## Step 6 — Compute approximation error (quantitative)

- **Frobenius norm error:**
  $$\|A - A_k\|_F = \sqrt{\sigma_{k+1}^2 + \sigma_{k+2}^2 + \dots + \sigma_r^2}$$
  (this follows from orthogonality and Eckart–Young).
- **Relative error (energy retained):**
  $$\text{energy\_retained} = \frac{\sigma_1^2 + \dots + \sigma_k^2}{\sigma_1^2 + \dots + \sigma_r^2}.$$
- **Example** using schematic singular values and $k=2$:
  - residual_energy $= \sigma_3^2 + \sigma_4^2 + \dots \approx 400 + 25 + 1 + 0.25 = 426.25$
  - $\|A - A_2\|_F = \sqrt{426.25} \approx 20.64$
  - energy_retained $\approx (160000 + 6400) / 167000 \approx 0.996$

## Step 7 — Storage and compression ratio

- Store $A$ exactly: $m \times n$ numbers = 36 numbers (here).
- Store $A_k$ via SVD factors: $U_k$ ($6 \times k$), $\Sigma_k$ ($k$ numbers), $V_k$ ($6 \times k$) → total $\approx k(6+6) + k = k(12) + k$? More precisely: $(mk) + k + (nk) = k(m + n + 1)$.
  - For $m=n=6$ and $k=2$: storage $\approx 2(6+6+1) = 26$ numbers (vs 36 original) → ~28% reduction.
  - For large images ($m,n$ big) and small $k$, the savings are huge.

## Step 8 — Practical considerations for real images

- **Color images:** Apply SVD separately to each color channel (R, G, B) or convert to YCbCr and compress luminance more aggressively.
- **Quantization:** After forming $A_k$, you may quantize pixel values to integers 0–255.
- **Memory vs quality tradeoff:** Lower $k$ → higher compression, more blurring; higher $k$ → better fidelity, larger size.
- **Computing only top-$k$ singular values:** For large images, use truncated or randomized SVD algorithms to compute only the largest $k$ singular values/vectors efficiently.

## Pseudo-code (numpy-style)

```python
# A is an m x n float matrix (grayscale)
U, s, VT = svd(A, full_matrices=False)          # s is vector of singular values
k = choose_k_based_on_energy(s, tau=0.95)       # choose k
U_k = U[:, :k]                                  # m x k
S_k = diag(s[:k])                               # k x k
V_kT = VT[:k, :]                                # k x n
A_k = U_k @ S_k @ V_kT                          # reconstructed image
```

## Worked-small numeric intuition (rank-1)

- Let $u_1$ be the first left singular vector (column vector), $v_1$ the first right singular vector.
- $A_1 = \sigma_1 u_1 v_1^T$: each row of $A_1$ is a scalar multiple of $v_1^T$ (so rows are all linearly dependent).
- For an image, this means $A_1$ captures a single dominant pattern (e.g., a smooth gradient or average background).

## Visual intuition

- The right singular vectors $v_i$ (rows of $V^T$) capture horizontal patterns across columns.
- The left singular vectors $u_i$ capture vertical patterns across rows.
- Singular value $\sigma_i$ scales the contribution of pattern pair $(u_i, v_i)$.
- Truncation removes small-scale patterns/noise (those scaled by small $\sigma_i$).

## Closing notes

- Rank-$k$ SVD gives the best approximation in both spectral and Frobenius norms.
- Use energy thresholding (retain 90–99% energy) or eye-based tuning for images.
- For big images, use libraries that implement fast truncated SVD (randomized SVD, ARPACK-based methods).

## Topics

[[Gradient]] · [[Orthogonality]] · [[Singular value decomposition]] · [[Span and rank (topic)]]
