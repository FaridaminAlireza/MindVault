import json, math, os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"common.py")).read())
def bars(ax,h,col="#bbb"):
    ax.bar(range(len(h)),h,width=1,color=col,edgecolor="w"); ax.set_xticks(range(len(h)))

# container
h=[1,8,6,2,5,4,8,3,7]; best=max(((min(h[i],h[j])*(j-i),i,j) for i in range(len(h)) for j in range(i+1,len(h))))
fig,ax=plt.subplots(figsize=(6,3.6)); bars(ax,h)
ar,i,j=best; ax.add_patch(Rectangle((i,0),j-i,min(h[i],h[j]),color=LB,alpha=0.7,zorder=0))
ax.bar([i,j],[h[i],h[j]],width=0.3,color=C,zorder=3)
ax.text((i+j)/2,min(h[i],h[j])/2,f"area = min({h[i]}, {h[j]}) × ({j} − {i}) = {ar}",ha="center",fontsize=10)
ax.set_xlabel("index"); ax.set_ylabel("height"); ax.set_title(f"height = {h}",fontsize=10)
save(fig,"container_water.png",f"Container with most water for height = {h}: the best pair is index {i} and {j}, holding min({h[i]}, {h[j]}) × {j-i} = {ar}. The two-pointer scan starts at the ends and always moves the shorter line inwards.")

# trapping
h=[0,1,0,2,1,0,1,3,2,1,2,1]; L=np.maximum.accumulate(h); R=np.maximum.accumulate(h[::-1])[::-1]; w=np.minimum(L,R)-np.array(h)
fig,ax=plt.subplots(figsize=(6.5,3.4)); ax.bar(range(len(h)),h,width=1,color="#888",edgecolor="w",label="bars")
ax.bar(range(len(h)),w,bottom=h,width=1,color=LB,edgecolor="w",label=f"water (total {w.sum()})")
for k,v in enumerate(w):
    if v: ax.text(k,h[k]+v/2,str(v),ha="center",va="center",fontsize=9)
ax.set_xticks(range(len(h))); ax.legend(frameon=False,loc="upper left"); ax.set_xlabel("index")
save(fig,"trapping_rain_water.png",f"Trapping rain water for height = {h}: above each bar the water level is min(tallest bar to the left, tallest to the right), and the water is that level minus the bar's height. The numbers give the water per column, {w.sum()} units in all.")

# largest rectangle
h=[2,1,5,6,2,3]; best=(0,0,0)
for i in range(len(h)):
    for j in range(i,len(h)):
        a=min(h[i:j+1])*(j-i+1); best=max(best,(a,i,j))
fig,ax=plt.subplots(figsize=(5.6,3.4)); bars(ax,h,"#bbb"); a,i,j=best
ax.add_patch(Rectangle((i-0.5,0),j-i+1,min(h[i:j+1]),color=R1,alpha=0.45))
ax.text((i+j)/2,min(h[i:j+1])/2,f"{min(h[i:j+1])} × {j-i+1} = {a}",ha="center",fontsize=11)
ax.set_title(f"heights = {h}",fontsize=10); ax.set_xlabel("index")
save(fig,"largest_rectangle.png",f"Largest rectangle in the histogram {h}: bars {i} to {j} share height {min(h[i:j+1])}, giving area {a}. The monotonic-stack solution finds it by popping a bar when a lower one arrives; the popped bar's rectangle extends from the bar below it on the stack to the current index.")

# linked list
def box(ax,x,y,val,col=C):
    ax.add_patch(Rectangle((x,y),0.8,0.6,fc="#eef3f8",ec=col,lw=1.5)); ax.add_patch(Rectangle((x+0.8,y),0.4,0.6,fc="#fff",ec=col,lw=1.5))
    ax.text(x+0.4,y+0.3,str(val),ha="center",va="center",fontsize=12); ax.plot(x+1.0,y+0.3,"o",color="k",ms=4)
