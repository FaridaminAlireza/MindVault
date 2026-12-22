import json, math, os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"common.py")).read())

# half-edge
fig,ax=plt.subplots(figsize=(6.2,4.4))
V=np.array([[0,0],[3,0],[1.5,2.4],[1.6,-2.3]])
def he(a,b,col,lab=None,side=1,lw=1.8):
    p,q=V[a],V[b]; d=q-p; n=np.array([-d[1],d[0]])/np.linalg.norm(d)*0.13*side
    s=p+0.12*d+n; e=p+0.88*d+n; arrow(ax,s,e,col,lw,13)
    if lab: m=(s+e)/2+n*2.2; ax.text(*m,lab,color=col,fontsize=9.5,ha="center",va="center")
for f in ([0,1,2],[0,3,1]): ax.add_patch(Polygon(V[f],color="#eef3f8",ec="#999",lw=1))
he(0,1,R1,"h",1,2.5); he(1,0,P,"twin(h)",1,2.5)
he(1,2,C,None,1); ax.text(2.55,1.35,"next(h)",color=C,fontsize=9.5); he(2,0,C,"",1)
he(0,3,GR,None,1,1.2); he(3,1,GR,None,1,1.2)
ax.text(1.2,0.75,"face(h)",ha="center",fontsize=10,color=C); ax.text(1.55,-0.85,"face(twin)",ha="center",fontsize=10,color=P)
for i,p in enumerate(V): dot(ax,p,f"v{i}",(0.08,0.05) if i!=3 else (0.1,-0.15))
ax.text(-0.12,0.0,"origin(h) = v0",fontsize=9.5,color=R1,ha="right",va="center")
clean(ax); ax.set_xlim(-1.7,3.6); ax.set_ylim(-2.6,2.7)
save(fig,"halfedge.png","Half-edge data structure: the edge v0–v1 is split into two directed half-edges, h (inside the upper face) and its twin (inside the lower face). Each half-edge stores its origin vertex, its twin, the next half-edge around its face and that face, so walking around a face or a vertex takes constant time per step.")

# marching squares
fig,axs=plt.subplots(1,2,figsize=(9.5,4.6))
n=9; xs=np.linspace(-1,1,n); X,Y=np.meshgrid(xs,xs); F=X**2+Y**2-0.55
ax=axs[0]
for i in range(n): ax.plot([xs[0],xs[-1]],[xs[i]]*2,color="#ddd",lw=0.8); ax.plot([xs[i]]*2,[xs[0],xs[-1]],color="#ddd",lw=0.8)
ax.scatter(X[F<0],Y[F<0],color=C,s=18,zorder=3,label="inside (f < 0)"); ax.scatter(X[F>=0],Y[F>=0],facecolor="w",edgecolor=GR,s=18,zorder=3,label="outside (f ≥ 0)")
segs=[]
def interp(p,q,fp,fq): t=fp/(fp-fq); return p+t*(q-p)
for i in range(n-1):
    for j in range(n-1):
        cs=[(j,i),(j,i+1),(j+1,i+1),(j+1,i)]
        pts=[]
        for k in range(4):
            a_,b_=cs[k],cs[(k+1)%4]; fa,fb=F[a_[1],a_[0]],F[b_[1],b_[0]]
            if (fa<0)!=(fb<0): pts.append(interp(np.array([xs[a_[0]],xs[a_[1]]]),np.array([xs[b_[0]],xs[b_[1]]]),fa,fb))
        if len(pts)==2: segs.append(pts)
