---
type: concept
level: 2-core
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_convex_hull.py
tags: [math/geometry-processing, level/2-core]
---
# Convex hull

Map: [[Geometry processing (map)]] · Source: `mathematical_concepts/polygon_mesh_processing_convex_hull.py`

![[convex_hull.png|560]]
*Figure: The convex hull is the smallest convex polygon containing all points (like a rubber band around them); here computed with Andrew's monotone chain, which keeps only left turns.*


*Geometry study notes: convexity, convex hulls, and related shapes (plain-text study notes)*

## 1. The basic idea: shapes and their boundaries

A geometric shape can be thought of as a set of points. Sometimes we care about just the boundary; sometimes we care about the whole filled-in region.

| Term | Meaning |
|---|---|
| Boundary | the edge surrounding a region. For a filled circle, the circumference is its boundary. |
| Interior | the points inside the boundary. |
| Exterior | the points outside the shape. |
| Region | often means the filled-in area, including its interior and sometimes its boundary, depending on context. |
| Curve | a continuous path, such as a circle, arc, or wavy line. |
| Polygon | a closed shape made from finitely many straight line segments. |
| Polyline | a chain of straight line segments that does not necessarily close. |
| Vertex | a corner point of a polygon or mesh. |
| Edge | a line segment connecting two vertices. |
| Interior angle | the angle inside a polygon at one of its vertices. |

A shape may be described by its outline, but many geometric definitions concern every point in the filled region, not only the outline.

## 2. Convex and non-convex shapes

**Convex set:** a set is convex if, whenever you choose any two points in the set, the entire straight line segment joining them also lies in the set.

Imagine choosing two points anywhere inside a filled shape and drawing a straight ruler line between them. If the whole segment always stays inside the shape, the shape is convex. Examples:

- A filled disk (the inside of a circle) is convex.
- A square, rectangle, or triangle, including its interior, is convex.
- A filled ellipse is convex.
- A straight line segment is convex.
- A single point is convex.

**Non-convex (concave) shape:** a shape is non-convex if there are at least two points in it whose connecting segment partly leaves the shape. Examples:

- A crescent shape.
- A star-shaped outline with inward dents, when considering the filled star.
- An L-shaped region.
- A shape with a deep inward notch.

> **Important distinction:** a polygon can have a convex or non-convex outline. A convex polygon has every interior angle less than 180 degrees. A simple non-convex polygon has at least one interior angle greater than 180 degrees.

The word "convex" does not simply mean round or curved. A square is convex, and a circle's filled disk is convex. A shape can have straight or curved boundaries and still be convex.

## 3. Why the rubber-band analogy works

Imagine nails placed at several points on a board. Stretch a flexible rubber band around the outside of all the nails, then release it so it tightens. The taut band forms the boundary of the convex hull of the points.

**Why a rubber band?** A rubber band can stretch around the outermost points and pull tight. Wherever no point pushes it outward, it contracts into a straight segment. It ends up enclosing all the nails with the smallest convex boundary.

**Why not a loose rope or yarn?** A loose rope or yarn can sag, bend, or keep extra slack, so it may not settle into the tight outer boundary. The analogy assumes a flexible band that is stretched around the points and becomes taut. The essential idea is tension and tightening, not the material itself: a suitably tensioned cord could illustrate the same idea.

The band does not trace every point or every indentation in the original collection. It wraps around the outside and bridges inward dents with straight segments.

## 4. Convex hull

**Convex hull:** the smallest convex set that contains all the given points. "Smallest" means that no smaller convex set can contain all the points. "Convex" means that every segment between two points in the hull stays inside the hull.

For a finite collection of points in the plane, the convex hull is usually a filled convex polygon:

- Its corners are some of the outermost points.
- Points lying strictly inside the hull do not appear as corners.
- Some points may lie along a hull edge without becoming corners.

**Examples:**

| Points | Hull |
|---|---|
| One point | that point |
| Two distinct points | the segment joining them |
| Three non-collinear points | the filled triangle they form |
| Several points arranged around the outside | the convex polygon around them |
| All points on one straight line | the segment between the two extreme points |

The convex hull is not the same as the original point set. The original set might contain scattered points; the hull fills in the region required to make a convex set.

A useful equivalent description: the convex hull contains every convex combination of the given points. A convex combination is a weighted average in which all weights are nonnegative and their sum is 1. For points $p_1, p_2, \dots, p_n$:

$$q = w_1p_1 + w_2p_2 + \dots + w_np_n, \qquad w_i \ge 0, \quad w_1 + w_2 + \dots + w_n = 1.$$

The weights make $q$ a weighted average, so $q$ cannot lie beyond the points in a way that escapes their convex hull.