fig,ax=plt.subplots(figsize=(7.5,2.8))
for row,(vals,y,title) in enumerate([([3,7,1],1.4,"list: head → 3 → 7 → 1 → None"),([9,3,7,1],0,"insert 9 at the front: O(1), only head and one pointer change")]):
    for k,v in enumerate(vals):
        x=0.8+k*1.8; box(ax,x,y,v,R1 if (row==1 and k==0) else C)
        if k<len(vals)-1: arrow(ax,(x+1.0,y+0.3),(x+1.8,y+0.3))
        else: arrow(ax,(x+1.0,y+0.3),(x+1.65,y+0.3)); ax.text(x+1.7,y+0.3,"None",va="center",fontsize=10)
    ax.text(0,y+0.3,"head",va="center",fontsize=10,color=R1 if row else "k"); arrow(ax,(0.45,y+0.3),(0.8,y+0.3),R1 if row else "k")
    ax.text(0,y+0.8,title,fontsize=9.5,color=GR)
ax.set_xlim(-0.1,8.6); ax.set_ylim(-0.2,2.4); ax.axis("off")
save(fig,"linked_list.png","A singly linked list: each node holds a value and a pointer to the next node, and the list only stores head. Inserting at the front creates one node and changes two pointers, O(1); reaching the k-th node needs k steps, O(n).")

# floyd
fig,ax=plt.subplots(figsize=(6.6,3.6)); tail=[(0,0),(1.2,0),(2.4,0)]; cyc=6; cx,cy,r=4.6,0,1.3
cps=[(cx-r*np.cos(2*np.pi*k/cyc),cy+r*np.sin(2*np.pi*k/cyc)) for k in range(cyc)]
nodes=tail+cps; nxt=list(range(1,len(nodes)))+[3]
for k,(x,y) in enumerate(nodes):
    ax.add_patch(Circle((x,y),0.25,fc="#eef3f8",ec=C,lw=1.5)); ax.text(x,y,str(k),ha="center",va="center",fontsize=10)
for k,n in enumerate(nxt):
    p,q=np.array(nodes[k]),np.array(nodes[n]); d=(q-p)/np.linalg.norm(q-p); arrow(ax,p+0.27*d,q-0.27*d,"k",1.2,10,cs="arc3,rad=-0.15" if k>=3 else "arc3")
s=f=0; step=0
while True:
    s=nxt[s]; f=nxt[nxt[f]]; step+=1
    if s==f: break
ax.add_patch(Circle(nodes[s],0.36,fill=False,ec=R1,lw=2.2))
ax.text(-0.3,1.45,f"slow: 1 step, fast: 2 steps → meet at node {s} after {step} steps",fontsize=10,color=R1)
ax.text(-0.3,0.45,"tail (μ = 3)",fontsize=9.5,color=GR); ax.text(cx-0.55,0.1,f"cycle λ = {cyc}",fontsize=9.5,color=GR)
ax.set_xlim(-0.5,6.4); ax.set_ylim(-1.6,1.8); clean(ax)
save(fig,"floyd_cycle.png",f"Floyd's tortoise and hare on a list with a 3-node tail and a 6-node cycle: slow moves one node per step and fast two. Once both are in the cycle the gap closes by one node per step, so they meet (here at node {s}, after {step} steps); a list without a cycle lets fast reach None instead.")

