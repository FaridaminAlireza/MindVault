---
type: project
subject: Projects
---
# ImageColorMorph

Index: [[Projects/index|Projects]] · Repository: [github.com/FaridaminAlireza/ImageColorMorph](https://github.com/FaridaminAlireza/ImageColorMorph)

A **C++20 / OpenCV** program that turns one image into a short video of smooth colour changes. It makes several transformed versions of the image (grey scale, higher contrast, painterly, …), then morphs from one version to the next *colour by colour*: the pixels of one named colour are swapped to the next version first, then the next colour, and so on, saving a frame every few tens of thousands of pixels. A second tool draws a histogram of the image's colours.

## Key idea

### Workflow

```
input image
  │ 1. transformations   (TransformerFactory → Transformer::transform)
  ▼
data/transformations/T_0_GrayScale.jpg, T_1_Contrast.jpg, …
  │ 2. colour morph between each pair of neighbouring images
  │      a. label every pixel with its nearest "known colour"
  │      b. keep the most frequent colours (top 30, each > 0.5 % of pixels)
  │      c. order those colours so that each is close to the previous one
  │      d. per colour: copy its pixels from the next image, write a frame every 60,000 pixels
  ▼
data/frames/_0.jpg, _1.jpg, …
  │ 3. video  (cv::VideoWriter, mp4v, 9 frames/s)
  ▼
data/video/<name>.mp4
```

### Colour buckets

Each pixel is assigned to the nearest of 25 named colours (black, white, red, … gold, silver), using the Euclidean distance in BGR space:

$$d(p, c) = \sqrt{(p_B - c_B)^2 + (p_G - c_G)^2 + (p_R - c_R)^2}$$

The frequencies of these labels form the colour histogram (`STATS` tool, `color_hist.hpp`), and the frequent ones become the buckets for the morph.

### Ordering the colours

The buckets are put in a "nearest neighbour" order: start at the first colour, then repeatedly go to the closest colour not yet used, using a distance matrix between all bucket colours. This is the greedy nearest-neighbour heuristic for a shortest path through all colours (compare [[Travelling salesman]]); it keeps consecutive steps of the video visually close.

### Transformations

| Transformer | What it does (OpenCV) |
|---|---|
| GrayScale | convert to grey (one channel; the saved JPEG is read back as 3 channels) |
| Contrast | doubles the contrast: $v' = 2(v - 128) + 128$, clipped to $[0, 255]$ |
| Complement | $255 - $ value per channel |
| ColorShift | shift the hue by 30 OpenCV units (hue runs 0–179, so 60°) |
| Painterly / Bilateral | edge-preserving smoothing (bilateral filter, diameter 15) |
| Edge / EdgeEnhancer | Canny edges, edge sharpening |
| Overlay | blend two images |
| Black / White | constant images (start or end of the video) |

The program in `src/color_morph.cpp` uses GrayScale, Contrast, Painterly, Bilateral, GrayScale, Black, in that order.

### Design

- **Factory pattern:** `TransformerFactory::create_transformer(type, image)` returns the right `Transformer` subclass.
- **Polymorphism:** every transformer implements `transform()` and `get_transformation_name()`.
- **Separating the library from the logic:** `ImageInterface` and `BGRInterface` wrap OpenCV's `Mat` and `Vec3b`, so the colour logic talks to small interfaces instead of OpenCV directly (dependency inversion / facade).

## Example

```bash
mkdir build && cd build && cmake .. && make
./STATS ../data/original/<image>.jpg         # histogram → data/stats/<image>.jpg
./COLOR_MORPH ../data/original/<image>.jpg   # transformations, frames, video
```

`COLOR_MORPH` shows each transformation in a window and waits for a key press before going on.

## Code

```
ImageColorMorph/
├── CMakeLists.txt               C++20, OpenCV, executables STATS and COLOR_MORPH
├── src/
│   ├── color_stat.cpp           main for STATS
│   └── color_morph.cpp          main for COLOR_MORPH
├── include/
│   ├── color.hpp                named colours, colour distance, closest colour
│   ├── color_hist.hpp           colour frequencies, top-k, histogram plot
│   ├── color_morph.hpp          ColorMorph: ordering, frames, video
│   ├── image_transformer.hpp    Transformer classes + TransformerFactory
│   ├── opencv_interface.hpp     ImageInterface, BGRInterface (OpenCV wrappers)
│   ├── util.hpp                 file helpers, video writer, Euclidean distance
│   └── opencv/                  OpenCV implementations of the transforms, frame labels
└── data/                        original images, transformations, stats
```

## Pitfalls

> [!warning] ⁂ !
> Points found while reading the code:
>
> 1. **Pixel type.** `create_frames` reshapes the images to one row per pixel and reads them with `at<Vec3f>`, but `imread` returns 8-bit images (`CV_8UC3`). Reading `Vec3f` (three 4-byte floats) from 8-bit data gives wrong values and reads past the row. Use `at<Vec3b>`, or convert with `convertTo(…, CV_32F)` first. Worth testing: if the video looks right, the reshape may be hiding this, but the types do not match.
> 2. **Frame condition.** `pixel_counter == (second_image.mat.total() - 1 || pixel_counter == 0)` compares the counter with a *boolean* (always 1), because of the brackets. The intent was probably `pixel_counter % 60000 == 0 || pixel_counter == total - 1`, so the last frame of each pair is written.
> 3. **Speed.** Every pixel is compared with all 25 colours, and each bucket loops over all pixels again: about $O(\text{pixels} \times \text{colours})$ per image pair, in a single thread. The README already names this. Labelling once per pair and storing the pixel indices per bucket, or a lookup table over quantised colours, would make it much faster.
> 4. **Colour space.** Distances are measured in BGR, which does not match how different colours *look*. CIE Lab with $\Delta E$ gives more natural buckets and orderings.
> 5. **Small things.** "Light Gray" and "Silver" have the same BGR value (192, 192, 192), so one of them never wins. `top_k` keeps up to 31 colours (`item_counter <= top_k`). `first_image_1D_transformed` is computed but not used. The project name in `CMakeLists.txt` is still `CSVProcessor`, and the README's list of transformations differs from the one the program uses.

## Related

- [[Spatial vs frequency-domain filtering]], [[Ideal, Butterworth and Gaussian filters]], [[Dynamic range compression]]
- [[Travelling salesman]] — the colour ordering is a nearest-neighbour tour
- Design patterns: factory, polymorphism ([[Inheritance]], [[Abstract classes]])