for s_ in segs: ax.plot(*np.array(s_).T,color=R1,lw=2)
t=np.linspace(0,2*np.pi,200); ax.plot(np.sqrt(0.55)*np.cos(t),np.sqrt(0.55)*np.sin(t),color=G,lw=1,ls=":",label="true curve")
ax.legend(frameon=False,fontsize=8.5,loc="upper center",bbox_to_anchor=(0.5,-0.02),ncol=3); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("Signs at grid corners → line pieces",fontsize=10.5)
ax=axs[1]; ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(0,3.2); ax.set_ylim(-0.2,2.6)
def cell(ox,oy,signs,title):
    sq=np.array([[0,0],[1,0],[1,1],[0,1]])+[ox,oy]; ax.add_patch(Polygon(sq,fill=False,color="k",lw=1.2))
    for k,s_ in enumerate(signs): ax.scatter(*sq[k],s=40,color=C if s_ else "w",edgecolor="k",zorder=3)
    mids={(0,1):[0.5,0],(1,2):[1,0.5],(2,3):[0.5,1],(3,0):[0,0.5]}
    cr=[mids[e] for e in mids if signs[e[0]]!=signs[e[1]]]
    for a_ in range(0,len(cr),2): ax.plot(*np.array(cr[a_:a_+2]+np.array([ox,oy])).T,color=R1,lw=2)
    ax.text(ox+0.5,oy-0.17,title,ha="center",fontsize=9)
cell(0.1,1.4,[1,0,0,0],"1 corner in"); cell(1.6,1.4,[1,1,0,0],"2 adjacent in")
cell(0.1,0.15,[0,0,0,0],"none in: no line"); cell(1.6,0.15,[1,1,1,0],"3 corners in")
ax.set_title("A few of the 16 square cases",fontsize=10.5)
save(fig,"marching_squares.png",f"Marching squares, the 2D version of marching cubes, on f(x, y) = x² + y² − 0.55: the signs of f at the corners of each cell pick one of 16 cases, and linear interpolation along the crossed edges places the line pieces. Marching cubes does the same with the 8 corners of a cube (256 cases) and outputs triangles.")

# SDF
fig,ax=plt.subplots(figsize=(5.4,4.6)); g=np.linspace(-2,2,400); X,Y=np.meshgrid(g,g)
d1=np.sqrt((X+0.4)**2+Y**2)-0.9; q=np.abs(np.c_[X.ravel()-0.7,Y.ravel()-0.3])-[0.5,0.7]
d2=(np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(np.max(q,axis=1),0)).reshape(X.shape); D=np.minimum(d1,d2)
im=ax.contourf(X,Y,D,levels=np.linspace(-0.9,1.6,26),cmap="RdBu_r",norm=matplotlib.colors.TwoSlopeNorm(0,-0.9,1.6))
ax.contour(X,Y,D,levels=np.arange(-0.75,1.6,0.25),colors="k",linewidths=0.4,alpha=0.5); ax.contour(X,Y,D,levels=[0],colors="k",linewidths=2.2)
cb=plt.colorbar(im,ax=ax,shrink=0.85); cb.set_label("signed distance"); cb.set_ticks([-0.8,-0.4,0,0.4,0.8,1.2,1.6])
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([]); ax.set_title("SDF of a disc ∪ box: surface = zero level set",fontsize=10.5)
save(fig,"distance_field.png","Signed distance field of the union of a disc and a box (union = pointwise minimum of the two SDFs). Values are negative inside (blue), positive outside (red); thin lines are level sets 0.25 apart, and the thick line, the zero level set, is the shape's boundary.")

# CSG
fig,axs=plt.subplots(1,3,figsize=(9,3.2)); g=np.linspace(-1.6,1.6,500); X,Y=np.meshgrid(g,g)
A_=(X+0.35)**2+Y**2<0.8; B_=(np.abs(X-0.45)<0.65)&(np.abs(Y)<0.65)
for ax,Mk,t in zip(axs,[A_|B_,A_&B_,A_&~B_],["union A ∪ B","intersection A ∩ B","difference A − B"]):
    ax.imshow(Mk,extent=[-1.6,1.6,-1.6,1.6],origin="lower",cmap=matplotlib.colors.ListedColormap(["white",LB]))
    tt=np.linspace(0,2*np.pi,200); ax.plot(-0.35+np.sqrt(0.8)*np.cos(tt),np.sqrt(0.8)*np.sin(tt),color=C,lw=1,ls="--")
    ax.add_patch(Rectangle((-0.2,-0.65),1.3,1.3,fill=False,color=R1,lw=1,ls="--")); ax.set_title(t,fontsize=10.5); ax.axis("off")
