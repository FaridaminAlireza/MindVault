import os,re,json,collections
V=os.environ.get("MINDVAULT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L1=set("""Binomial theorem|Polynomial division
Angular frequency|Circle terms|Tangent and secant lines|Introduction to integration|Integration rules|The number e|Linearity definition|Differentiability|Integrals as a word diagram|Power identity (code)|Famous inverse functions (code)|Projectile parabola in vertex form|Differentiation at a cusp|Trapezoidal rule|Law of natural growth
Polygon mesh basic definitions|Plane formula|Grids and voxels|Parametric and implicit views|Surface views|Piecewise representations|Derivative, gradient and tangent slope|Linear interpolation on a triangle|Bilinear interpolation
Electromagnetic spectrum|Grayscale conversion from RGB|Image formation model|Illumination and reflectance
Dot and cross products|The zero vector|Matrix transformations - basics|Matrices as transformations|Matrix transformation example|Scaling transformation|Determinant of a 2x2 matrix|Determinant of a 3x3 matrix|Linear systems of equations|Algebraic properties of matrix operations|Trace of a matrix|Solving linear equations (code)|Square matrices as transformations|Linear transformations - scaling and rotation|Determinant - geometric interpretation|Determinant of a triangular matrix
Probability definitions|Variance and standard deviation|Exploratory data analysis|Monte Carlo estimate of pi (code)|Correlation
How maths books are structured|How to read maths books (example)
Trigonometry terminology|Sine rule|Cosine rule|Principal angles|Sine and cosine waves|Trigonometric identities|Polar coordinates - introduction|Polar coordinates|Polar coordinates numerical example|Circumcircle rule|Incircle rule|Heron's formula|Arc length
List initialization|Slicing|Swapping|Substring check|Reverse dictionary|Reverse words|Lambda|Counter|Queue|Deque|CSV reader|Array vs list|Measure memory|Composition
Bubble sort|Insertion sort|Selection sort|Sorting stability|Sorting comparability|Linked list|Binary tree|Binary tree height|Binary sum|Binary multiply|Binary division|Binary subtract|Binary fraction|Counting 1 bits|Complexity notations|Prefix sum|Cumulative statistic|Counting with hash tables|Find duplicates|Range sum|Fibonacci|Binary search|Flatten list|Greedy approach|Network protocols|Inheritance|Dunder methods
Movement ecology vocabulary|Stork data units and scales|Signals and systems - main terms|The raw signal - positions over time|Signals as noise + truth|Why resample at all|Linear interpolation|Measuring movement from GPS fixes - step length, speed, bearing, turning angle, activity and behaviour state|Moving average (MA)|Median filter|Mean vs median on a spike (the worked example)|GPS outliers - the problem|Flag outliers instead of deleting|Theory 01 - Signals and variables|Theory 02 - Median filter and outliers|Theory 10 - Movement ecology context|Why angles are special (circular signals)|The setting - a system acting on a signal|Confusion matrix and per-class scores|Chance levels - why accuracy misleads|Daily rhythm question|Tools ecologists use (mostly R)|Where the stork results sit in the field|Real data have no labels - two substitutes|Convolution output length|Downsampling (decimation)|Harmonics|Accelerometer (ACC) data - the skipped sensor|Daily cycle - what it tells about behaviour|Haversine distance|Bearing (initial compass direction)""".replace("\n","|").split("|"))
L3=set("""Multivariate Taylor expansion of a C2 function|Second-order term of the multivariate Taylor expansion|Second derivative test - Hessian determinant and eigenvalues|Hessian as a quadratic form|Newton's method convergence|Picturing a 4D integral|Navier–Stokes equations
Least squares conformal maps (LSCM)|Discrete Laplacian on meshes|Second fundamental form - concepts and proof|Second fundamental form - logical order|Second fundamental form|Why the second fundamental form|Curvature tensor|Principal curvatures|Surface curvature|Tutte's embedding theorem|Mean value weights|Conformality of 3D triangle meshes|Conformal maps and the gradient in a triangle|Vertex clustering|NURBS|Implicit surface approximation|First fundamental form, covariance and anisotropy|Marching cubes lookup table
Homomorphic filtering - concept|Homomorphic filtering numerical example|Homomorphic filtering|How the logarithm helps in homomorphic filtering|Laplacian in the frequency domain (continuous)|Laplacian in the frequency domain (discrete)|Correlation theorem|Differentiation in the discrete Fourier transform|Butterworth filter ringing|Sampling the continuous Laplacian
SVD - explanation and examples|SVD - formula, proof and applications|SVD worked example|Singular value decomposition (SVD)|Singular values|Eigen-decomposition vs SVD|Principal component analysis (PCA)|Mahalanobis distance - introduction and properties|Mahalanobis distance in 2D with correlation|Mahalanobis distance|The expression (x−y)ᵀ Σ⁻¹ (x−y)|Inverse covariance and its eigenvectors|Cholesky factorization - geometric interpretation|Eigenvalues and the spectral theorem|2D Fourier transform|Multilinearity of the determinant|Symmetric matrices acting on vectors|SPD matrices and vectors
Support vector machines|Linear SVM derivation|Kernel functions|Kernels and quadratic forms|Kernels and the kernel trick|Kernels as linear transformations|RBF kernel
Gaussian integral|Normal distribution and the Gaussian integral derivation|Dummy variables in the Gaussian integral|Stirling's approximation|Variance, covariance and covariance functions
Recurrence relations|Median of sorted arrays|Largest rectangle in histogram|CPython interpreter|Functor|AST|Travelling salesman|A-star search|Dunder method examples|Abstract classes
Theory 01a - Proofs for note 1|Theory 02a - Proofs for note 2|Theory 03a - Proofs for note 3|Theory 04a - Proofs for note 4|Theory 05a - Proofs for note 5|Theory 06a - Proofs for note 6|Theory 07a - Proofs for note 7|Theory 08a - Proofs for note 8|Theory 09a - Proofs for note 9|Theory 11a - Proofs for note 11|Theory 12a - Proofs for note 12|Theory 06 - Spectral analysis|Theory 11 - Multi-agent interaction|Theory 12 - Social interaction and proximity|EM for a Gaussian mixture never decreases the likelihood|HMM forward algorithm (note 10)|Hidden Markov models (HMMs) - the standard method|Lomb–Scargle (irregular sampling)|Lomb–Scargle = least-squares sinusoid fit|Spectrum of a downsampled signal (aliasing formula)|The sampling itself has a spectrum (spectral window)|Moving-average frequency response (Dirichlet kernel)|Noise variance through an FIR filter|Noise reduction of smoothing filters (proof)|Savitzky–Golay is exact for polynomials of degree ≤ p|Savitzky–Golay coefficients for k = 2, p = 2|Truncated likelihood (why the rule-based foraging fit failed)|Truncated likelihood|Gamma MLE|Soft (posterior-weighted) per-state fits|Block bootstrap|Pseudo-replication - autocorrelation inflates the variance of a mean|Continuous-time movement models (worth knowing)|Pattern-oriented modelling (POM)|Share of time spent in long bouts (length-biased sampling)|Derivation - from impulse response to convolution|The convolution theorem|Convolution theorem - the link to frequencies|DFT inversion and Parseval|Median filter lemma - at most k outliers|A run of k+1 outliers survives the median filter|Equilibrium resource level with n foragers|Synchrony ratio is 1 under independence|Interaction model verification checks|ODD additions for the interaction model|Proximity is not interaction - null models|Time-shift null keeps each bird and breaks the timing|The null model - within-day rotation|Hard labels of a 1-D GMM are thresholds|Multi-step transitions (Chapman–Kolmogorov)|Spectral leakage""".replace("\n","|").split("|"))
LAB={1:"1-foundation",2:"2-core",3:"3-advanced"}
def level(title):
    if title.startswith("Prerequisites for proofs"): return 1
    return 1 if title in L1 else 3 if title in L3 else 2
res=collections.defaultdict(list); used=set()
for dp,_,fs in os.walk(f"{V}/second_brain"):
  for f in sorted(fs):
    if not f.endswith(".md"): continue
    p=os.path.join(dp,f); s=open(p).read()
    if not s.startswith("---"): continue
    fm=s.split("---")[1]; t=re.search(r"^type:\s*(\S+)",fm,re.M)
    if not t or t.group(1) not in ("concept","snippet","theory"): continue
    title=f[:-3]; lv=level(title); used.add(title)
    rel=os.path.relpath(p,f"{V}/second_brain")
    res[lv].append(rel)
    if os.environ.get("WRITE"):
      for q in (p, f"{V}/wiki_public/{rel}"):
        if not os.path.exists(q): continue
        x=open(q).read(); parts=x.split("---",2)
        fmq=re.sub(r"^level:.*\n","",parts[1],flags=re.M)
        fmq=re.sub(r"^(type:.*\n)",r"\1level: "+LAB[lv]+"\n",fmq,count=1,flags=re.M)
        fmq=re.sub(r",?\s*level/[0-9a-z-]+","",fmq)
        fmq=re.sub(r"^tags:\s*\[(.*)\]",lambda m:"tags: ["+", ".join([x for x in [m.group(1).strip(), "level/"+LAB[lv]] if x])+"]",fmq,count=1,flags=re.M)
        open(q,"w").write("---"+fmq+"---"+parts[2])
print({k:len(v) for k,v in res.items()})
print("unknown names in lists:", sorted((L1|L3)-used))
json.dump({LAB[k]:v for k,v in res.items()},open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"logs")+"/levels.json","w"),indent=1,ensure_ascii=False)
