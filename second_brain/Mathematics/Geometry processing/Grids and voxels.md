---
type: concept
level: 1-foundation
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_grid_and_voxel.py
tags: [math/geometry-processing, level/1-foundation]
---
# Grids and voxels

Map: [[Geometry processing (map)]] · Source: `mathematical_concepts/polygon_mesh_processing_grid_and_voxel.py`


*Grid and voxels in mesh processing*

## 1. What is a grid?

A grid is a regular arrangement of points in space. In 2D, we usually have a rectangular grid:

```
(0,2) ---- (1,2) ---- (2,2)
  |          |          |
  |          |          |
(0,1) ---- (1,1) ---- (2,1)
  |          |          |
  |          |          |
(0,0) ---- (1,0) ---- (2,0)
```

The grid divides space into regular cells. In 2D, these cells are usually squares or rectangles. In 3D, the equivalent structure is a 3D grid. Its cells are usually cubes.

> **The important idea is:** Grid = regular discretization of space. Instead of representing every possible point in continuous space, we divide space into discrete locations or cells.

## 2. Grid coordinates

Suppose a 3D grid has spacing $h_x, h_y, h_z$ along the x, y, and z directions. A grid point can be written as $P(i,j,k)$ with physical coordinates

$$x = x_0 + i\,h_x, \qquad y = y_0 + j\,h_y, \qquad z = z_0 + k\,h_z$$

where $i$ = grid index in x, $j$ = grid index in y, $k$ = grid index in z. For a uniform grid, $h_x = h_y = h_z = h$ and therefore $x = x_0 + ih$, $y = y_0 + jh$, $z = z_0 + kh$.

## 3. What is a voxel?

A voxel is the 3D equivalent of a pixel.

| | | |
|---|---|---|
| Pixel | 2D image element | square region |
| Voxel | 3D volume element | cubic region |

A voxel represents a small volume of 3D space. Imagine dividing a 3D object into many tiny cubes. Each cube is a voxel.

## 4. Voxel coordinates

Suppose the voxel grid has spacing $h_x, h_y, h_z$. A voxel indexed by $(i,j,k)$ occupies approximately

$$[x_0 + ih_x,\ x_0 + (i+1)h_x] \times [y_0 + jh_y,\ y_0 + (j+1)h_y] \times [z_0 + kh_z,\ z_0 + (k+1)h_z]$$

So the voxel has dimensions $h_x \times h_y \times h_z$ and its volume is $V = h_xh_yh_z$. For a cubic voxel, $h_x = h_y = h_z = h$, so $V = h^3$.

---

## 5. Grid points vs grid cells

This distinction is important. A grid point is a location: $(x_i, y_j, z_k)$. A voxel is the region between neighboring grid points. For example, in 1D:

```
x0 ---- x1 ---- x2 ---- x3
```

The intervals are $[x_0,x_1]$, $[x_1,x_2]$, $[x_2,x_3]$. The same idea extends to 3D. Eight neighboring grid points define one voxel. Therefore:

- grid points → locations
- voxels → spatial regions

---

## 6. Why are voxels useful in mesh processing?

A mesh represents geometry using vertices, edges, and faces:

```
vertices
   ↓
 edges
   ↓
triangles
   ↓
surface
```

A voxel grid provides another way to represent the geometry. Instead of explicitly storing the surface everywhere, we ask: *Which voxels contain the object?* For example:

```
empty  empty  empty
empty  filled filled
empty  filled filled
```

In 3D, this becomes a collection of occupied and empty cubes.

---

## 7. Voxelization

Converting a mesh into a voxel representation is called **voxelization**. Suppose we have a triangle mesh. We construct a 3D grid around it. Then, for every voxel, we determine whether the voxel is empty, or occupied, or sometimes intersected by the surface. The result is a voxelized representation of the mesh.

## 8. Inside, outside, and surface voxels

A useful classification is: inside voxel, outside voxel, surface voxel. For example:

```
outside outside outside
outside surface surface
outside inside  inside
```