axs[0].text(-1.5,1.3,"A: disc",color=C,fontsize=9); axs[0].text(0.5,1.3,"B: square",color=R1,fontsize=9)
save(fig,"csg.png","Constructive solid geometry in 2D: the same two primitives, a disc A and a square B, combined by union, intersection and difference. In 3D the primitives are solids (spheres, boxes, cylinders) and a CSG tree applies these operations in sequence.")

# trilinear
fig=plt.figure(figsize=(5.4,4.8)); ax=fig.add_subplot(projection="3d")
cr=np.array([[i,j,k] for k in (0,1) for j in (0,1) for i in (0,1)])
for a_ in range(8):
    for b_ in range(a_+1,8):
        if np.sum(np.abs(cr[a_]-cr[b_]))==1: ax.plot(*np.c_[cr[a_],cr[b_]],color="#999",lw=1)
x_,y_,z_=0.35,0.6,0.7
ax.scatter(*cr.T,color="k",s=25)
xp=np.array([[x_,j,k] for k in (0,1) for j in (0,1)]); ax.scatter(*xp.T,color=R1,s=30)
for j in (0,1):
    for k in (0,1): ax.plot([0,1],[j,j],[k,k],color=R1,lw=1.8)
yp=np.array([[x_,y_,k] for k in (0,1)]); ax.scatter(*yp.T,color=G,s=35)
for k in (0,1): ax.plot([x_,x_],[0,1],[k,k],color=G,lw=1.8)
ax.plot([x_,x_],[y_,y_],[0,1],color=C,lw=2); ax.scatter(x_,y_,z_,color=C,s=70,marker="*")
ax.text(x_+0.05,y_,z_+0.08,"p",color=C,fontsize=12)
ax.text(1.05,0,0,"c₁₀₀",fontsize=8); ax.text(0,0,-0.12,"c₀₀₀",fontsize=8); ax.text(1,1,1.06,"c₁₁₁",fontsize=8)
ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("z"); ax.tick_params(labelsize=7); ax.view_init(20,-60)
ax.set_title("4 lerps in x  →  2 in y  →  1 in z",fontsize=10.5)
save(fig,"trilinear.png","Trilinear interpolation inside a voxel: interpolate along x on the four x-edges (red points), then along y between those pairs (green points), then once along z to reach p. Seven linear interpolations in all, using the 8 corner values.")

# principal curvatures
fig=plt.figure(figsize=(5.6,4.6)); ax=fig.add_subplot(projection="3d")
u=np.linspace(-1,1,40); U,Vv=np.meshgrid(u,u); Z=(U**2-Vv**2)/2
ax.plot_surface(U,Vv,Z,cmap="RdBu_r",alpha=0.7,lw=0)
ax.plot(u,0*u,u**2/2,color=R1,lw=3,label="κ₁ = +1 (curves up)"); ax.plot(0*u,u,-u**2/2,color=C,lw=3,label="κ₂ = −1 (curves down)")
ax.quiver(0,0,0,0,0,0.6,color="k",lw=1.5); ax.text(0,0,0.65,"n",fontsize=11)
ax.legend(frameon=False,fontsize=9,loc="upper left"); ax.tick_params(labelsize=7); ax.view_init(25,-50)
ax.set_title("Saddle z = (x² − y²)/2 at the origin",fontsize=10.5)
save(fig,"principal_curvatures.png","Principal curvatures of the saddle z = (x² − y²)/2 at the origin: normal sections in the x direction curve up with κ₁ = +1 and in the y direction curve down with κ₂ = −1. They are the largest and smallest normal curvatures, the principal directions are perpendicular, and the Gaussian curvature κ₁κ₂ = −1 is negative.")

