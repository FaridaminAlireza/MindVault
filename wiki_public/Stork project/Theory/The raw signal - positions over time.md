---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/1_signals_and_variables.md
part_of: "[[Theory 01 - Signals and variables]]"
tags: [stork-project/theory, level/1-foundation]
---
# The raw signal - positions over time

From [[Theory 01 - Signals and variables]] (section: 1. The raw signal: positions over time)

A GPS tag produces a sequence of **fixes** $(t_n, \varphi_{\text{lat},n}, \lambda_{\text{long},n})$:
time, latitude, longitude. As a signal:

$$
\mathbf{p}[n] = (\varphi_{\text{lat}}[n], \lambda_{\text{long}}[n]), \qquad n = 0, 1, \dots, N-1
$$

**Units: radians.** Inside every formula in these notes, $\varphi_{\text{lat}}$ and
$\lambda_{\text{long}}$ are in **radians**. Movebank stores degrees, so convert
before using them: $\text{rad} = \text{deg}\cdot\pi/180$ (e.g. 47.9° N → 0.836 rad,
9.6° E → 0.168 rad). Latitude is the angle at Earth's centre north of the
equator; longitude is the angle east of the Greenwich meridian.

![[fig1_lat_long_radians.png|511]]

*Figure 1-1. Latitude (left, side view) and longitude (right, view from above
the North Pole) as angles, with an example point near the study area.*

The distance and bearing formulas below are derived by turning each fix
into a 3D point on a sphere of radius $R$ (Earth's radius, ≈ 6371 km):
$\mathbf p = R\,(\cos\varphi_{\text{lat}}\cos\lambda_{\text{long}},\ \cos\varphi_{\text{lat}}\sin\lambda_{\text{long}},\ \sin\varphi_{\text{lat}}) = R\,\mathbf u$.

Drop the point straight down to the equator plane: its height is
$R\sin\varphi_{\text{lat}}$, its distance from the axis $R\cos\varphi_{\text{lat}}$, and that distance is
split into $x$ and $y$ by the longitude (step by step in [[Theory 01a - Proofs for note 1|1a Section 0]]).
$\mathbf u$ is the unit vector (length 1) pointing the same way as P.

![[fig1a_latlong_to_xyz.png|620]]

*Figure 1-2. From latitude and longitude to x, y, z on a sphere of radius R
(illustrative point 45° N, 60° E, so the angles are visible; with
R = 6371 km, p = (2252, 3901, 4505) km).*

The fixes data $(t_n, \varphi_{\text{lat},n}, \lambda_{\text{long},n})$ is treated as **discrete-time, vector-valued** signal. Ideally the sampling is
uniform, $t_n = t_0 + n\,\Delta t$, but in practice it is **irregular**:

In this study the sampling is mostly every 5 min, between 02:00 and 20:00 UTC,
with denser 1 Hz bursts, a sparser 20-min winter schedule for Ingo, missed fixes
and GPS noise. The full table of these irregularities (with sources), what
5 min, 20 min and 1 Hz mean, and charts of where data are present or missing,
are in `../DATA_AVAILABILITY.md`.

So the raw data is a **non-uniformly sampled signal with gaps**. Most
classical tools (convolution filters, FFT) assume uniform sampling; that is why
the pipeline first builds a regular 5-min grid ([[Theory 05 - Resampling, interpolation and aliasing|note 5]]).