The exact classification depends on the voxelization method. For closed meshes, we can also determine whether a point is inside or outside using a point-in-mesh test.

## 9. Voxel center

The center of voxel $(i,j,k)$ is

$$x_c = x_0 + (i + \tfrac12)h_x, \qquad y_c = y_0 + (j + \tfrac12)h_y, \qquad z_c = z_0 + (k + \tfrac12)h_z$$

For cubic voxels, replace $h_x, h_y, h_z$ by $h$. The center is often used to test whether the voxel represents inside or outside space.

## 10. Mapping a point to a voxel

Suppose we have a 3D point $p = (x,y,z)$. We want to find which voxel contains it. For a uniform grid:

$$i = \left\lfloor\frac{x - x_0}{h_x}\right\rfloor, \qquad j = \left\lfloor\frac{y - y_0}{h_y}\right\rfloor, \qquad k = \left\lfloor\frac{z - z_0}{h_z}\right\rfloor$$

These three integers give the voxel index: voxel = $(i,j,k)$.

> This formula is extremely important. It converts continuous coordinates $(x,y,z)$ into discrete grid coordinates $(i,j,k)$.

## 11. Example of point-to-voxel mapping

Suppose $x_0 = y_0 = z_0 = 0$ and $h = 1$. Consider the point $p = (2.3, 1.7, 4.2)$. Then:

$$i = \lfloor2.3\rfloor = 2, \qquad j = \lfloor1.7\rfloor = 1, \qquad k = \lfloor4.2\rfloor = 4$$

Therefore the point belongs to voxel $(2,1,4)$. The voxel occupies x: [2,3], y: [1,2], z: [4,5].

## 12. Mapping a voxel back to space

Given voxel indices $(i,j,k)$ we can recover its spatial bounds. The lower corner is

$$p_{\min} = (x_0 + ih_x,\ y_0 + jh_y,\ z_0 + kh_z)$$

The upper corner is

$$p_{\max} = (x_0 + (i+1)h_x,\ y_0 + (j+1)h_y,\ z_0 + (k+1)h_z)$$

Therefore a voxel is essentially an axis-aligned box.

## 13. Grid resolution

The resolution determines how small the voxels are. Suppose an object occupies a region $L_x \times L_y \times L_z$ and the voxel size is $h$. Then approximately

$$N_x = L_x/h, \qquad N_y = L_y/h, \qquad N_z = L_z/h$$

voxels are required in each direction. The total number is approximately

$$N = N_xN_yN_z \approx \frac{L_xL_yL_z}{h^3}$$

This has an important consequence. If we make $h$ smaller, the number of voxels increases rapidly. For example, reducing $h$ by 2 ($h \to h/2$) makes the number of voxels $2^3 = 8$ times larger in 3D.

---

## 14. Why resolution matters

| Large voxels | Small voxels |
|---|---|
| low memory | high memory |
| fast processing | slower processing |
| low geometric detail | high geometric detail |

Therefore voxel resolution is a trade-off between accuracy and computational cost.

---

## 15. Mesh vertices and voxel grids

Suppose a mesh contains vertices $v_1, v_2, \dots, v_n$. Each vertex can be mapped to a voxel. For vertex $v = (x,y,z)$ we calculate

$$i = \lfloor(x-x_0)/h_x\rfloor, \qquad j = \lfloor(y-y_0)/h_y\rfloor, \qquad k = \lfloor(z-z_0)/h_z\rfloor$$

Now we know which voxel contains the vertex. This is useful for spatial organization.

## 16. Spatial hashing / voxel indexing

Suppose a mesh has thousands or millions of triangles. Testing every triangle against every other triangle is expensive. A grid can divide space into regions. Each triangle is assigned to the voxels it overlaps. Then when processing one triangle, we only examine nearby voxels. Conceptually:

```
entire mesh
     ↓
divide space
     ↓
grid / voxels
     ↓
find nearby geometry
     ↓
perform local operations
```