# binary tree
fig,ax=plt.subplots(figsize=(6.2,3.8))
T={8:(0,3),3:(-2,2),10:(2,2),1:(-3,1),6:(-1,1),14:(3,1),4:(-1.5,0),7:(-0.5,0),13:(2.5,0)}
E=[(8,3),(8,10),(3,1),(3,6),(10,14),(6,4),(6,7),(14,13)]
for a,b in E: ax.plot(*np.c_[T[a],T[b]],color=GR,lw=1.3,zorder=1)
for k,(x,y) in T.items(): ax.add_patch(Circle((x,y),0.3,fc="#eef3f8" if y else "#fde9d9",ec=C,lw=1.5,zorder=2)); ax.text(x,y,str(k),ha="center",va="center",zorder=3)
for d in range(4): ax.text(4.1,3-d,f"depth {d}",va="center",fontsize=9.5,color=GR)
for a,b in [(8,3),(3,6),(6,4)]: ax.plot(*np.c_[T[a],T[b]],color=R1,lw=3,zorder=1)
ax.text(-3.6,-0.8,"height = edges on the longest root-to-leaf path = 3   (leaf: 0, empty tree: −1)",fontsize=9.5,color=R1)
clean(ax); ax.set_xlim(-3.8,5); ax.set_ylim(-1.1,3.5)
save(fig,"binary_tree.png","A binary tree (here also a binary search tree: smaller keys go left). Its height is the number of edges on the longest root-to-leaf path, 3 here (red path 8 → 3 → 6 → 4); recursively height(node) = 1 + max(height(left), height(right)), with an empty tree at −1.")

# heap
arr=[90,70,80,30,60,50,20,10]
fig,axs=plt.subplots(2,1,figsize=(6.5,4.8),gridspec_kw={"height_ratios":[3,1]})
ax=axs[0]; pos={}
for i,v in enumerate(arr):
    d=int(math.log2(i+1)); k=i-(2**d-1); pos[i]=((k+0.5)*8/2**d-4,-d)
for i in range(len(arr)):
    for c in (2*i+1,2*i+2):
        if c<len(arr): ax.plot(*np.c_[pos[i],pos[c]],color=GR,lw=1.2,zorder=1)
for i,v in enumerate(arr):
    ax.add_patch(Circle(pos[i],0.32,fc="#eef3f8",ec=C,lw=1.5,zorder=2)); ax.text(*pos[i],str(v),ha="center",va="center",zorder=3)
    ax.text(pos[i][0]+0.38,pos[i][1]+0.2,f"[{i}]",fontsize=8,color=GR)
clean(ax); ax.set_xlim(-4.3,4.3); ax.set_ylim(-3.5,0.6); ax.set_title("max-heap: every parent ≥ its children",fontsize=10.5)
ax=axs[1]
for i,v in enumerate(arr): ax.add_patch(Rectangle((i,0),1,1,fc="#eef3f8",ec=C)); ax.text(i+0.5,0.5,str(v),ha="center",va="center"); ax.text(i+0.5,-0.35,str(i),ha="center",fontsize=8.5,color=GR)
ax.text(8.3,0.5,"children of i: 2i + 1, 2i + 2\nparent of i: (i − 1) // 2",va="center",fontsize=9.5)
ax.set_xlim(-0.1,12.5); ax.set_ylim(-0.6,1.1); ax.set_aspect("equal"); ax.axis("off")
save(fig,"heap_array.png","A max-heap stored in an array: the node at index i has children at 2i + 1 and 2i + 2, so no pointers are needed. Heap sort swaps the root (the maximum) with the last element, shrinks the heap by one and sifts the new root down, repeating n − 1 times: O(n log n), in place.")

# merge sort
a0=[38,27,43,3,9,82,10]
levels=[[a0]]
while any(len(x)>1 for x in levels[-1]):
    nl=[]
    for x in levels[-1]:
        if len(x)>1: m=(len(x)+1)//2; nl+= [x[:m],x[m:]]
        else: nl.append(x)
    levels.append(nl)
fig,ax=plt.subplots(figsize=(8,5.2)); nL=len(levels)
def draw(lst,y,col):
    tot=sum(len(x) for x in lst)+0.8*(len(lst)-1); x=-tot/2
    for g in lst:
        for v in g: ax.add_patch(Rectangle((x,y),1,0.7,fc=col,ec="w")); ax.text(x+0.5,y+0.35,str(v),ha="center",va="center",fontsize=9.5); x+=1
        x+=0.8
