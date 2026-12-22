---
type: concept
subject: Image processing
---
# Sampling the continuous Laplacian

Index: [[Applied mathematics/Image processing/index|Image processing]]

*Using the continuous Laplacian model with a sampled image*

![[laplacian_stencil.png|560]]
*Figure: Sampling the continuous Laplacian ∂²f/∂x² + ∂²f/∂y² on a pixel grid with spacing 1: each second derivative becomes f(x+1) − 2f(x) + f(x−1), giving the 4-neighbour kernel (left). Adding the diagonal neighbours gives the 8-neighbour version (right). Both kernels sum to zero, so flat regions give 0.*

## Key idea

### Introduction

In digital image processing, an image is stored as a discrete array of pixels: $f[m,n]$. However, many theoretical results in image processing are developed by treating the image as a continuous function: $f(x,y)$. This is especially common when deriving differentiation and the Laplacian in the frequency domain.

For the continuous image:

$$\nabla^2 f(x,y) = \frac{\partial^2 f}{\partial x^2} + \frac{\partial^2 f}{\partial y^2}$$

The continuous Fourier-transform property gives:

$$\mathcal{F}\{\nabla^2 f(x,y)\} = -4\pi^2(u^2 + v^2)\,F(u,v)$$

Therefore, the frequency-domain Laplacian filter is:

$$H_L(u,v) = -4\pi^2(u^2 + v^2)$$

**The question is:** If the actual image is sampled and stored as pixels, how can we use this continuous formula?

**The answer** is that we evaluate the continuous frequency-domain formula at the discrete frequency locations provided by the DFT.

### 1. Start with the continuous image

Imagine that there is an underlying continuous image $f(x,y)$. This image exists conceptually at every position $(x,y)$. For example, we might have $f(x,y)$ = some continuous brightness distribution.

The continuous Laplacian is:

$$\nabla^2 f(x,y) = \frac{\partial^2 f}{\partial x^2} + \frac{\partial^2 f}{\partial y^2}$$

### 2. Sample the continuous image

A digital camera or scanner does not store every possible value of $f(x,y)$. Instead, it samples the image on a grid. If the sampling distances are $\Delta x$ and $\Delta y$, the samples are:

$$f[m,n] = f(m\Delta x, n\Delta y)$$

For example:

```
      x →
•     •     •     •
•     •     •     •
•     •     •     •
•     •     •     •
```

Each dot represents one pixel. The digital image is therefore $f[m,n]$ rather than the continuous function $f(x,y)$.

### 3. Take the DFT of the sampled image

We now take the 2-D DFT of the sampled image:

$$F[u,v] = \text{DFT}\{f[m,n]\}$$

The result is also discrete. Instead of having a continuous frequency plane with every possible $(u,v)$, we have a finite grid of frequency samples:

```
      v
      ↑
•  •  •  •  •
•  •  •  •  •
•  •  •  •  •
•  •  •  •  •
      → u
```

Each point corresponds to one DFT frequency.

### 4. The continuous formula still gives the filter

The continuous mathematical derivation gave us $H_L(u,v) = -4\pi^2(u^2 + v^2)$. This formula describes the frequency response of the continuous Laplacian. We can evaluate this formula at each of the discrete frequency locations produced by the DFT. In other words:

```
continuous frequency plane
         ↓
choose the DFT frequency points
         ↓
evaluate -4π²(u² + v²) at those points
         ↓
obtain a discrete filter H[u,v]
```

### 5. Frequency coordinates of the DFT

Suppose the image has $M$ rows and $N$ columns. The DFT gives discrete frequency indices. If the spatial sampling intervals are $\Delta x$ and $\Delta y$, the physical frequency coordinates are related to the DFT indices by:

$$u = \frac{k}{N\Delta x}, \qquad v = \frac{l}{M\Delta y}$$

where $k$ and $l$ are the corresponding frequency indices. After accounting for frequency wrapping or centering, these give positive and negative frequencies around the frequency origin.

For every frequency point, calculate $D^2 = u^2 + v^2$ and then:

$$H_L[u,v] = -4\pi^2D^2 \quad\text{or equivalently}\quad H_L[u,v] = -4\pi^2(u^2 + v^2)$$

### 6. Multiply the DFT by the filter

Once the filter has been evaluated at all the DFT frequency points, multiply it point-by-point with the image DFT:

$$G[u,v] = H_L[u,v]\,F[u,v]$$

Therefore:

$$G[u,v] = -4\pi^2(u^2 + v^2)\,F[u,v]$$

This is the sampled implementation of the continuous Laplacian relationship.

### 7. Take the inverse DFT

Finally, take the inverse DFT:

