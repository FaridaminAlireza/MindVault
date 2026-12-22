"""
CORRELATION, CONVOLUTION, AND THEIR FOURIER-DOMAIN THEOREMS
Based on Gonzalez & Woods - Digital Image Processing

1. CORRELATION

Basic idea:
Correlation measures 
how similar one function/image is to another
as one is shifted across it.

For a 1-D continuous signal:

(f ⋆ h)(x) = ∫ f(t) h(t + x) dt

For discrete signals:

(f ⋆ h)[n] = Σ f[k] h[k + n]

The important idea is:

Take a pattern h
      |
      v
Move it across f
      |
      v
At each position, calculate a similarity score

If the pattern matches the signal strongly at a particular
location, the correlation value is large.

2. CORRELATION IN IMAGE PROCESSING

Suppose we have an image: f(x,y)

and a small template/kernel: h(x,y)

Correlation slides h across the image and
calculates a similarity value at every position.

Conceptually:

Image
+-------------------------+
|                         |
|       +-------+         |
|       |   h   |         |
|       +-------+         |
|                         |
+-------------------------+

         |
         v

Calculate similarity

         |
         v

Correlation value

Then move the template to another location and repeat.

3. APPLICATION: TEMPLATE MATCHING

One of the main applications of correlation is template matching.
Suppose we want to find a particular object/pattern in an image.

Image:
+-------------------------+
|                         |
|       ^                 |
|                         |
|                 ^       |
|                         |
+-------------------------+


Template: ^

Correlation produces a large value 
where the image resembles the template 
most strongly.

Therefore:

large correlation
       |
       v
strong similarity
       |
       v
possible location of the template


Other applications include:
- Template matching
- Pattern recognition
- Object localization
- Similarity measurement
- Image registration
- Motion estimation


The central question in correlation is:
"Where does this pattern look most like the target?"


4. CORRELATION VS FILTERING

These operations can look mathematically similar, but their
interpretation is different.

Correlation asks:
"How similar is this part of the image to my template?"

Filtering asks:
"How should I modify or extract information from this
neighborhood?"


Examples:
Mean filter -> smooths the image
Gaussian filter -> smooths/reduces noise
Laplacian filter -> emphasizes rapid intensity changes
Sobel filter -> emphasizes edges
Template correlation -> finds where a particular pattern occurs

So correlation is especially associated with MATCHING,
while convolution is especially associated with FILTERING.

5. CONVOLUTION

Convolution is closely related to correlation.

For continuous 1-D signals:
(f * h)(x) = ∫ f(t) h(x - t) dt

For discrete signals:
(f * h)[n] = Σ f[k] h[n-k]


The important difference is:
Correlation: h[k + n]
Convolution: h[n - k]

The "-k" in convolution means 
that the kernel is effectively
FLIPPED before it is shifted 
across the signal.

6. "FLIP AND SLIDE"
This is the most useful mental model 
for convolution.

Suppose:


h = [1  2  3]


First flip it:


[1  2  3]

    |
    v

[3  2  1]


Then slide it across the signal.

At each position:


1. Multiply overlapping values
2. Add the products
3. Move the kernel
4. Repeat


Therefore:


CONVOLUTION:

    1. Flip the kernel
    2. Slide the kernel
    3. Multiply overlapping values
    4. Add them


Correlation:


    1. Keep the kernel orientation
    2. Slide the kernel
    3. Multiply overlapping values
    4. Add them


7. SIMPLE NUMERICAL DIFFERENCE

Suppose:


f = [1  2  3  4]

h = [1  2]


For convolution, flip h:


h = [1  2]

     |
     v

h_flipped = [2  1]


At one position:


[1  2]       image
[2  1]       flipped kernel

1*2 + 2*1
= 2 + 2
= 4


For correlation, do not flip h:


[1  2]       image
[1  2]       kernel

1*1 + 2*2
= 1 + 4
= 5


Therefore:


convolution -> 4

correlation -> 5


The operations can therefore produce different results.

8. WHY THE FLIP MATTERS

The fundamental mathematical difference is the reversal.

Convolution:


h[n-k]


Correlation:


h[n+k]


Therefore:


convolution
    =
correlation with a flipped kernel


If we define:


h_flipped(x,y) = h(-x,-y)


then:


f * h = f ⋆ h_flipped


So convolution and correlation are very closely related.

9. WHY CORRELATION AND CONVOLUTION SOMETIMES
   GIVE THE SAME RESULT

Many image-processing kernels are symmetric.

Example:


h = [1  2  1]


Flip it:


[1  2  1]


It does not change.

Therefore:


correlation = convolution


for this particular kernel.

A 2-D Gaussian kernel is also symmetric.

For example:


    1  2  1
h = 2  4  2
    1  2  1


Flipping it produces the same kernel.

Therefore correlation and convolution give the same numerical
result for this symmetric kernel.

This is why the distinction can sometimes seem unimportant
when working with common image filters.

But mathematically, the distinction is important.

10. APPLICATIONS OF CONVOLUTION

Convolution is fundamental to image filtering.

General form:


g(x,y) = f(x,y) * h(x,y)


where:


f = input image

h = filter/kernel

g = filtered image


A. SMOOTHING


image * averaging kernel
        |
        v
    smoother image


Example:


    1  1  1
h = 1/9 1  1  1
    1  1  1


This replaces a pixel approximately with the average of its
neighborhood.

B. GAUSSIAN FILTERING


image * Gaussian
        |
        v
    smoothed image
    reduced noise


C. EDGE DETECTION


image * Sobel-type kernel
        |
        v
    edge information


D. SHARPENING

High-pass/Laplacian-type kernels can emphasize rapid changes
and fine details.

Therefore convolution is used for:

- Smoothing
- Noise reduction
- Edge detection
- Sharpening
- Detail enhancement
- Other spatial filtering operations


11. CORRELATION VS CONVOLUTION: MAIN IDEA

Think of them this way:


CORRELATION

    "How similar are these two patterns?"

    Main idea:
        matching


CONVOLUTION

    "What does this filter do to the image?"

    Main idea:
        filtering


Mathematically:


Correlation:
    no kernel flip

Convolution:
    kernel flip


12. CONVOLUTION THEOREM

The convolution theorem connects spatial-domain convolution
with multiplication in the Fourier domain.

If:


f(x) <-> F(u)

h(x) <-> H(u)


then:


f * h <-> F(u) H(u)


In words:


Convolution in the spatial domain
        |
        v
Multiplication in the frequency domain


Therefore:


f * h
    |
    | Fourier transform
    v
F H


And:


F H
    |
    | inverse Fourier transform
    v
f * h


This is the CONVOLUTION THEOREM.

13. CORRELATION THEOREM

Correlation has a very similar Fourier-domain relationship.

If:


f(x) <-> F(u)

h(x) <-> H(u)


then:


f ⋆ h <-> F(u) H*(u)


where:


H*(u)


means the COMPLEX CONJUGATE of H(u).

Therefore:


Correlation in spatial domain
        |
        v
F(u) H*(u) in frequency domain


Compare:


CONVOLUTION:

    f * h  <->  F H

CORRELATION:

    f ⋆ h  <->  F H*


The complex conjugate is the key difference.

14. WHY DOES THE COMPLEX CONJUGATE APPEAR?

Suppose:


F(u) = |F(u)| exp(j phi_f)

H(u) = |H(u)| exp(j phi_h)


The complex conjugate of H is:


H*(u) = |H(u)| exp(-j phi_h)


Therefore:


F(u) H*(u)

= |F(u)| |H(u)|
  exp(j(phi_f - phi_h))


Notice the phase difference:


phi_f - phi_h


This is consistent with the idea of correlation:


correlation compares two signals/images.


The complex conjugate appears mathematically because correlation
contains a reversal/sign change that leads to conjugation in
the Fourier domain.

15. CONVOLUTION THEOREM VS CORRELATION THEOREM

The most important comparison:


Operation          Spatial domain      Frequency domain

Convolution        f * h               F H

Correlation        f ⋆ h               F H*


Or in the reverse direction:


F H
  |
  v
inverse FT
  |
  v
f * h


F H*
  |
  v
inverse FT
  |
  v
f ⋆ h


The difference is:


convolution -> multiply F and H

correlation -> multiply F and complex conjugate of H


16. WHY USE THE FOURIER DOMAIN?

Spatial convolution can require many multiplications and
additions, especially for large images and large kernels.

Instead, we can use:


Image
  |
  v
 FFT
  |
  v
  F

Kernel
  |
  v
 FFT
  |
  v
  H

Multiply:

  F H

  |
  v
inverse FFT
  |
  v
convolution result


So:


spatial convolution can be performed as

FFT -> multiplication -> inverse FFT


For correlation:


Image
  |
  v
 FFT
  |
  v
  F

Template
  |
  v
 FFT
  |
  v
  H

Multiply:

  F H*

  |
  v
inverse FFT
  |
  v
correlation result


This can be computationally advantageous for large
images/kernels.

17. CONNECTION WITH THE DFT

There is an important issue when using the DFT.

The DFT treats a finite sequence/image as PERIODIC.

Therefore:


DFT
  |
  v
multiplication
  |
  v
inverse DFT


naturally gives CIRCULAR convolution/correlation.

This can create unwanted wrap-around effects.

For example, something that leaves the right side of the image
can effectively reappear on the left because the DFT considers
the image periodic.

18. ZERO PADDING FOR LINEAR CONVOLUTION

To obtain linear convolution using the DFT, sufficient
zero-padding is needed.

For two 1-D sequences of lengths: M and N


use a DFT length satisfying: L >= M + N - 1


For a 2-D image of size: M x N


and a kernel of size: P x Q


the required padded size is at least:
(M + P - 1) x (N + Q - 1)

The purpose is to prevent the unwanted circular wrap-around
from contaminating the desired linear convolution result.


20. SIX KEY THINGS TO REMEMBER

21. CORRELATION
    Correlation measures similarity while shifting one function
    or template across another.

22. CONVOLUTION
    Convolution flips one function/kernel and then slides it
    across the other.

23. MAIN DIFFERENCE
    Correlation:
    h[n+k]

    Convolution:
    h[n-k]

24. MAIN APPLICATIONS

    Correlation:
    matching / localization

    Convolution:
    filtering / transformation of images

25. FOURIER THEOREMS

    Convolution:
    f * h  <->  F H
    

    Correlation:    
    f ⋆ h  <->  F H*
    
26. DFT WARNING

DFT-based multiplication gives circular convolution/correlation
because the DFT treats signals/images as periodic.

To obtain the desired linear result, use sufficient zero-padding.



"""