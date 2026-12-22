---
type: map
tags: [map, review]
---
# Repetition review

Notes that repeat each other, fully or partly. **Nothing has been removed** — this page only lists candidates so you can decide. Each overlap was measured by comparing the notes' own text (the *(added)* boxes were ignored), then read by hand.

**Legend:** 🔴 identical — safe to delete one · 🟠 large shared text — merge into one note · 🟡 same topic explained again in different words — consider merging or cross-linking · 🟢 overlap by design — keep · ⚪ empty note

## 🔴 Identical

| Keep | Duplicate (can be removed) | Shared text |
|---|---|---|
| [[Arc length in polar coordinates - parametric vs Cartesian]] | [[Parametric vs Cartesian arc length]] | 100 % — same text from two source files |

## 🟠 Large shared text — merge candidates

| Note A | Note B | Shared text (A / B) | Suggestion |
|---|---|---|---|
| [[General integration rules and proofs]] | [[Introduction to integration]] | 36 % / 40 % | Same rules and proofs (constant, power, $1/x$, sum, constant multiple). Keep one rule list; keep the introduction's motivation. |
| [[Row operations and the determinant]] | [[Multilinearity of the determinant]] | 27 % / 20 % | Both prove how row operations change the determinant. One note "Determinant: row operations and multilinearity". |
| [[Separable integration rule]] | [[Fubini for separable functions]] | 19 % / 25 % | Same result $\iint f(x)g(y) = \int f \cdot \int g$. Merge. |
| [[Second fundamental form - logical order]] | [[Second fundamental form - concepts and proof]] | 20 % of the shorter | The "logical order" note is a summary of the longer one. Keep it as a short recap section, or drop it. |
| [[Why angles are special (circular signals)]] | [[Circular mean and mean resultant length]] | 19 % of the shorter | Stork notes (copies of `docs/theory`) — change only in `docs/theory`. |
| [[Index sort]] | [[Count sort]] | — | The index sort steps *are* counting sort. Merge into Count sort. |

## 🟡 Same topic in several notes (different words)

These explain one idea more than once. Usually one becomes the main note and the others become sections or examples in it.

| Topic | Notes |
|---|---|
| Numerical integration | [[Trapezoidal rule]] (also contains Simpson's rule and its proof) · [[Numerical integration and Simpson's rule]] · [[Deriving Simpson's rule]] |
| Integration rules | [[General integration rules and proofs]] · [[Introduction to integration]] · [[Integration rule proof (extra)]] |
| Curvature of a curve | [[Curvature of a curve - definition]] · [[Curvature examples]] · [[Curvature and arc-length parameterization]] · [[Curvature derivation]] · [[Proof that x''(s) = κ(s) n(s)]] |
| Second fundamental form & surface curvature | [[Second fundamental form - concepts and proof]] · [[Second fundamental form - logical order]] · [[Why the second fundamental form]] · [[Surface curvature]] · [[Principal curvatures]] · [[Curvature tensor]] |
| Determinant of a triangular matrix | [[Determinant of a triangular matrix]] · [[Triangular determinant - second proof example]] · [[Determinant as product of pivots]] |
| SVD | [[SVD - explanation and examples]] · [[SVD - formula, proof and applications]] · [[SVD worked example]] · [[Singular values]] · [[Eigen-decomposition vs SVD]] |
| Mahalanobis distance | [[Mahalanobis distance - introduction and properties]] · [[The expression (x−y)ᵀ Σ⁻¹ (x−y)]] (13 % shared) · [[Mahalanobis distance in 2D with correlation]] |
| Cholesky | [[Cholesky factorization - introduction]] · [[Cholesky factorization - geometric interpretation]] |
| Matrix transformations | [[Matrix transformations - basics]] · [[Square matrices as transformations]] · [[Matrix transformation example]] · [[Scaling transformation]] |
| Half-edge mesh structure | [[Half-edge data structure - concept]] · [[Half-edge structure]] · [[Half-edge example]] |
| Gradient and level sets | [[Gradient, tangent directions and the zero dot product]] · [[Derivative, gradient and tangent slope]] · [[Gradient and the dot product]] |
| Gradient of a linear function on a triangle | [[Gradient in a triangle]] · [[Barycentric linear interpolation on a triangle]] · Part II of [[Conformal maps and the gradient in a triangle]] |
| Conformal maps | [[Cauchy–Riemann equations]] · [[Conformality condition]] · [[Jacobian and conformal maps]] · Part I of [[Conformal maps and the gradient in a triangle]] |
| Homomorphic filtering | [[Homomorphic filtering - concept]] · [[Homomorphic filtering numerical example]] · [[How the logarithm helps in homomorphic filtering]] |
| Lowpass filters | [[Butterworth and Gaussian lowpass filters]] · [[Butterworth filter ringing]] |
| Lagrange interpolation | [[Lagrange interpolation]] · [[Lagrange interpolation (calculus notes)]] (12 % shared, shorter version) |
| Hessian | [[Hessian and Jacobian]] · [[Hessian as a quadratic form]] |
| Normal distribution | [[Normal distribution]] · [[Normal distribution (notebook)]] · [[Normal distribution and the Gaussian integral derivation]] |
| Higher-dimensional integrals | [[Geometric meaning of 2D, 3D and 4D integrals]] · [[Picturing a 4D integral]] · [[2D integral numerical example]] · [[4D integral numerical example]] |
| Arc length | [[Arc length of a parametric curve]] · [[Arc length in trigonometry and polar coordinates]] · the two identical notes above |
| DFS | [[Depth-first search]] · [[DFS (recursion)]] (both give recursive DFS code) |
| Memoized Fibonacci | [[Fibonacci]] · the Fibonacci example in [[Top-down vs bottom-up]] (15 % shared) |

## 🟢 Overlap by design — keep

- **Stork theory notes.** Many come in pairs, a main note and its proof note (e.g. [[Correlated random walk]] and [[Correlated random walk (CRW) for movement]], [[Cohen's kappa]] and [[Agreement between methods - Cohen's kappa]], [[Stationary distribution]] and [[Stationary distribution (long-run time budget)]], [[Bout lengths are geometric]] and [[Bout lengths are geometric (memoryless)]], [[Truncated likelihood]], [[The convolution theorem]], [[Giving-up rule]], [[Noise reduction, quantified]]). They are copies of `animal_tracking/docs/theory`; any merge belongs there, not here.
- Greedy vs DP versions of one problem: [[Min coin change]] / [[Min coin change (dynamic programming)]], [[Knapsack]] / [[Fractional knapsack]] — they contrast two methods.
- [[Laplacian in the frequency domain (continuous)]] / [[Laplacian in the frequency domain (discrete)]] — same structure, but continuous vs discrete (11–22 % shared wording).
- The Fourier transform property notes (rotation, scaling, translation, symmetry, periodicity, separability, negative frequencies) — one property each, under 8 % shared.

## ⚪ Empty notes

| Note | Why |
|---|---|
| [[Rotation formula (code)]] | Source file `trig_rotation_formula.py` is empty. Only the added overview has content. Fill or delete. |
| [[Integration by substitution (code)]] | Source file `calc_integration_substituion_rule.py` is empty. Worked examples are in [[Integration by substitution examples]]. |