> **Connection to mesh geometry:** If a mesh vertex is defined as a weighted average of its neighboring vertices using positive weights that sum to 1, its new position lies inside the convex hull of those neighbors. This is a local statement about one vertex; by itself, it does not automatically prove that an entire mesh cannot fold or cross.

## 5. Related idea: convex combination

**Convex combination:** a weighted average of points with nonnegative weights that add up to 1.

**Example:** Take points at positions 0 and 10 on a number line. $q = 0.25\cdot0 + 0.75\cdot10 = 7.5$. The result lies between 0 and 10. If the weights are 0.5 and 0.5, the result is the midpoint: $q = 0.5\cdot0 + 0.5\cdot10 = 5$.

**Why the conditions matter:**

- Weights add to 1: the operation behaves like an average.
- Weights are nonnegative: the result stays within the convex hull of the input points.
- A negative weight can push the result outside the range of the points.

For example: $q = 2\cdot0 + (-1)\cdot10 = -10$. The weights add to 1, but one is negative, so this is not a convex combination.

## 6. Star-shaped sets: related to, but not the same as, convex

**Star-shaped set:** a set is star-shaped if there is at least one point inside it from which every point in the set can be reached by a straight segment that stays entirely inside the set. That special point is called a **star center** or **kernel point**.

A star-shaped region may have inward dents. From a suitable central point, however, every segment to the region remains inside.

Every convex set is star-shaped: choose any point in the set as the star center. But not every star-shaped set is convex. Difference:

- **Convex:** the segment between EVERY pair of points in the set stays inside.
- **Star-shaped:** there is at least one special point that can see every point by a segment staying inside.

A star-shaped polygon is not necessarily shaped like a regular five-pointed star; "star-shaped" is a mathematical visibility property.

## 7. Simple, self-intersecting, and complex outlines

- **Simple polygon:** a polygon whose edges meet only at shared endpoints of neighboring edges. Its boundary does not cross itself.
- **Self-intersecting polygon:** a polygon whose boundary crosses itself. A bow-tie outline is a common example.

**Why this matters:** Many basic definitions of a polygon's interior assume a simple, non-self-intersecting boundary. With self-intersecting outlines, deciding what counts as the interior requires an extra convention.

- **Closed curve:** a curve whose starting and ending points meet.
- **Open curve:** a curve whose endpoints are different.

A convex hull of finitely many planar points has a simple convex polygon as its boundary when the points are not all collinear and duplicate/degenerate cases are handled in the usual way.

## 8. Circle, disk, sphere, and ball

| Term | Meaning |
|---|---|
| Circle | in a plane, the set of points at exactly a fixed distance $r$ from a center. It is a boundary curve, not the filled interior. |
| Disk | the circle together with all points inside it; equivalently, points whose distance from the center is at most $r$. A disk is convex. |
| Sphere | in three-dimensional space, the set of points at exactly distance $r$ from a center. It is the surface only. |
| Ball | the filled three-dimensional region consisting of points whose distance from the center is at most $r$. A ball is convex. |

The distinction is useful:

- Circle = boundary in 2D; disk = filled region in 2D.
- Sphere = boundary in 3D; ball = filled region in 3D.

## 9. Polyhedra and three-dimensional convexity

- **Polyhedron:** a three-dimensional solid whose boundary is made of flat polygonal faces, such as a cube or tetrahedron.
- **Convex polyhedron:** a polyhedron with no inward dents. The segment joining any two points in the solid stays inside it.
- **Non-convex polyhedron:** a polyhedron with an inward dent or notch, so some segment between two points in the solid passes outside it.
- **Three-dimensional convex hull:** the smallest convex solid containing a collection of points in 3D. Imagine a tight flexible membrane enclosing the points, rather than a rubber band around points on a flat board.

The convex hull of points in 3D can have polygonal faces, edges, and vertices. Points strictly inside the hull do not become vertices of the hull.

## 10. Bounding box and bounding circle

- **Bounding box:** a box or rectangle that contains the whole shape or all the points. A common computer-graphics version is axis-aligned: its sides are parallel to the coordinate axes.
- **Axis-aligned bounding box (AABB):** the smallest such rectangle or box aligned with the axes that contains the object.
- **Oriented bounding box:** a containing rectangle or box that may be rotated to fit the object more closely.
- **Bounding circle:** a circle that contains all the points or the whole shape. The smallest enclosing circle is the circle of minimum radius that contains them all.

**How these differ from a convex hull:**

- A bounding box may include large empty areas around the points.
- A bounding circle may also include empty areas.
- A convex hull follows the outer arrangement more closely, using straight edges in the finite planar-point case.
- All three enclose the data, but they optimize or describe different things.