# SVM
from itertools import product
rng=np.random.default_rng(1); A1=rng.normal([-1.5,-1],0.55,(25,2)); B1=rng.normal([1.4,1.2],0.55,(25,2))
Xd=np.r_[A1,B1]; yd=np.r_[-np.ones(25),np.ones(25)]
best=None
def consider(wd,b0):
    global best
    m=yd*(Xd@wd+b0)
    if m.min()<=0: return
    sc=m.min(); w_,b_=wd/sc,b0/sc; mg=2/np.linalg.norm(w_)
    if best is None or mg>best[0]: best=(mg,w_,b_)
for p in A1:
    for q in B1:
        wd=q-p; consider(wd,-wd@(p+q)/2)
for S,T,sg in [(A1,B1,1),(B1,A1,-1)]:
    for i in range(len(S)):
        for j in range(i+1,len(S)):
            d=S[j]-S[i]; n=np.array([-d[1],d[0]])
            for t in T:
                if (t-S[i])@n<0: nn=-n
                else: nn=n
                # line through S[i],S[j] at -1 (for S class A) and parallel through t; hyperplane midway
                off=(t-S[i])@nn/2; wd=nn*sg; b0=-(S[i]@nn+off)*sg
                consider(wd,b0)
_,w,b=best
marg=2/np.linalg.norm(w)
fig,ax=plt.subplots(figsize=(5.6,4.6)); xx=np.linspace(-3.5,3.5,2)
for off,ls in [(0,"-"),(1,"--"),(-1,"--")]: ax.plot(xx,(off-b-w[0]*xx)/w[1],color="k",ls=ls,lw=1.6 if off==0 else 1)
sv=np.abs(yd*(Xd@w+b)-1)<1e-3
ax.scatter(*A1.T,color=C,s=22,label="class −1"); ax.scatter(*B1.T,color=R1,marker="s",s=22,label="class +1")
ax.scatter(*Xd[sv].T,facecolor="none",edgecolor="k",s=130,lw=1.4,label="support vectors")
ax.set_title(f"w·x + b = 0 (solid) and ±1 (dashed);  margin 2/‖w‖ = {marg:.2f}",fontsize=10)
ax.set_xlim(-3.5,3.5); ax.set_ylim(-3,3.2); ax.set_aspect("equal"); ax.legend(frameon=False,fontsize=9,loc="lower left"); ax.set_xticks([]); ax.set_yticks([])
save(fig,"svm_margin.png",f"Hard-margin SVM on two separable classes (50 points): the solid line is the separating hyperplane w·x + b = 0 and the dashed lines are w·x + b = ±1. Only the {int(sv.sum())} circled support vectors touch the margin; the margin width is 2/‖w‖ = {marg:.2f}.")

# RBF
fig,ax=plt.subplots(figsize=(6,3.6)); d=np.linspace(0,4,300)
for gm,col in [(0.1,G),(1,C),(10,R1)]: ax.plot(d,np.exp(-gm*d**2),color=col,lw=2,label=f"γ = {gm}")
ax.set_xlabel("distance ‖x − x′‖"); ax.set_ylabel("K(x, x′) = exp(−γ‖x − x′‖²)"); ax.legend(frameon=False); ax.set_ylim(0,1.05)
save(fig,"rbf_kernel.png","The RBF (Gaussian) kernel as a function of distance: similarity is 1 for identical points and falls to 0 with distance. Large γ makes it fall fast (each point influences only its close neighbours, risking overfitting); small γ makes it smooth and wide.")

