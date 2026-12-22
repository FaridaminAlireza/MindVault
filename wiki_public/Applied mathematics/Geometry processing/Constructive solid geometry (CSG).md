---
type: concept
subject: Geometry processing
---
# Constructive solid geometry (CSG)

Index: [[Applied mathematics/Geometry processing/index|Geometry processing]]

*CSG modeling (Constructive Solid Geometry)*

CSG is a modeling method for constructing 3D solids from simple primitive solids using Boolean operations.

Typical primitives include cubes, spheres, cylinders, cones, tori, and half-spaces. Each primitive represents a solid region in 3D space.

![[csg.png|640]]
*Figure: Constructive solid geometry in 2D: the same two primitives, a disc A and a square B, combined by union, intersection and difference. In 3D the primitives are solids (spheres, boxes, cylinders) and a CSG tree applies these operations in sequence.*

## Key idea

### Boolean operations

The three main Boolean operations are:

| Operation | Notation | Result |
|---|---|---|
| **Union** | $A \cup B$ | The result contains points belonging to A or B. For example, combining two cubes produces a single solid containing both regions. |
| **Intersection** | $A \cap B$ | The result contains only points belonging to both A and B. For example, intersecting two spheres produces only their overlapping volume. |
| **Difference** | $A - B$ | The result contains points belonging to A but not B. For example, subtracting a cylinder from a cube creates a cylindrical hole in the cube. |

### CSG tree

A CSG model is usually represented as a binary tree. The leaves are primitive solids, while internal nodes represent Boolean operations. For example, (Cube − Cylinder) ∪ Sphere can be represented as:

```
         UNION
        /     \
  DIFFERENCE  Sphere
   /      \
Cube    Cylinder
```

The tree therefore describes how the final solid is constructed from its primitive components.

### Mathematical representation

A solid can also be represented by an implicit function $f(x)$. Using the convention:

- $f(x) < 0$ → inside
- $f(x) = 0$ → boundary
- $f(x) > 0$ → outside

Boolean operations can then be expressed using minimum and maximum operations:

| Operation | Implicit function |
|---|---|
| Union | $f_{\text{union}}(x) = \min(f_A(x), f_B(x))$ |
| Intersection | $f_{\text{intersection}}(x) = \max(f_A(x), f_B(x))$ |
| Difference | $f_{\text{difference}}(x) = \max(f_A(x), -f_B(x))$ |

For example, if A is a cube and B is a cylinder, $\max(f_A(x), -f_B(x)) \le 0$ represents the solid $A - B$.

### CSG vs polygon mesh

CSG does not initially represent the final surface using triangles. Instead, it stores the construction:

> primitive solids + Boolean operations + hierarchy

A polygon mesh explicitly stores the resulting boundary using vertices, edges, and faces. Therefore, CSG describes HOW a solid is constructed, while a polygon mesh describes the resulting surface explicitly.

For rendering or mesh processing, a CSG model can eventually be converted into a polygon mesh. This boundary extraction can become complicated when many Boolean operations create complex geometric boundaries.

The main advantage of CSG is its compact and structured representation. Its main limitation is that extracting an explicit polygonal boundary can be computationally more involved.

## Example

### Example

Start with a cube A and a cylinder B. Perform $A - B$. The cylinder represents the region removed from the cube. The result is therefore a cube with a cylindrical hole.

Another primitive C can then be added: $(A - B) \cup C$. Complex objects can therefore be constructed by repeatedly applying Boolean operations.

---