## 11. Diameter, perimeter, area, and extreme points

| Term | Meaning |
|---|---|
| Diameter of a point set | the greatest distance between any two points in the set. |
| Perimeter | the total length around the boundary of a 2D region or polygon. |
| Area | the amount of two-dimensional space occupied by a region. |
| Volume | the amount of three-dimensional space occupied by a solid. |
| Extreme point | informally, a point at the outer edge that cannot be expressed as a nontrivial convex combination of other points in the set. For a convex polygon, the corners are its extreme points. |
| Hull vertex | a corner of the convex hull. For a finite planar point set in general position, hull vertices are among the original points. |

The convex hull is often useful because it identifies the outermost structure while ignoring interior points.

## 12. Half-planes and supporting lines

- **Line:** an infinite straight path in two directions.
- **Line segment:** the finite portion between two endpoints.
- **Half-plane:** one of the two regions into which a line divides the plane.
- **Supporting line of a convex shape:** a line that touches the shape while the entire shape lies on one side of the line.

For a convex polygon, each edge lies on a supporting line. The polygon lies entirely on one side of that line.

The rubber-band picture connects to this: when the band is taut along a straight section, that section lies on a supporting line of the hull. The line touches the outermost points while the other points remain on the inside side. In 3D, the corresponding concept is a supporting plane.

## 13. Hulls and boundaries: important distinctions

| Term | Meaning |
|---|---|
| Convex hull | the smallest convex set containing the points. |
| Boundary | the edge or surface separating the inside from the outside. |
| Interior | the inside portion, excluding the boundary. |
| Envelope | a general term for a curve or surface that bounds or traces a family of objects; its exact meaning depends on context. |
| Outline | the visible outer contour of a shape; not always a precise mathematical term. |
| Bounding shape | any chosen shape that contains an object or point set, such as a box or circle. |

> Do not treat "convex hull," "boundary," "outline," and "bounding box" as synonyms. They mean different things.

## 14. Why convexity matters in geometry and meshes

Convexity is useful because it gives strong guarantees:

- Straight segments between points stay inside a convex region.
- Convex combinations stay inside the convex hull of their input points.
- A convex polygon has no inward corners.
- In planar mesh methods, placing boundary vertices around a convex polygon can help prevent the interior from folding across itself, provided the required connectivity and positive-weight conditions also hold.

For Tutte-style mesh embedding, the boundary is placed on a strictly convex polygon, and each interior vertex is placed at a weighted average of its neighbors with positive weights that sum to 1. Under the theorem's other graph/connectivity assumptions, this supports a crossing-free planar embedding. The convex boundary condition is not a claim that the original 3D surface itself must be convex; it concerns the 2D boundary placement in the planar embedding.

## 15. Quick comparison

| Term | Meaning |
|---|---|
| Convex set | Every segment between every pair of points in the set stays inside. |
| Non-convex set | At least one segment between two points in the set leaves the set. |
| Convex hull | The smallest convex set containing a given set of points. |
| Convex combination | A weighted average with nonnegative weights summing to 1. |
| Star-shaped set | There is at least one point that can connect by interior segments to every point in the set. |
| Simple polygon | A polygonal boundary that does not cross itself. |
| Convex polygon | A simple polygon with no inward dents; all interior angles are below 180 degrees. |
| Bounding box | A rectangle or box that contains the object, often aligned with coordinate axes. |
| Disk / ball | A filled circle-like region in 2D / 3D. |
| Circle / sphere | The boundary only, in 2D / 3D. |

> **The precise meaning of the convex hull:** The convex hull is the smallest convex set containing the given points. "Smallest" means that the hull is contained in every other convex set that contains those points. For example, a large square might contain all the points, but the convex hull could be a much smaller polygon that follows their outer arrangement. The hull may have fewer edges than that square, but minimizing the number of edges is not the goal. Remember: smallest region, not fewest edges.

## 16. A final mental picture

Imagine points scattered on a flat board.

1. The points themselves are just the data.
2. Stretch a rubber band around the outside and let it tighten.
3. The taut band is the boundary of the convex hull.
4. The filled region inside that boundary is the convex hull itself.
5. Interior points do not change the hull unless they extend beyond its current boundary.
6. The hull is convex because a straight segment between any two points inside it cannot escape the hull.
7. If a shape has an inward dent, it is non-convex; the hull bridges over that dent rather than following it.

> That is the central connection: convexity is a property of a region; the convex hull is the smallest convex region enclosing given points; the rubber-band analogy gives a physical way to imagine constructing it.

## Topics

[[Polygon meshes]]
