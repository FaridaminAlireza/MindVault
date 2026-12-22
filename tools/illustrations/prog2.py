import json, math, os, heapq
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"common.py")).read())
def rows(ax,states,marks,title,labels=None):
    for r,(st,mk) in enumerate(zip(states,marks)):
        for k,v in enumerate(st):
            col=mk.get(k,"#eef3f8"); ax.add_patch(Rectangle((k,-r),0.92,0.8,fc=col,ec=C,lw=1)); ax.text(k+0.46,-r+0.4,str(v),ha="center",va="center",fontsize=10)
        if labels: ax.text(-0.3,-r+0.4,labels[r],ha="right",va="center",fontsize=9,color=GR)
    ax.set_xlim(-2.6,len(states[0])+0.2); ax.set_ylim(-len(states)+0.6,1.4); ax.axis("off"); ax.set_title(title,fontsize=10.5)
SOR="#d9ead3"; HI="#fde9d9"; PV="#fff2cc"

# bubble
a=[5,1,4,2,8,3]; st=[a[:]]; mk=[{}]; n=len(a)
for i in range(n-1):
    for j in range(n-1-i):
        if a[j]>a[j+1]: a[j],a[j+1]=a[j+1],a[j]
    st.append(a[:]); mk.append({k:SOR for k in range(n-1-i,n)})
fig,ax=plt.subplots(figsize=(5,3.6)); rows(ax,st,mk,"bubble sort: largest remaining value bubbles to the end",["start"]+[f"pass {i+1}" for i in range(n-1)])
save(fig,"bubble_sort_passes.png","Bubble sort on [5, 1, 4, 2, 8, 3]: each pass swaps neighbours that are out of order, so the largest unsorted value moves to the end (green = final positions). After n − 1 passes the list is sorted; n(n − 1)/2 comparisons in all.")

# insertion
a=[5,2,4,6,1,3]; st=[a[:]]; mk=[{0:SOR}]
for i in range(1,len(a)):
    key=a[i]; j=i-1
    while j>=0 and a[j]>key: a[j+1]=a[j]; j-=1
    a[j+1]=key; d={k:SOR for k in range(i+1)}; d[j+1]=HI; st.append(a[:]); mk.append(d)
fig,ax=plt.subplots(figsize=(5,3.6)); rows(ax,st,mk,"insertion sort: grow a sorted prefix",["start"]+[f"insert a[{i}]" for i in range(1,6)])
save(fig,"insertion_sort_steps.png","Insertion sort on [5, 2, 4, 6, 1, 3]: the sorted prefix (green) grows by one element per step; the new element (pink) is placed by shifting larger sorted elements one place right.")

# selection
a=[64,25,12,22,11]; st=[a[:]]; mk=[{}]
for i in range(len(a)-1):
    m=min(range(i,len(a)),key=lambda k:a[k]); a[i],a[m]=a[m],a[i]; d={k:SOR for k in range(i+1)}; d[i]=HI; st.append(a[:]); mk.append(d)
fig,ax=plt.subplots(figsize=(4.6,3)); rows(ax,st,mk,"selection sort: swap the minimum to the front",["start"]+[f"step {i+1}" for i in range(4)])
save(fig,"selection_sort_steps.png","Selection sort on [64, 25, 12, 22, 11]: each step finds the minimum of the unsorted part and swaps it to the front of that part (pink); green cells are final. Always n(n − 1)/2 comparisons, at most n − 1 swaps.")

# quick sort partition (Lomuto)
a=[7,2,1,8,6,3,5,4]; p=a[-1]; i=-1
for j in range(len(a)-1):
    if a[j]<=p: i+=1; a[i],a[j]=a[j],a[i]
a[i+1],a[-1]=a[-1],a[i+1]
fig,ax=plt.subplots(figsize=(5.4,2)); rows(ax,[[7,2,1,8,6,3,5,4],a],[{7:PV},{**{k:"#c6dbef" for k in range(i+1)},i+1:PV,**{k:HI for k in range(i+2,len(a))}}],f"partition around pivot {p}",["before","after"])
save(fig,"quick_sort_partition.png",f"One quick-sort partition (Lomuto scheme) of [7, 2, 1, 8, 6, 3, 5, 4] with pivot {p}: smaller-or-equal values end up on the left (blue), larger on the right (pink), and the pivot lands at index {i+1}, its final position. Each side is then sorted recursively.")