# kernel trick
fig,axs=plt.subplots(1,2,figsize=(9,3.6))
xin=np.array([-0.8,-0.5,-0.2,0.1,0.4,0.7]); xout=np.array([-2.4,-2.0,-1.6,1.5,1.9,2.3])
ax=axs[0]; ax.scatter(xin,0*xin,color=C,s=40,label="class A"); ax.scatter(xout,0*xout,color=R1,marker="s",s=40,label="class B")
ax.set_yticks([]); ax.set_xlabel("x"); ax.set_title("1D: no single threshold separates them",fontsize=10.5); ax.legend(frameon=False,fontsize=9); ax.spines["left"].set_visible(False); ax.set_ylim(-1,1)
ax=axs[1]; ax.scatter(xin,xin**2,color=C,s=40); ax.scatter(xout,xout**2,color=R1,marker="s",s=40)
ax.axhline(1.6,color="k",ls="--",lw=1.2); ax.text(-2.5,1.8,"x² = 1.6",fontsize=9.5)
ax.set_xlabel("x"); ax.set_ylabel("x²"); ax.set_title("map φ(x) = (x, x²): a line separates them",fontsize=10.5)
save(fig,"kernel_trick.png","Why kernels help: points that no threshold separates in 1D become linearly separable after the feature map φ(x) = (x, x²). The kernel trick computes inner products φ(x)·φ(x′) = K(x, x′) without building φ explicitly, here K(x, x′) = xx′ + x²x′².")

# log transform
c=255/math.log(256); r=np.arange(256)
fig,ax=plt.subplots(figsize=(5,4)); ax.plot(r,c*np.log1p(r),color=C,lw=2,label="s = c·ln(1 + r)"); ax.plot(r,r,color=GR,ls="--",lw=1,label="identity s = r")
for rv in (10,100):
    sv_=c*math.log1p(rv); ax.plot([rv,rv],[0,sv_],color=R1,lw=0.8,ls=":"); ax.plot([0,rv],[sv_,sv_],color=R1,lw=0.8,ls=":"); ax.text(rv+4,sv_-14,f"{rv} → {sv_:.0f}",color=R1,fontsize=9.5)
ax.set_xlabel("input intensity r"); ax.set_ylabel("output intensity s"); ax.set_xlim(0,255); ax.set_ylim(0,260); ax.legend(frameon=False,loc="lower right")
save(fig,"log_transform.png",f"Log transform for dynamic range compression on 8-bit values, with c = 255/ln 256 ≈ {c:.1f} so that 255 maps to 255: dark values are stretched (10 → {c*math.log1p(10):.0f}) and bright values squeezed together (100 → {c*math.log1p(100):.0f}).")

# circular conv
f_=np.array([1,2,3,2,1,0,0,0],float)[:5]; h_=np.array([1,1,1],float)
lin=np.convolve(f_,h_); N=5
circ=np.real(np.fft.ifft(np.fft.fft(f_,N)*np.fft.fft(h_,N))); P_=len(f_)+len(h_)-1
pad=np.real(np.fft.ifft(np.fft.fft(f_,P_)*np.fft.fft(h_,P_)))
fig,axs=plt.subplots(1,3,figsize=(10,3),sharey=True)
for ax,y,t,col in [(axs[0],lin,f"linear f * h (length {len(lin)})",C),(axs[1],circ,f"DFT size N = {N}: circular",R1),(axs[2],pad,f"zero-padded to P = {P_}",G)]:
    ax.bar(range(len(y)),y,color=col,width=0.6); ax.set_title(t,fontsize=10); ax.set_xticks(range(len(y)))
    for i,v in enumerate(y): ax.text(i,v+0.15,f"{v:.0f}",ha="center",fontsize=8.5)
axs[1].text(0.2,7.8,"tail wraps onto start",color=R1,fontsize=9); axs[0].set_ylim(0,8.3)
save(fig,"circular_convolution.png",f"Convolving f = (1, 2, 3, 2, 1) with h = (1, 1, 1). Multiplying DFTs of length N = 5 gives circular convolution: the last two values of the linear result (3 and 1) wrap around and add onto the first two, giving {circ[0]:.0f} and {circ[1]:.0f} instead of 1 and 3. Zero-padding both to P = 5 + 3 − 1 = 7 makes the DFT result equal the linear convolution.")
json.dump(CAPS,open("/tmp/caps_applied.json","w"),ensure_ascii=False); print(len(CAPS))