for d,lst in enumerate(levels): draw(lst,-d,"#c6dbef")
merged=levels[-1]; y=-nL
for d in range(nL-2,-1,-1):
    sizes=[len(x) for x in levels[d]]; flat=[];  out=[]; it=iter(merged)
    # merge pairs following levels[d]
    nm=[]; src=merged; k=0
    for g in levels[d]:
        if len(g)>1: nm.append(sorted(src[k]+src[k+1])); k+=2
        else: nm.append(src[k]); k+=1
    merged=nm; draw(merged,y,"#d9ead3"); y-=1
ax.text(-7.2,0.35,"split",fontsize=10,color=C); ax.text(-7.2,-nL+0.35,"merge",fontsize=10,color=G)
ax.set_xlim(-7.5,7); ax.set_ylim(y+0.6,1); ax.axis("off")
save(fig,"merge_sort_tree.png",f"Merge sort on {a0}: the list is split in halves down to single elements (blue), then neighbouring sorted runs are merged back up (green). There are about log₂ n levels and each level does O(n) work, so the total is O(n log n).")

# hanoi
fig,axs=plt.subplots(1,2,figsize=(8,2.6))
for ax,state,t in [(axs[0],{0:[3,2,1],1:[],2:[]},"start: 3 disks on peg A"),(axs[1],{0:[],1:[],2:[3,2,1]},"goal: all on peg C, after 2³ − 1 = 7 moves")]:
    for p in range(3):
        ax.add_patch(Rectangle((p*3-0.07,0),0.14,2.2,color="#999")); ax.text(p*3,-0.5,"ABC"[p],ha="center")
        for k,dk in enumerate(state[p]): ax.add_patch(Rectangle((p*3-dk*0.4,0.05+k*0.5),dk*0.8,0.45,color=[R1,O,C][dk-1]))
    ax.add_patch(Rectangle((-1.5,-0.1),9,0.12,color="#666")); ax.set_xlim(-1.6,7.6); ax.set_ylim(-0.7,2.4); ax.axis("off"); ax.set_title(t,fontsize=10)
save(fig,"hanoi.png","Tower of Hanoi with 3 disks: move the top n − 1 disks to the spare peg, move the largest disk, then move the n − 1 disks on top of it. The move count satisfies T(n) = 2T(n − 1) + 1, so T(n) = 2ⁿ − 1 (7 moves here).")

# fib tree
fig,ax=plt.subplots(figsize=(8.5,3.8)); cnt={}
def fib_tree(n,x,y,w):
    cnt[n]=cnt.get(n,0)+1
    col="#fde9d9" if n==2 else "#eef3f8"
    if n>=2:
        for m,dx in [(n-1,-w),(n-2,w)]:
            ax.plot([x,x+dx],[y,y-1],color=GR,lw=1,zorder=1); fib_tree(m,x+dx,y-1,w/2)
    ax.add_patch(FancyBboxPatch((x-0.27,y-0.2),0.54,0.4,boxstyle="round,pad=0.02",fc=col,ec=R1 if n==2 else C,lw=1.2,zorder=2)); ax.text(x,y,f"F{n}",ha="center",va="center",fontsize=9,zorder=3)
fib_tree(5,0,0,3.2)
ax.text(-5.8,-4.7,f"fib(5) makes {sum(cnt.values())} calls; F2 alone is computed {cnt[2]} times (red). Memoisation computes each F_k once.",fontsize=9.5)
ax.set_xlim(-6.5,6); ax.set_ylim(-5,0.4); ax.axis("off")
save(fig,"fibonacci_tree.png",f"Call tree of plain recursive fib(5): {sum(cnt.values())} calls, with the same subproblems repeated (F2 appears {cnt[2]} times, red). The number of calls grows like φⁿ; caching each result (top-down) or filling a table (bottom-up) makes it O(n).")