This is called **spatial partitioning**.

---

## 17. Why this helps mesh processing

```
Without a spatial structure:      With a voxel grid:

triangle A                        triangle A
   ↓                                 ↓
check against                     find its voxels
every triangle                       ↓
                                  find geometry
                                  in nearby voxels
                                     ↓
                                  test only candidates
```

Without a spatial structure this can become very expensive. The grid therefore helps with spatial queries.

---

## 18. Distance from a point to a grid

A voxel grid can also be used to approximate distance fields. Suppose we define a function $d(x,y,z)$ representing distance to a surface. For each voxel center, we can store the distance to the mesh. For example:

```
voxel center
     ↓
closest point on surface
     ↓
distance
```

The result is a discrete distance field.

## 19. Signed distance field

A particularly useful representation is the signed distance field. Define:

- $d(p) > 0$ outside the object,
- $d(p) < 0$ inside the object,
- $d(p) = 0$ on the surface.

Therefore the zero level set $d(p) = 0$ represents the surface. This connects voxel grids with implicit surface representations.

## 20. Surface reconstruction

Voxel grids can also be used to reconstruct surfaces. A common idea is:

```
mesh
  ↓
voxel grid
  ↓
scalar values
  ↓
extract surface
  ↓
mesh
```

One well-known algorithm is **Marching Cubes**. It examines each voxel and determines how the surface passes through it. The resulting triangles approximate the original surface.

## 21. Scalar fields on a grid

A voxel does not necessarily only contain "inside" or "outside". We can store a numerical value $f(i,j,k)$. For example: density, temperature, distance, probability, material value, signed distance. Then the grid represents a discrete 3D scalar field. For example:

$$f(i,j,k) = \text{distance from voxel center to the surface}$$

## 22. Interpolation inside a voxel

Sometimes we know values only at grid points but want the value at an arbitrary point. Then interpolation is used. In 3D, the standard method is **trilinear interpolation**. A voxel has eight corners. We know $f_{000}, f_{100}, f_{010}, f_{110}, f_{001}, f_{101}, f_{011}, f_{111}$. We want $f(x,y,z)$ inside the voxel. First normalize the coordinates:

$$u = (x-x_0)/h_x, \qquad v = (y-y_0)/h_y, \qquad w = (z-z_0)/h_z$$

where $0 \le u,v,w \le 1$.

## 23. Trilinear interpolation formula

The interpolated value is

$$\begin{aligned}
f(u,v,w) = {} & (1-u)(1-v)(1-w)f_{000} + u(1-v)(1-w)f_{100} \\
& + (1-u)v(1-w)f_{010} + uv(1-w)f_{110} \\
& + (1-u)(1-v)w\,f_{001} + u(1-v)w\,f_{101} \\
& + (1-u)vw\,f_{011} + uvw\,f_{111}
\end{aligned}$$

The eight terms correspond to the eight voxel corners. This is very important in geometry processing because scalar values stored on a grid can be evaluated continuously inside the voxel.

## 24. Gradient on a voxel grid

If a scalar field is stored on a grid, we can approximate its gradient. The gradient is

$$\nabla f = \left(\frac{\partial f}{\partial x}, \frac{\partial f}{\partial y}, \frac{\partial f}{\partial z}\right)$$

Using central differences:

$$\frac{\partial f}{\partial x} \approx \frac{f(i+1,j,k) - f(i-1,j,k)}{2h_x}, \quad \frac{\partial f}{\partial y} \approx \frac{f(i,j+1,k) - f(i,j-1,k)}{2h_y}, \quad \frac{\partial f}{\partial z} \approx \frac{f(i,j,k+1) - f(i,j,k-1)}{2h_z}$$

This is useful for finding surface normals from scalar fields.

## 25. Normal from a signed distance field

For a signed distance field $d(x,y,z)$, the surface is $d = 0$. The gradient points approximately in the surface-normal direction. Therefore:

$$n = \frac{\nabla d}{|\nabla d|}, \qquad |\nabla d| = \sqrt{d_x^2 + d_y^2 + d_z^2}$$

