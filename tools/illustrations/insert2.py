import json,os,pathlib,shutil,sys,re
MV=pathlib.Path(sys.argv[1]); SRC=pathlib.Path("/tmp/fig2")
caps={}
for f in ("maths2","applied2","prog2"): caps.update(json.load(open(f"/tmp/caps_{f}.json")))
# captions of existing images, taken from where they are already used
for p in (MV/"second_brain").rglob("*.md"):
    L=p.read_text().split("\n")
    for i,l in enumerate(L[:-1]):
        m=re.match(r"!\[\[([^|\]]+)",l)
        if m and m.group(1) not in caps and L[i+1].startswith("*Figure: "): caps[m.group(1)]=L[i+1][9:].rstrip("*")
M="Mathematics/"; A="Applied mathematics/"; P="Programming/"
plan={
M+"Trigonometry/Trigonometry terminology.md":("trig_terminology.png",640),
M+"Trigonometry/Trigonometric identities.md":("unit_circle_identity.png",380),
M+"Trigonometry/Compound angles.md":("compound_angles.png",420),
M+"Trigonometry/Principal angles.md":("principal_angles.png",420),
M+"Trigonometry/Cosine rule with vectors.md":("cosine_rule_vectors.png",440),
M+"Calculus/Angular frequency.md":("angular_frequency.png",560),
M+"Probability and statistics/Gaussian integral.md":("gaussian_integral.png",640),
M+"Linear algebra/Linear systems of equations.md":("linear_systems.png",660),
M+"Linear algebra/Determinant of a 3x3 matrix.md":("det3_volume.png",460),
M+"Probability and statistics/Probability definitions.md":("venn_events.png",440),
M+"Probability and statistics/Exploratory data analysis.md":("kde_bumps.png",540),
M+"Probability and statistics/Histogram moments, uniformity and entropy.md":("histogram_moments.png",680),
M+"Calculus/Surface area by integration.md":("surface_of_revolution.png",460),
M+"Calculus/Fourier series symmetry - even and odd harmonics.md":("fourier_half_period.png",660),
M+"Calculus/Multivariate chain rule.md":("chain_rule_tree.png",420),
M+"Calculus/Hessian as a quadratic form.md":("quadratic_forms.png",620),
M+"Linear algebra/Orthonormal bases.md":("gram_schmidt.png",560),
A+"Geometry processing/Arc length of a parametric curve.md":("parametric_arc_length.png",560),
A+"Geometry processing/Area of a parametric surface.md":("surface_patch_area.png",660),
A+"Geometry processing/Conformal maps.md":("conformal_map.png",640),
A+"Geometry processing/Conformality condition.md":("conformal_map.png",640),
A+"Geometry processing/Jacobian and conformal maps.md":("conformal_map.png",640),
A+"Geometry processing/Tutte's embedding theorem.md":("tutte_embedding.png",640),
A+"Geometry processing/Mean value weights.md":("tutte_embedding.png",640),
A+"Geometry processing/Polygon mesh basic definitions.md":("mesh_manifold.png",660),
A+"Geometry processing/Distance-weighted interpolation.md":("zero_crossing.png",500),
A+"Image processing/Sampling the continuous Laplacian.md":("laplacian_stencil.png",560),
A+"Image processing/Electromagnetic spectrum.md":("em_spectrum.png",660),
A+"Image processing/Illumination and reflectance.md":("illumination_reflectance.png",540),
A+"Geometry processing/NURBS.md":("nurbs_weights.png",440),
A+"Geometry processing/Spline curves.md":("bspline_basis.png",560),
A+"Geometry processing/Curvature and arc length.md":("curvature_parabola.png",560),
A+"Geometry processing/Surface curvature.md":("principal_curvatures.png",480),
P+"Sorting/Bubble sort.md":("bubble_sort_passes.png",460),
P+"Sorting/Insertion sort.md":("insertion_sort_steps.png",460),
P+"Sorting/Selection sort.md":("selection_sort_steps.png",440),
P+"Sorting/Quick sort.md":("quick_sort_partition.png",500),
P+"Sorting/Radix sort.md":("radix_sort.png",540),
P+"Sorting/Count sort.md":("count_sort.png",560),
P+"Sorting/Sorting stability.md":("sorting_stability.png",560),
P+"Bit operations/Binary sum.md":("binary_addition.png",420),
P+"Bit operations/Binary subtract.md":("twos_complement_wheel.png",420),
P+"Graph search and path finding/A-star search.md":("astar_vs_dijkstra.png",680),
P+"Dynamic programming/Knapsack.md":("knapsack_table.png",560),
P+"Dynamic programming/Longest common substring.md":("lcs_substring_table.png",400),
P+"Dynamic programming/Min coin change (dynamic programming).md":("coin_change_dp.png",540),
P+"Greedy algorithms/Min coin change.md":("coin_change_dp.png",540),
P+"Dynamic programming/House robber.md":("house_robber.png",460),
P+"Backtracking/Subsets (backtracking).md":("subsets_tree.png",640),
P+"Backtracking/Permutations (backtracking).md":("permutations_tree.png",640),
P+"Backtracking/Flood fill.md":("flood_fill.png",560),
P+"Python snippets/Slicing.md":("slicing_indices.png",540),
P+"Python snippets/N-dimensional arrays.md":("ndarray_axes.png",520),
P+"Python snippets/Numpy arrays.md":("ndarray_axes.png",520),
P+"CS notes/Modular arithmetic.md":("modular_clock.png",380),
P+"Mathematical algorithms/Primality test.md":("divisor_pairs.png",480),
P+"CS notes/Recurrence relations.md":("recurrence_tree.png",600),
P+"CS notes/Top-down vs bottom-up.md":("topdown_bottomup.png",660),
P+"Probabilistic algorithms/Travelling salesman.md":("tsp_annealing.png",620),
P+"Array and sequence problems/Median of sorted arrays.md":("median_partition.png",600),
P+"Python snippets/Deque.md":("deque_vs_list.png",540),
P+"Python snippets/Heapq module.md":("heap_array.png",540),
P+"Recursion/DFS (recursion).md":("bfs_dfs.png",600),
P+"CS notes/Network protocols.md":("network_layers.png",560),
}
n=0; miss=[]
for root in ("second_brain","wiki_public"):
    for rel,(img,w) in plan.items():
        p=MV/root/rel
        if not p.exists(): miss.append((root,rel)); continue
        s=p.read_text()
        if f"![[{img}" in s: continue
        if img not in caps: print("NO CAPTION",img); continue
        L=s.split("\n"); fence=False; fm=0; idx=None
        for i,l in enumerate(L):
            if i==0 and l=="---": fm=1; continue
            if fm==1:
                if l=="---": fm=2
                continue
            if l.startswith("```"): fence=not fence
            if not fence and l.startswith("## "): idx=i; break
        if idx is None: print("no heading",rel); continue
        L[idx:idx]=[f"![[{img}|{w}]]",f"*Figure: {caps[img]}*",""]; p.write_text("\n".join(L)); n+=1
for f in SRC.glob("*.png"):
    for root in ("second_brain","wiki_public"): shutil.copy(f,MV/root/"attachments/illustrations"/f.name)
print("edited",n,"missing",miss)