# MST kruskal
pos={"A":(0,1),"B":(2,2),"C":(2,0),"D":(4,2),"E":(4,0),"F":(6,1)}
edges=[("A","B",4),("A","C",3),("B","C",1),("B","D",2),("C","E",4),("D","E",3),("D","F",2),("E","F",5),("C","D",6)]
par={k:k for k in pos}
def find(x):
    while par[x]!=x: x=par[x]
    return x
mst=[]
for u,v,wt in sorted(edges,key=lambda e:e[2]):
    if find(u)!=find(v): par[find(u)]=find(v); mst.append((u,v,wt))
fig,ax=plt.subplots(figsize=(6.6,3.4))
for u,v,wt in edges:
    inm=(u,v,wt) in mst; p,q=np.array(pos[u]),np.array(pos[v])
    ax.plot(*np.c_[p,q],color=R1 if inm else "#bbb",lw=3 if inm else 1.2,zorder=1)
    m=(p+q)/2; ax.text(*m,str(wt),fontsize=10,ha="center",va="center",bbox=dict(fc="w",ec="none",pad=0.5),zorder=2)
for k,p in pos.items(): ax.add_patch(Circle(p,0.25,fc="#eef3f8",ec=C,lw=1.5,zorder=3)); ax.text(*p,k,ha="center",va="center",zorder=4)
tot=sum(e[2] for e in mst); ax.set_title(f"Kruskal: MST (red) has {len(mst)} edges, total weight {tot}",fontsize=10.5)
clean(ax); ax.set_xlim(-0.5,6.5); ax.set_ylim(-0.5,2.5)
save(fig,"mst_kruskal.png",f"Kruskal's algorithm on a 6-vertex graph: take edges from lightest to heaviest and keep one only if union-find says its ends are in different trees. The result (red) has V − 1 = {len(mst)} edges and total weight {tot}; grey edges would close a cycle.")

# union-find
fig,axs=plt.subplots(1,2,figsize=(8.5,3))
def tree(ax,nodes,par_,title):
    for k,(x,y) in nodes.items():
        p=par_[k]
        if p!=k: arrow(ax,(x,y+0.28),(nodes[p][0],nodes[p][1]-0.28),GR,1.2,10)
        else: ax.annotate("",xy=(x+0.2,y+0.25),xytext=(x+0.55,y+0.55),arrowprops=dict(arrowstyle="-|>",connectionstyle="arc3,rad=-1.5",color=GR))
    for k,(x,y) in nodes.items(): ax.add_patch(Circle((x,y),0.28,fc="#fde9d9" if par_[k]==k else "#eef3f8",ec=C,lw=1.5)); ax.text(x,y,k,ha="center",va="center")
    clean(ax); ax.set_title(title,fontsize=10); ax.set_xlim(-0.6,5.3); ax.set_ylim(-1.75,1.3)
n1={"1":(0.5,0.8),"2":(0,-0.4),"3":(1,-0.4),"4":(3.5,0.8),"5":(3.5,-0.4)}
tree(axs[0],n1,{"1":"1","2":"1","3":"1","4":"4","5":"4"},"two sets: roots 1 and 4 (pink)")
n2={"1":(1.5,0.8),"2":(0.5,-0.4),"3":(1.5,-0.4),"4":(3,-0.4),"5":(3,-1.3)}
tree(axs[1],n2,{"1":"1","2":"1","3":"1","4":"1","5":"4"},"union(5, 2): root 4 now points to root 1")
save(fig,"union_find.png","Union-find keeps each set as a tree of parent pointers; find(x) follows pointers to the root, and union links one root under the other. With union by rank and path compression, both operations take nearly constant amortised time.")

# activity selection
acts=[(1,4),(3,5),(0,6),(5,7),(3,9),(5,9),(6,10),(8,11),(8,12),(2,14),(12,16)]
acts.sort(key=lambda a:a[1]); chosen=[]; end=-1
for s,e in acts:
    if s>=end: chosen.append((s,e)); end=e