This gives a normalized surface normal.

## 26. Grid-based mesh processing

A voxel/grid representation can therefore support many operations: spatial search · collision detection · voxelization · inside/outside tests · distance computation · surface reconstruction · segmentation · volumetric processing · scalar-field processing · normal estimation · interpolation.

The important conceptual transition is:

```
continuous geometry
       ↓
discrete spatial grid
       ↓
numerical processing
       ↓
reconstructed / processed geometry
```

## 27. Grid vs voxel

It is useful to distinguish the terminology.

| Term | Meaning |
|---|---|
| Grid | the regular spatial structure |
| Grid point | a discrete location |
| Cell | region between neighboring grid points |
| Voxel | a 3D grid cell |
| Pixel | a 2D grid cell |

Therefore: 2D: grid → pixels; 3D: grid → voxels.

## 28. Relation to mesh processing

A triangle mesh is a surface representation. A voxel grid is a volume-based representation.

| Mesh | Voxel grid |
|---|---|
| vertices, edges, faces | regular 3D cells containing values |
| explicit surface | discretized volume |

So they represent geometry in fundamentally different ways.

## 29. Main advantage of a mesh

Meshes are efficient for representing surfaces. If the surface is thin compared with the surrounding empty space, a mesh does not need to store the empty region. Only the surface is represented.

## 30. Main advantage of voxels

Voxels make spatial operations very regular. Every cell has a predictable location and size. This makes them convenient for: volumetric data · medical imaging · simulations · distance fields · collision detection · geometric queries · segmentation · reconstruction. For example, CT and MRI data are naturally represented as 3D voxel data.

## 31. Important formulas to remember

| Quantity | Formula |
|---|---|
| Grid point | $x = x_0 + ih_x$, $y = y_0 + jh_y$, $z = z_0 + kh_z$ |
| Voxel bounds | $x \in [x_0+ih_x,\ x_0+(i+1)h_x]$, $y \in [y_0+jh_y,\ y_0+(j+1)h_y]$, $z \in [z_0+kh_z,\ z_0+(k+1)h_z]$ |
| Voxel volume | $V = h_xh_yh_z$ (cubic voxel: $V = h^3$) |
| Point → voxel | $i = \lfloor(x-x_0)/h_x\rfloor$, $j = \lfloor(y-y_0)/h_y\rfloor$, $k = \lfloor(z-z_0)/h_z\rfloor$ |
| Voxel center | $x_c = x_0 + (i+\frac12)h_x$, $y_c = y_0 + (j+\frac12)h_y$, $z_c = z_0 + (k+\frac12)h_z$ |
| Approximate number of voxels | $N \approx L_xL_yL_z/(h_xh_yh_z)$ |
| Gradient | $\nabla f = (\partial f/\partial x,\ \partial f/\partial y,\ \partial f/\partial z)$ |
| Central difference | $\partial f/\partial x \approx [f(i+1,j,k)-f(i-1,j,k)]/(2h_x)$ |
| Normalized gradient | $n = \nabla f/\lvert\nabla f\rvert$ |

## 32. Big picture

The most important concept is this:

- **Mesh:** "Where is the surface?"
- **Voxel grid:** "What is happening throughout 3D space?"

A mesh explicitly describes the boundary using triangles. A voxel grid divides space into regular small volumes and stores information in those volumes. This makes voxel grids particularly useful when geometry processing needs spatial information, volume information, distance fields, interpolation, or numerical computation.

In geometry processing, you will often see the two representations used together:

```
triangle mesh
      ↓
  voxelization
      ↓
  voxel grid
      ↓
computation
      ↓
scalar field / distance field
      ↓
surface extraction
      ↓
  triangle mesh
```

> So a voxel grid is not necessarily a replacement for a mesh. It is often an intermediate computational representation.

## Topics

[[Behaviour classification]] · [[Gradient]] · [[Interpolation]] · [[Polygon meshes]]