# radix
a=[170,45,75,90,802,24,2,66]; st=[a[:]]; lab=["input"]
for e,nm in [(1,"by ones digit"),(10,"by tens"),(100,"by hundreds")]:
    a=sorted(a,key=lambda v:(v//e)%10); st.append(a[:]); lab.append(nm)
fig,ax=plt.subplots(figsize=(6,2.9)); rows(ax,st,[{}]+[{k:"#eef3f8" for k in range(8)}]*2+[{k:SOR for k in range(8)}],"LSD radix sort: one stable pass per digit",lab)
save(fig,"radix_sort.png","LSD radix sort on [170, 45, 75, 90, 802, 24, 2, 66]: three stable passes by the ones, tens and hundreds digit. Stability keeps the order from earlier passes among equal digits, so after the last pass the list is fully sorted in O(d·(n + 10)).")

# count sort
a=[4,2,2,8,3,3,1]; k=max(a)+1; cnt=[a.count(v) for v in range(k)]; cum=list(np.cumsum(cnt)); out=sorted(a)
fig,ax=plt.subplots(figsize=(6.4,3)); 
rows(ax,[a+[""]*2,cnt,cum,out+[""]*2],[{},{},{},{k_:SOR for k_ in range(7)}],"counting sort",["input","count[v]","running total","output"])
for v in range(k): ax.text(v+0.46,1.05,str(v),ha="center",fontsize=8,color=GR)
save(fig,"count_sort.png","Counting sort on [4, 2, 2, 8, 3, 3, 1]: count each value (indices 0 to 8 on top), turn the counts into running totals, which give each value's last slot in the output, then place elements from right to left. O(n + k) with no comparisons; the right-to-left pass keeps it stable.")

# stability
recs=[("Ann",2),("Bob",1),("Cid",2),("Dee",1),("Eve",3)]
fig,ax=plt.subplots(figsize=(7.5,2.8)); ax.axis("off")
def col(x,lst,t,hl=False):
    ax.text(x+0.6,5.6,t,ha="center",fontsize=10)
    for r,(n_,k_) in enumerate(lst):
        ax.add_patch(Rectangle((x,4.4-r),1.4,0.85,fc={1:"#c6dbef",2:HI,3:SOR}[k_],ec=C)); ax.text(x+0.7,4.82-r,f"{n_}, {k_}",ha="center",va="center",fontsize=9.5)
col(0,recs,"input (name, key)"); col(2.6,sorted(recs,key=lambda r:r[1]),"stable sort by key"); col(5.2,[("Dee",1),("Bob",1),("Cid",2),("Ann",2),("Eve",3)],"unstable (one possible)")
ax.set_xlim(-0.2,7); ax.set_ylim(-0.7,6)
save(fig,"sorting_stability.png","Sorting stability: a stable sort keeps records with equal keys in their input order (Bob before Dee, Ann before Cid); an unstable sort may swap them. This is what makes sorting by a secondary key first and then stably by the primary key work.")

# binary sum
a_,b_=0b1011,0b0110; s_=a_+b_
fig,ax=plt.subplots(figsize=(4.8,2.8)); ax.axis("off")
carry=[]; c=0
for i in range(5):
    x=(a_>>i)&1; y=(b_>>i)&1; carry.append(c); c=(x+y+c)>>1
def bits(v,n=5): return [ (v>>i)&1 for i in range(n)][::-1]
for r,(lab,vals,col_) in enumerate([("carry",carry[::-1],R1),("a = 11",bits(a_),"k"),("b = 6",bits(b_),"k"),("sum = 17",bits(s_),C)]):
    ax.text(-0.3,-r,lab,ha="right",va="center",fontsize=10,color=col_)
    for k,v in enumerate(vals):
        if lab=="a = 11" and k==0 or lab=="b = 6" and k==0: continue
        ax.text(k,-r,str(v),ha="center",va="center",fontsize=14 if r else 10,color=col_)
ax.plot([-0.4,4.4],[-2.5,-2.5],color="k"); ax.text(0,-2,"+",fontsize=14,ha="center",va="center")
ax.text(2,-4,"sum bit = a ⊕ b ⊕ carry;   carry = at least two 1s",ha="center",fontsize=9.5)
ax.set_xlim(-2.2,4.6); ax.set_ylim(-4.4,0.5)
save(fig,"binary_addition.png","Binary addition of 1011 (11) and 0110 (6), column by column from the right: the sum bit is a XOR b XOR carry and a carry goes left whenever at least two of the three bits are 1. The result is 10001 (17).")

# two's complement wheel
fig,ax=plt.subplots(figsize=(4.8,4.8))
for v in range(16):
    th=np.pi/2-2*np.pi*v/16; x,y=np.cos(th),np.sin(th); sv=v if v<8 else v-16
    ax.text(1.18*x,1.18*y,f"{v:04b}",ha="center",va="center",fontsize=8.5,family="monospace")
    ax.text(0.85*x,0.85*y,str(sv),ha="center",va="center",fontsize=10,color=R1 if sv<0 else C)
ax.add_patch(Circle((0,0),1,fill=False,color="#bbb"))
ax.text(0,0.1,"4 bits = arithmetic mod 16",ha="center",fontsize=9.5); ax.text(0,-0.12,"5 − 3 = 5 + 1101 = 0010",ha="center",fontsize=9.5)
clean(ax); ax.set_xlim(-1.4,1.4); ax.set_ylim(-1.4,1.4)
save(fig,"twos_complement_wheel.png","Four-bit two's complement as a wheel: going around is arithmetic modulo 16, so −3 is stored as 16 − 3 = 13 = 1101 (invert 0011 and add 1). Subtracting 3 is then the same as adding 1101: 5 + 13 = 18 ≡ 2 (0010), with the overflow bit dropped.")

# A* vs Dijkstra on grid
G_=np.zeros((14,20),int); G_[2:12,9]=1; G_[2,9:16]=1; G_[11,4:10]=1
S=(7,2); T=(6,17)
def search(h):
    pq=[(h(S),0,S)]; g={S:0}; par={}; seen=set()
    while pq:
        f,gc,u=heapq.heappop(pq)
        if u in seen: continue
        seen.add(u)
        if u==T: break
        for d in ((1,0),(-1,0),(0,1),(0,-1)):
            v=(u[0]+d[0],u[1]+d[1])
            if 0<=v[0]<14 and 0<=v[1]<20 and not G_[v] and gc+1<g.get(v,1e9): g[v]=gc+1; par[v]=u; heapq.heappush(pq,(gc+1+h(v),gc+1,v))
    path=[T]
    while path[-1]!=S: path.append(par[path[-1]])
    return seen,path
fig,axs=plt.subplots(1,2,figsize=(10,3.8)); res=[]
for ax,(nm,h) in zip(axs,[("Dijkstra (h = 0)",lambda v:0),("A* (h = Manhattan distance)",lambda v:abs(v[0]-T[0])+abs(v[1]-T[1]))]):
    seen,path=search(h); img=np.ones((14,20,3))
    for (r,c) in seen: img[r,c]=[0.8,0.88,0.95]
    img[G_==1]=[0.3,0.3,0.3]
    ax.imshow(img); ax.plot([p[1] for p in path],[p[0] for p in path],color=R1,lw=2.5)
    ax.plot(S[1],S[0],"o",color=G,ms=9); ax.plot(T[1],T[0],"*",color=O,ms=14); ax.set_xticks([]); ax.set_yticks([])
    ax.set_title(f"{nm}: {len(seen)} cells expanded, path {len(path)-1}",fontsize=10); res.append((len(seen),len(path)-1))
save(fig,"astar_vs_dijkstra.png",f"Shortest path on a grid with walls (dark), start green and goal orange. Both find a path of length {res[0][1]}, but Dijkstra expands {res[0][0]} cells (light blue) in every direction, while A* with the Manhattan-distance heuristic expands only {res[1][0]}, because f = g + h steers it towards the goal.")

# knapsack
wts=[1,3,4,5]; vals=[1,4,5,7]; W=7; dp=np.zeros((5,W+1),int)
for i in range(1,5):
    for w in range(W+1):
        dp[i,w]=dp[i-1,w]
        if wts[i-1]<=w: dp[i,w]=max(dp[i,w],dp[i-1,w-wts[i-1]]+vals[i-1])
fig,ax=plt.subplots(figsize=(6,3.4)); ax.imshow(dp,cmap="Blues",vmin=0,vmax=dp.max()*1.6)
for i in range(5):
    for w in range(W+1): ax.text(w,i,str(dp[i,w]),ha="center",va="center",fontsize=10,color=R1 if (i,w)==(4,W) else "k",fontweight="bold" if (i,w)==(4,W) else None)
ax.set_xticks(range(W+1)); ax.set_xlabel("capacity w"); ax.set_yticks(range(5)); ax.set_yticklabels(["no items"]+[f"+ item {i} (w{wts[i-1]}, v{vals[i-1]})" for i in range(1,5)],fontsize=8.5)
ax.set_title(f"0/1 knapsack table, W = {W}: best value {dp[4,W]}",fontsize=10.5)
save(fig,"knapsack_table.png",f"0/1 knapsack DP table for weights {wts}, values {vals} and capacity {W}: cell [i][w] is the best value using the first i items within capacity w, either skipping item i or taking it, max(dp[i−1][w], dp[i−1][w − wᵢ] + vᵢ). The answer is {dp[4,W]} (items of weight 3 and 4).")

# LCS substring
s1,s2="ABABC","BABCA"; D=np.zeros((len(s1),len(s2)),int)
for i in range(len(s1)):
    for j in range(len(s2)):
        if s1[i]==s2[j]: D[i,j]=1+(D[i-1,j-1] if i and j else 0)
bi,bj=np.unravel_index(D.argmax(),D.shape)
fig,ax=plt.subplots(figsize=(4.6,4)); ax.imshow(D,cmap="Greens",vmin=0,vmax=D.max()*1.5)
for i in range(len(s1)):
    for j in range(len(s2)): ax.text(j,i,str(D[i,j]),ha="center",va="center",fontweight="bold" if (i-bi)==(j-bj) and 0<=bi-i<D.max() else None)
ax.set_xticks(range(len(s2))); ax.set_xticklabels(list(s2)); ax.set_yticks(range(len(s1))); ax.set_yticklabels(list(s1))
L=D.max(); sub=s1[bi-L+1:bi+1]; ax.set_title(f'longest common substring "{sub}" (length {L})',fontsize=10)
save(fig,"lcs_substring_table.png",f'Longest common substring of "{s1}" and "{s2}": dp[i][j] is the length of the common substring ending at both characters — 1 + the diagonal value on a match, otherwise 0. The largest entry, {L}, ends the answer "{sub}" (its diagonal run is in bold).')

# coin change dp
coins=[1,3,4]; tgt=6; dpc=[0]+[math.inf]*tgt; how=[None]*(tgt+1)
for x in range(1,tgt+1):
    for c in coins:
        if c<=x and dpc[x-c]+1<dpc[x]: dpc[x]=dpc[x-c]+1; how[x]=c
fig,ax=plt.subplots(figsize=(6.4,2.4))
for x in range(tgt+1):
    ax.add_patch(Rectangle((x,0),0.9,0.8,fc=HI if x==tgt else "#eef3f8",ec=C)); ax.text(x+0.45,0.4,str(dpc[x]),ha="center",va="center",fontsize=12); ax.text(x+0.45,-0.3,f"x={x}",ha="center",fontsize=8.5,color=GR)
x=tgt
while x>0: c=how[x]; ax.annotate("",xy=(x-c+0.45,0.85),xytext=(x+0.45,0.85),arrowprops=dict(arrowstyle="->",color=R1,connectionstyle="arc3,rad=0.4")); ax.text(x+0.45-c/2,1.45,f"−{c}",color=R1,ha="center",fontsize=9); x-=c
ax.set_xlim(-0.2,tgt+1); ax.set_ylim(-0.6,1.9); ax.axis("off"); ax.set_title(f"dp[x] = min coins for x, coins {coins}",fontsize=10)
save(fig,"coin_change_dp.png",f"Minimum coin change with coins {coins} and target {tgt}: dp[x] = 1 + min over coins of dp[x − coin], starting from dp[0] = 0. dp[6] = {dpc[tgt]}, and following the choices back (red arrows) gives 3 + 3; greedy would take 4 + 1 + 1, three coins.")

# house robber
v=[2,7,9,3,1]; best=[]
for i,x in enumerate(v): best.append(max(best[i-1] if i else 0,(best[i-2] if i>1 else 0)+x))
fig,ax=plt.subplots(figsize=(5.4,2.4)); ax.axis("off")
take=[];i=len(v)-1
while i>=0:
    if (best[i-1] if i else 0)==best[i]: i-=1
    else: take.append(i); i-=2
for k,x in enumerate(v):
    ax.add_patch(Rectangle((k,0.9),0.9,0.8,fc=SOR if k in take else "#eef3f8",ec=C)); ax.text(k+0.45,1.3,str(x),ha="center",va="center",fontsize=12)
    ax.add_patch(Rectangle((k,0),0.9,0.7,fc="#fff",ec=GR)); ax.text(k+0.45,0.35,str(best[k]),ha="center",va="center",fontsize=11)
ax.text(-0.15,1.3,"house",ha="right",va="center",fontsize=9); ax.text(-0.15,0.35,"best",ha="right",va="center",fontsize=9)
ax.set_xlim(-1,5.2); ax.set_ylim(-0.2,1.9)
save(fig,"house_robber.png",f"House robber on {v}: best[i] = max(best[i − 1], best[i − 2] + value[i]). The last entry, {best[-1]}, comes from robbing the green houses ({' + '.join(str(v[k]) for k in sorted(take))}), never two neighbours.")

# subsets & permutations trees
def tree_plot(ax,root_label,children_fn,title,leafcol=SOR):
    levels=[[("",root_label)]]
    while True:
        nxt=[]
        for pth,lab in levels[-1]:
            for c in children_fn(pth): nxt.append(c)
        if not nxt: break
        levels.append(nxt)
    pos={}
    for d,lv in enumerate(levels):
        for k,(pth,lab) in enumerate(lv): pos[(d,pth)]=((k+0.5)/len(lv),-d)
    for d in range(1,len(levels)):
        for pth,lab in levels[d]:
            par=pth[:-1] if d>0 else ""
            # find parent key
            for (dd,pp) in pos:
                if dd==d-1 and pth.startswith(pp) and len(pp)==len(pth)-1: ax.plot(*np.c_[pos[(dd,pp)],pos[(d,pth)]],color=GR,lw=0.9,zorder=1)
    for d,lv in enumerate(levels):
        for pth,lab in lv:
            x,y=pos[(d,pth)]; leaf=d==len(levels)-1
            ax.text(x,y,lab,ha="center",va="center",fontsize=8.5 if leaf else 9,bbox=dict(boxstyle="round,pad=0.25",fc=leafcol if leaf else "#eef3f8",ec=C,lw=0.8),zorder=2)
    ax.set_xlim(0,1); ax.set_ylim(-len(levels)+0.5,0.5); ax.axis("off"); ax.set_title(title,fontsize=10.5)
    return len(levels[-1])
els=[1,2,3]
def sub_children(pth):
    d=len(pth)
    if d==3: return []
    out=[]
    for ch in ("1","0"):
        p=pth+ch; chosen=[str(els[i]) for i,b in enumerate(p) if b=="1"]
        out.append((p,"{"+",".join(chosen)+"}"))
    return out
fig,ax=plt.subplots(figsize=(8.5,3.2)); nl=tree_plot(ax,"{}",sub_children,"subsets of {1, 2, 3}: include (left) or exclude (right) each element")
save(fig,"subsets_tree.png",f"Backtracking tree for the subsets of {{1, 2, 3}}: at depth k the code decides whether to include element k, so there are 2³ = {nl} leaves, one per subset.")
def perm_children(pth):
    used=[int(c) for c in pth]
    if len(used)==3: return []
    return [(pth+str(x),"".join(pth+str(x)) if len(pth)==2 else ",".join(list(pth+str(x)))) for x in els if x not in used]
fig,ax=plt.subplots(figsize=(8.5,3.2)); nl=tree_plot(ax,"[ ]",perm_children,"permutations of [1, 2, 3]: choose an unused element for each position")
save(fig,"permutations_tree.png",f"Backtracking tree for the permutations of [1, 2, 3]: the first position has 3 choices, the second 2, the last 1, so there are 3! = {nl} leaves. After each recursive call the choice is undone so the next branch can use that element.")

# flood fill
grid=np.array([[0,1,1,0,0,2],[1,1,0,0,2,2],[1,0,0,1,1,2],[0,0,1,1,0,0],[2,0,0,0,0,1]])
start=(1,2); old=grid[start]; new=grid.copy(); stack=[start]
while stack:
    r,c=stack.pop()
    if 0<=r<5 and 0<=c<6 and new[r,c]==old: new[r,c]=3; stack+= [(r+1,c),(r-1,c),(r,c+1),(r,c-1)]
cmap=matplotlib.colors.ListedColormap(["#eef3f8","#9dc3e6","#f4cccc",O])
fig,axs=plt.subplots(1,2,figsize=(7.5,3))
for ax,gr,t in [(axs[0],grid,"before: start cell ★, colour 0"),(axs[1],new,f"after: {int((new==3).sum())} connected cells filled")]:
    ax.imshow(gr,cmap=cmap,vmin=0,vmax=3)
    for r in range(5):
        for c in range(6): ax.text(c,r,str(gr[r,c]) if gr[r,c]!=3 else "new",ha="center",va="center",fontsize=9)
    ax.plot(start[1],start[0]-0.3,"*",color="k",ms=10); ax.set_xticks([]); ax.set_yticks([]); ax.set_title(t,fontsize=10)
save(fig,"flood_fill.png",f"Flood fill from the starred cell: every cell of the old colour (0) that is connected to it through up/down/left/right steps is recoloured ({int((new==3).sum())} cells). The 0 in the top-left corner keeps its colour: no up/down/left/right path of 0s connects it to the start (diagonal steps do not count).")

# slicing
s="PYTHON"
fig,ax=plt.subplots(figsize=(6,2.6)); ax.axis("off")
for k,ch in enumerate(s):
    ax.add_patch(Rectangle((k,0),1,1,fc=HI if 1<=k<4 else "#eef3f8",ec=C)); ax.text(k+0.5,0.5,ch,ha="center",va="center",fontsize=14)
    ax.text(k+0.5,1.25,str(k),ha="center",fontsize=9.5,color=C); ax.text(k+0.5,-0.35,str(k-len(s)),ha="center",fontsize=9.5,color=R1)
ax.text(-0.2,1.25,"index",ha="right",fontsize=9,color=C); ax.text(-0.2,-0.35,"negative",ha="right",fontsize=9,color=R1)
ax.text(6.3,0.75,f's[1:4] = "{s[1:4]}"',fontsize=10); ax.text(6.3,0.2,f's[::-1] = "{s[::-1]}"',fontsize=10)
ax.set_xlim(-1.8,9.2); ax.set_ylim(-0.7,1.6)
save(fig,"slicing_indices.png",'Slicing s[start:stop:step] on "PYTHON": start is included and stop excluded, so s[1:4] is "YTH" (pink). Negative indices count from the end (−1 is the last character), and step −1 walks backwards, so s[::-1] reverses the string.')

# ndarray axes
A_=np.arange(1,13).reshape(3,4)
fig,ax=plt.subplots(figsize=(6,3.4)); ax.axis("off")
for i in range(3):
    for j in range(4): ax.add_patch(Rectangle((j,-i),1,1,fc="#eef3f8",ec=C)); ax.text(j+0.5,-i+0.5,str(A_[i,j]),ha="center",va="center")
    ax.text(4.3,-i+0.5,str(A_[i].sum()),va="center",color=R1)
for j in range(4): ax.text(j+0.5,-2.45,str(A_[:,j].sum()),ha="center",color=G)
arrow(ax,(-0.4,1),(-0.4,-2),G,1.8); ax.text(-0.55,-0.5,"axis 0\n(rows, i)",ha="right",va="center",color=G,fontsize=9)
arrow(ax,(0,1.3),(4,1.3),R1,1.8); ax.text(2,1.5,"axis 1 (columns, j)",ha="center",color=R1,fontsize=9)
ax.text(4.9,-0.9,"arr.sum(axis=1)",color=R1,fontsize=9); ax.text(0,-3.1,"arr.sum(axis=0)",color=G,fontsize=9)
ax.set_xlim(-2.2,6.6); ax.set_ylim(-3.3,1.9)
save(fig,"ndarray_axes.png","A 3 × 4 NumPy array: arr[i, j] picks row i (axis 0) and column j (axis 1). Reducing along an axis collapses it: arr.sum(axis=0) gives one total per column (green), arr.sum(axis=1) one per row (red).")

# modular clock
fig,ax=plt.subplots(figsize=(4.4,4.4))
for v in range(12):
    th=np.pi/2-2*np.pi*v/12; ax.text(0.85*np.cos(th),0.85*np.sin(th),str(v),ha="center",va="center",fontsize=12,color=R1 if v in (9,2) else "k")
ax.add_patch(Circle((0,0),1,fill=False,color="#999"))
t0=np.pi/2-2*np.pi*9/12; tt=np.linspace(t0,t0-2*np.pi*5/12,100); ax.plot(0.62*np.cos(tt),0.62*np.sin(tt),color=C,lw=2)
ax.annotate("",xy=(0.62*np.cos(tt[-1]),0.62*np.sin(tt[-1])),xytext=(0.62*np.cos(tt[-3]),0.62*np.sin(tt[-3])),arrowprops=dict(arrowstyle="-|>",color=C))
ax.text(0,0,"9 + 5 = 14 ≡ 2 (mod 12)",ha="center",fontsize=10); clean(ax); ax.set_xlim(-1.1,1.1); ax.set_ylim(-1.1,1.1)
save(fig,"modular_clock.png","Modular arithmetic as a clock: counting 5 steps on from 9 on a 12-hour dial lands on 2, so 9 + 5 ≡ 2 (mod 12). Sums, differences and products can be reduced mod C at any step without changing the result mod C.")

# divisor pairs
n=36; pairs=[(a,n//a) for a in range(1,int(math.isqrt(n))+1) if n%a==0]
fig,ax=plt.subplots(figsize=(5.6,2.8))
for a,b in pairs: ax.plot([a,b],[1,0],color=C,lw=1.4); ax.plot(a,1,"o",color=G); ax.plot(b,0,"o",color=R1)
ax.axvline(6,color=GR,ls="--",lw=1); ax.text(6.4,0.85,"√36 = 6",color=GR)
ax.set_yticks([0,1]); ax.set_yticklabels(["b ≥ √n","a ≤ √n"]); ax.set_xticks([1,2,3,4,6,9,12,18,36]); ax.set_xlabel("divisor")
ax.set_title("divisor pairs a × b = 36",fontsize=10.5)
save(fig,"divisor_pairs.png",f"Why trial division can stop at √n: the divisors of 36 come in pairs a × b = 36 ({', '.join(f'{a}×{b}' for a,b in pairs)}), and in each pair the smaller one is at most √36 = 6. If no divisor up to √n is found, n is prime.")

# recurrence tree
fig,ax=plt.subplots(figsize=(7.5,3.6)); levels=4
for d in range(levels):
    k=2**d
    for i in range(k):
        x=(i+0.5)/k; ax.text(x,-d,"n" if d==0 else f"n/{k}",ha="center",va="center",fontsize=9 if d<3 else 8,bbox=dict(boxstyle="round,pad=0.2",fc="#eef3f8",ec=C,lw=0.8))
        if d: ax.plot([x,(i//2+0.5)/(k//2)],[-d+0.18,-d+0.82],color=GR,lw=0.8)
    ax.text(1.08,-d,f"level {d}: {k} × n/{k} = n" if d else "level 0: n",va="center",fontsize=9,color=R1)
ax.text(0.5,-levels+0.2,"⋮   log₂ n levels  →  T(n) = n log₂ n",ha="center",fontsize=10)
ax.set_xlim(0,1.5); ax.set_ylim(-levels,0.5); ax.axis("off")
save(fig,"recurrence_tree.png","Recursion tree for T(n) = 2T(n/2) + n (merge sort): level d has 2ᵈ subproblems of size n/2ᵈ, so every level costs n in total, and there are log₂ n levels. Summing gives T(n) = Θ(n log n).")

# top-down vs bottom-up
fig,axs=plt.subplots(1,2,figsize=(9.5,3.4))
ax=axs[0]; pos={5:(0.5,0),4:(0.3,-1),3:(0.15,-2),2:(0.07,-3),1:(0.02,-4)}
calls=[(5,4),(5,3),(4,3),(4,2),(3,2),(3,1),(2,1),(2,0)]
P2={5:(0.5,0),4:(0.32,-1),"3b":(0.7,-1),3:(0.2,-2),"2b":(0.45,-2),2:(0.1,-3),"1b":(0.3,-3),1:(0.03,-4),0:(0.17,-4)}
E2=[(5,4),(5,"3b"),(4,3),(4,"2b"),(3,2),(3,"1b"),(2,1),(2,0)]
for a,b in E2: ax.plot(*np.c_[P2[a],P2[b]],color=GR,lw=0.9,zorder=1)
for k,(x,y) in P2.items():
    memo=isinstance(k,str); ax.text(x,y,f"F{str(k)[0]}",ha="center",va="center",fontsize=9,bbox=dict(boxstyle="round,pad=0.25",fc="#fff2cc" if memo else "#eef3f8",ec=O if memo else C),zorder=2)
ax.text(0.55,-3.6,"yellow = answered from memo,\nno further calls",fontsize=9,color=O); ax.set_xlim(-0.05,1); ax.set_ylim(-4.5,0.5); ax.axis("off"); ax.set_title("top-down: recursion + memo",fontsize=10.5)
ax=axs[1]; fib=[0,1]; [fib.append(fib[-1]+fib[-2]) for _ in range(4)]
for k,v in enumerate(fib):
    ax.add_patch(Rectangle((k,0),0.9,0.8,fc=SOR,ec=C)); ax.text(k+0.45,0.4,str(v),ha="center",va="center",fontsize=12); ax.text(k+0.45,-0.3,f"F{k}",ha="center",fontsize=9,color=GR)
    if k>=2: ax.annotate("",xy=(k+0.45,0.85),xytext=(k-0.55,0.85),arrowprops=dict(arrowstyle="->",color=R1,connectionstyle="arc3,rad=-0.4"))
ax.set_xlim(-0.3,6.2); ax.set_ylim(-0.8,1.8); ax.axis("off"); ax.set_title("bottom-up: fill the table from F0",fontsize=10.5)
save(fig,"topdown_bottomup.png","The two DP styles for Fibonacci. Top-down starts at F5 and recurses, but each value is computed once and repeat requests (yellow) come from the memo, so the tree shrinks to a path. Bottom-up fills F0, F1, … in order, each entry from the two before it, with no recursion.")

# TSP simulated annealing
rng=np.random.default_rng(7); Pc=rng.uniform(0,10,(14,2))
def L(o): return sum(np.linalg.norm(Pc[o[i]]-Pc[o[(i+1)%len(o)]]) for i in range(len(o)))
o=list(rng.permutation(14)); L0=L(o); cur=o[:]; Lc=L0; best=cur[:]; Lb=Lc; Temp=10
for it in range(30000):
    i,j=sorted(rng.choice(14,2,replace=False)); cand=cur[:i]+cur[i:j+1][::-1]+cur[j+1:]; Ln=L(cand)
    if Ln<Lc or rng.random()<math.exp((Lc-Ln)/Temp): cur,Lc=cand,Ln
    if Lc<Lb: best,Lb=cur[:],Lc
    Temp*=0.9997
fig,axs=plt.subplots(1,2,figsize=(8.5,3.8))
for ax,oo,t in [(axs[0],o,f"random tour: length {L0:.1f}"),(axs[1],best,f"after simulated annealing: {Lb:.1f}")]:
    q=Pc[oo+[oo[0]]]; ax.plot(*q.T,"-",color=C if ax is axs[1] else GR,lw=1.5); ax.scatter(*Pc.T,color=R1,zorder=3,s=25); ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([]); ax.set_title(t,fontsize=10)
save(fig,"tsp_annealing.png",f"Travelling salesman on 14 random cities: a random round trip (length {L0:.1f}) and the tour found by simulated annealing with segment-reversal moves (length {Lb:.1f}). Early on, while the temperature is high, worse moves are sometimes accepted, which lets the search escape local minima.")

# median partition
A1=[1,3,8,9,15]; B1=[7,11,18,19,21,25]; m,n2=len(A1),len(B1); half=(m+n2+1)//2; lo,hi=0,m
while lo<=hi:
    i=(lo+hi)//2; j=half-i
    Al=A1[i-1] if i>0 else -math.inf; Ar=A1[i] if i<m else math.inf; Bl=B1[j-1] if j>0 else -math.inf; Br=B1[j] if j<n2 else math.inf
    if Al<=Br and Bl<=Ar: break
    if Al>Br: hi=i-1
    else: lo=i+1
med=max(Al,Bl) if (m+n2)%2 else (max(Al,Bl)+min(Ar,Br))/2
fig,ax=plt.subplots(figsize=(6.8,2.4)); ax.axis("off")
for r,(arr,cut,nm) in enumerate([(A1,i,"A"),(B1,j,"B")]):
    for k,v in enumerate(arr): ax.add_patch(Rectangle((k,-r*1.3),0.9,0.8,fc="#c6dbef" if k<cut else HI,ec=C)); ax.text(k+0.45,-r*1.3+0.4,str(v),ha="center",va="center")
    ax.plot([cut-0.05]*2,[-r*1.3-0.15,-r*1.3+0.95],color=R1,lw=2.5); ax.text(-0.3,-r*1.3+0.4,nm,ha="right",va="center")
ax.text(6.4,0.2,f"left parts: {half} values\nmax(left) = {max(Al,Bl)}, min(right) = {min(Ar,Br)}\nmedian = {med}",fontsize=9.5)
ax.set_xlim(-0.8,10.5); ax.set_ylim(-1.6,1.1)
save(fig,"median_partition.png",f"Median of two sorted arrays by partition: cut A after {i} values and B after {j}, so the left parts (blue) hold {half} of the {m+n2} values and every left value ≤ every right value (A_left ≤ B_right and B_left ≤ A_right). With an odd total the median is max(left) = {med}. Binary search on the cut in the shorter array takes O(log min(m, n)).")

# deque
fig,axs=plt.subplots(2,1,figsize=(6.4,3))
for ax,t,ops in [(axs[0],"deque: appendleft / popleft and append / pop are O(1)",True),(axs[1],"list.insert(0, x): every element shifts one place, O(n)",False)]:
    ax.axis("off"); ax.set_xlim(-2,8); ax.set_ylim(-0.5,1.3); ax.set_title(t,fontsize=9.5,loc="left")
    for k,v in enumerate([3,1,4,1,5]): ax.add_patch(Rectangle((1+k,0),0.95,0.8,fc="#eef3f8",ec=C)); ax.text(1.47+k,0.4,str(v),ha="center",va="center")
    if ops: arrow(ax,(-0.3,0.4),(0.9,0.4),G,2); arrow(ax,(6.1,0.4),(7.3,0.4),G,2); ax.text(-1.6,0.35,"left end",fontsize=9); ax.text(7.4,0.35,"right",fontsize=9)
    else:
        for k in range(5): ax.annotate("",xy=(2.2+k,1.05),xytext=(1.6+k,1.05),arrowprops=dict(arrowstyle="->",color=R1))
        arrow(ax,(-0.3,0.4),(0.9,0.4),R1,2)
save(fig,"deque_vs_list.png","A deque (double-ended queue) adds and removes at both ends in O(1). A Python list is O(1) only at the right end: list.insert(0, x) or list.pop(0) has to move every other element, O(n), which is why queues use collections.deque.")

# network layers
layers=[("Application","HTTP, DNS, SMTP",C),("Transport","TCP, UDP",G),("Network","IP, ICMP",O),("Link","Ethernet, Wi-Fi",R1)]
fig,ax=plt.subplots(figsize=(6,3.4)); ax.axis("off")
for k,(n_,ex,cc) in enumerate(layers):
    ax.add_patch(FancyBboxPatch((0,-k),5.2,0.8,boxstyle="round,pad=0.03",fc=cc,alpha=0.25,ec=cc)); ax.text(0.2,-k+0.4,n_,va="center",fontsize=11); ax.text(5.0,-k+0.4,ex,va="center",ha="right",fontsize=9.5)
ax.text(5.5,0.4,"HTTPS = HTTP over TLS",fontsize=9); ax.text(5.5,-0.6,"reliable stream / datagrams",fontsize=9); ax.text(5.5,-1.6,"addressing, routing",fontsize=9); ax.text(5.5,-2.6,"one hop on a local link",fontsize=9)
arrow(ax,(-0.4,0.6),(-0.4,-2.8),GR,1.5); ax.text(-0.55,-1.1,"data is wrapped\nin each layer's header",ha="right",va="center",fontsize=8.5,color=GR)
ax.set_xlim(-2.4,8.4); ax.set_ylim(-3.2,1)
save(fig,"network_layers.png","The Internet protocol stack in four layers (the OSI model splits them into seven): each layer uses the service of the one below and adds its own header on the way down. HTTPS is HTTP carried over TLS, which runs on TCP, over IP, over Ethernet or Wi-Fi.")
json.dump(CAPS,open("/tmp/caps_prog2.json","w"),ensure_ascii=False); print(len(CAPS))