fig,ax=plt.subplots(figsize=(7,3.8))
for k,(s,e) in enumerate(acts):
    c=(s,e) in chosen; ax.barh(k,e-s,left=s,color=G if c else "#ccc",height=0.6)
    ax.text(e+0.15,k,f"[{s}, {e})",va="center",fontsize=8.5,color="k" if c else GR)
ax.invert_yaxis(); ax.set_yticks(range(len(acts))); ax.set_yticklabels([f"#{k+1}" for k in range(len(acts))],fontsize=8.5)
ax.set_xlabel("time"); ax.set_title(f"Sorted by finish time; greedy keeps {len(chosen)} (green)",fontsize=10.5); ax.set_xlim(0,18)
save(fig,"activity_selection.png",f"Activity selection on {len(acts)} activities sorted by finish time: the greedy rule keeps the next activity that starts after the last kept one finishes. It keeps {len(chosen)} activities ({', '.join(f'[{s}, {e})' for s,e in chosen)}), which is optimal.")

# 2D prefix
fig,ax=plt.subplots(figsize=(5,4.6))
N=8
for i in range(N+1): ax.plot([0,N],[i,i],color="#ddd",lw=0.8); ax.plot([i,i],[0,N],color="#ddd",lw=0.8)
x1,y1,x2,y2=3,2,6,5
ax.add_patch(Rectangle((0,0),x2+1,y2+1,fc="none",ec=C,lw=2)); ax.text(0.1,y2+1.15,"P[x₂][y₂]",color=C,fontsize=9.5)
ax.add_patch(Rectangle((0,0),x1,y2+1,fc=R1,alpha=0.18)); ax.add_patch(Rectangle((0,0),x2+1,y1,fc=R1,alpha=0.18))
ax.text(0.2,3.6,"− P[x₁−1][y₂]",color=R1,fontsize=9,rotation=90); ax.text(4.0,0.6,"− P[x₂][y₁−1]",color=R1,fontsize=9)
ax.text(0.4,0.6,"+P",color=P,fontsize=9.5)
ax.add_patch(Rectangle((x1,y1),x2-x1+1,y2-y1+1,fc=G,alpha=0.5,ec=G,lw=2)); ax.text(x1+2,y1+2,"query",ha="center",va="center",fontsize=10)
ax.text(0,-0.8,"corner counted twice: + P[x₁−1][y₁−1]",fontsize=9.5,color=P)
ax.set_xlim(-0.2,N+0.2); ax.set_ylim(-1.1,N+0.2); ax.set_aspect("equal"); ax.axis("off")
save(fig,"prefix_sum_2d.png","Rectangle query with a 2D prefix sum: take the big rectangle from the origin to the query's far corner (blue outline), subtract the strip to the left and the strip below (red), and add back their overlap at the origin corner, which was subtracted twice. Four lookups, O(1) per query.")

# rotated array
arr=[4,5,6,7,0,1,2]
fig,ax=plt.subplots(figsize=(5.4,3.2)); ax.plot(range(4),arr[:4],"o-",color=C,label="sorted part 1"); ax.plot(range(4,7),arr[4:],"s-",color=O,label="sorted part 2")
ax.annotate("pivot (minimum)",xy=(4,0),xytext=(4.6,3.5),arrowprops=dict(arrowstyle="->"),fontsize=9.5)
ax.axvline(3,color=GR,ls=":",lw=1); ax.text(3.05,6.6,"mid",fontsize=9,color=GR)
ax.set_xticks(range(7)); ax.set_xlabel("index"); ax.set_ylabel("value"); ax.legend(frameon=False,fontsize=9,loc="lower left"); ax.set_title(f"rotated sorted array {arr}",fontsize=10)
save(fig,"rotated_array.png","A rotated sorted array is two sorted runs. In binary search, at least one half around mid is always sorted (here arr[0..3] = 4…7, since arr[0] ≤ arr[mid]); check whether the target lies in that sorted half's range and discard the other half.")
json.dump(CAPS,open("/tmp/caps_prog.json","w"),ensure_ascii=False); print(len(CAPS))