$$g[m,n] = \text{IDFT}\{G[u,v]\}$$

The result is a discrete image representing samples of the Laplacian, $g[m,n] \approx \nabla^2 f(x,y)$, at the image sampling locations.

### 9. What sampling is doing

It is important to understand what sampling changes and what it does not change. The continuous theory gives us $H_L(u,v) = -4\pi^2(u^2 + v^2)$.

Sampling does NOT mean that we have to replace this formula with a finite-difference formula. Instead, sampling means that we only have a finite set of image samples and therefore a finite set of DFT frequency samples. Conceptually:

```
CONTINUOUS FILTER
H_L(u,v) = -4π²(u² + v²)
         ↓
 evaluate only at
 DFT frequency points
         ↓
DISCRETE FILTER
H_L[u,v] = values of the continuous
           formula at those points
```

### 10. Why the book can use the continuous formula

This explains why a textbook can discuss a digital image while writing:

$$\mathcal{F}\{\nabla^2 f(x,y)\} = -4\pi^2(u^2 + v^2)\,F(u,v)$$

The book is using a continuous mathematical model to derive the frequency-domain behavior. The actual digital image is sampled. Then the DFT provides discrete frequency samples where the continuous frequency-domain expression can be evaluated. So there are two levels:

```
THEORETICAL LEVEL                      COMPUTATIONAL LEVEL

continuous image                       sampled image
      ↓                                      ↓
continuous Fourier transform           DFT
      ↓                                      ↓
continuous Laplacian formula           evaluate H_L(u,v) at DFT frequencies
                                             ↓
H_L(u,v) = -4π²(u² + v²)               multiply
                                             ↓
                                       inverse DFT
                                             ↓
                                       sampled result
```

### 11. Do not confuse this with the discrete Laplacian

There is another approach. Instead of starting from the continuous Laplacian and then sampling its frequency response, we can approximate the derivatives directly using neighboring pixels. For example, the standard 4-neighbor discrete Laplacian is:

$$\nabla^2 f[m,n] \approx f[m+1,n] + f[m-1,n] + f[m,n+1] + f[m,n-1] - 4f[m,n]$$

Its frequency-domain response is:

$$H_L[u,v] = -4\left[\sin^2(\pi u/M) + \sin^2(\pi v/N)\right]$$

This is a different mathematical model. Therefore:

| Model | Frequency response |
|---|---|
| Continuous model | $H_L(u,v) = -4\pi^2(u^2 + v^2)$ |
| Discrete finite-difference model | $H_L[u,v] = -4\left[\sin^2(\pi u/M) + \sin^2(\pi v/N)\right]$ |

Both are legitimate, but they come from different derivations.

### 12. Why they look similar at low frequencies

The connection between the two becomes clearer using $\sin(x) \approx x$ for small $x$. Therefore, at low frequencies:

$$\sin(\pi u/M) \approx \pi u/M, \qquad \sin(\pi v/N) \approx \pi v/N$$

So the discrete finite-difference response behaves approximately like a quadratic function of frequency, just as the continuous Laplacian does. This is why the continuous formula provides a useful description of the behavior of the discrete image-processing operation.

### 13. The main idea

The most important point is: A digital image can be treated as samples of an underlying continuous image.

The continuous model is used to derive the mathematical behavior:

$$\nabla^2 f \;\Leftrightarrow\; -4\pi^2(u^2 + v^2)F$$

The sampled image is then transformed using the DFT. The continuous frequency response is evaluated at the DFT's discrete frequency locations:

$$H[u,v] = -4\pi^2(u^2 + v^2)$$

and applied as $G[u,v] = H[u,v]F[u,v]$. Finally: $g[m,n] = \text{IDFT}\{G[u,v]\}$. Thus:

```
continuous theory
      ↓
sampling
      ↓
discrete image
      ↓
DFT
      ↓
evaluate continuous filter
      ↓
frequency-domain multiplication
      ↓
inverse DFT
      ↓
discrete output
```

This is how a continuous mathematical model can be used to process a sampled digital image.

## Example

### 8. Simple numerical example

Suppose one of the DFT frequency points corresponds to $u = 2$, $v = 3$. Then:

$$D^2 = u^2 + v^2 = 2^2 + 3^2 = 4 + 9 = 13$$

The continuous Laplacian filter evaluated at this frequency is:

$$H_L(u,v) = -4\pi^2(13) = -52\pi^2$$

Suppose the image DFT at this frequency is $F(u,v) = 10$. Then:

$$G(u,v) = H_L(u,v)\,F(u,v) = (-52\pi^2)(10) = -520\pi^2$$

The same calculation is performed at every DFT frequency point.
