import json, math, os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"common.py")).read())
PU="#7a4fa0"
# parametric arc length
t=np.linspace(0,2*np.pi,2000); X=t; Y=np.sin(t); Lex=np.sum(np.hypot(np.diff(X),np.diff(Y)))
fig,ax=plt.subplots(figsize=(6.4,3.2)); ax.plot(X,Y,color="k",lw=2.5,label=f"r(t) = (t, sin t), length {Lex:.3f}")
for n,col in [(4,R1),(8,C)]:
    tt=np.linspace(0,2*np.pi,n+1); Ln=np.sum(np.hypot(np.diff(tt),np.diff(np.sin(tt)))); ax.plot(tt,np.sin(tt),"o-",color=col,lw=1.3,ms=4,label=f"{n} segments: {Ln:.3f}")
ax.legend(frameon=False,fontsize=9,loc="lower left"); ax.set_xlabel("x"); ax.set_ylabel("y")
save(fig,"parametric_arc_length.png",f"Arc length as the limit of polygon lengths for r(t) = (t, sin t), 0 ≤ t ≤ 2π: inscribed polygons with 4 and 8 segments are always shorter than the curve and approach its length L = ∫ |r′(t)| dt = {Lex:.3f}.")

# surface patch
fig=plt.figure(figsize=(9,4)); ax=fig.add_subplot(1,2,1)
for k in np.linspace(0,1,6): ax.plot([0,1],[k,k],color="#ccc",lw=0.8); ax.plot([k,k],[0,1],color="#ccc",lw=0.8)
ax.add_patch(Rectangle((0.4,0.4),0.2,0.2,color=O,alpha=0.8)); ax.text(0.5,0.32,"du",ha="center"); ax.text(0.33,0.5,"dv",va="center")
ax.set_aspect("equal"); ax.set_xlabel("u"); ax.set_ylabel("v"); ax.set_title("parameter domain",fontsize=10.5)
ax=fig.add_subplot(1,2,2,projection="3d"); u=np.linspace(-1,1,6); U,V=np.meshgrid(u,u); Z=0.5*(U**2+V**2)
ax.plot_wireframe(U,V,Z,color="#aaa",lw=0.8)
u0,v0,d=-0.2,-0.2,0.4; ax.plot_surface(*np.meshgrid(np.linspace(u0,u0+d,5),np.linspace(v0,v0+d,5)),0.5*(np.meshgrid(np.linspace(u0,u0+d,5),np.linspace(v0,v0+d,5))[0]**2+np.meshgrid(np.linspace(u0,u0+d,5),np.linspace(v0,v0+d,5))[1]**2),color=O,alpha=0.9)
p0=np.array([u0,v0,0.5*(u0**2+v0**2)]); xu=np.array([1,0,u0])*0.7; xv=np.array([0,1,v0])*0.7
ax.quiver(*p0,*xu,color=R1,lw=2); ax.quiver(*p0,*xv,color=C,lw=2); ax.text(*(p0+xu*1.1),"xᵤ du",color=R1); ax.text(*(p0+xv*1.1),"xᵥ dv",color=C)
ax.set_title("dA = |xᵤ × xᵥ| du dv = √(EG − F²) du dv",fontsize=10); ax.tick_params(labelsize=7); ax.view_init(30,-60)
save(fig,"surface_patch_area.png","Area of a parametric surface: a small rectangle du × dv in the parameter domain maps to a nearly flat patch spanned by xᵤ du and xᵥ dv, whose area is the cross-product length |xᵤ × xᵥ| du dv = √(EG − F²) du dv, with E, F, G from the first fundamental form.")

# conformal map z^2
fig,axs=plt.subplots(1,2,figsize=(9,4))
us=np.linspace(0.4,1.4,6); vs=np.linspace(0.2,1.2,6); s=np.linspace(0,1,100)
for ax,f,title in [(axs[0],lambda z:z,"z-plane: square grid"),(axs[1],lambda z:z**2,"w = z²: curved grid, right angles kept")]:
    for u0 in us: w=f(u0+1j*(vs[0]+s*(vs[-1]-vs[0]))); ax.plot(w.real,w.imag,color=C,lw=1.2)
    for v0 in vs: w=f(us[0]+s*(us[-1]-us[0])+1j*v0); ax.plot(w.real,w.imag,color=R1,lw=1.2)
    ax.set_aspect("equal"); ax.set_title(title,fontsize=10.5)
save(fig,"conformal_map.png","A conformal map, w = z²: straight grid lines become curves, but wherever they cross they still meet at right angles. Locally the map is a rotation plus a uniform scaling by f′(z) = 2z, which is exactly what the Cauchy–Riemann equations require.")

# tutte
n=6; pts={}; idx=0
gx,gy=np.meshgrid(np.arange(n),np.arange(n)); V=np.c_[gx.ravel(),gy.ravel()].astype(float)
tris=[]
for i in range(n-1):
    for j in range(n-1):
        a=i*n+j; tris+=[(a,a+1,a+n+1),(a,a+n+1,a+n)]
bnd=[k for k in range(n*n) if V[k,0] in (0,n-1) or V[k,1] in (0,n-1)]
cen=V.mean(0); angs=np.arctan2(V[bnd,1]-cen[1],V[bnd,0]-cen[0]); order=[b for _,b in sorted(zip(angs,bnd))]
U=np.random.default_rng(2).uniform(-0.8,0.8,V.shape)
for k,b in enumerate(order): th=2*np.pi*k/len(order); U[b]=[np.cos(th),np.sin(th)]
nb={k:set() for k in range(n*n)}
for a,b,c in tris:
    for x,y in [(a,b),(b,c),(c,a)]: nb[x].add(y); nb[y].add(x)
U0=U.copy(); inner=[k for k in range(n*n) if k not in bnd]
for _ in range(500):
    for k in inner: U[k]=np.mean([U[m] for m in nb[k]],axis=0)
fig,axs=plt.subplots(1,2,figsize=(9,4.2))
for ax,P_,t in [(axs[0],U0,"start: boundary on a circle, interior scrambled"),(axs[1],U,"after: each interior vertex = average of neighbours")]:
    for a,b,c in tris: ax.add_patch(Polygon(P_[[a,b,c]],fill=False,ec="#888",lw=0.7))
    ax.scatter(*P_[inner].T,s=14,color=C,zorder=3); ax.scatter(*P_[bnd].T,s=14,color=R1,zorder=3); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(t,fontsize=10)
save(fig,"tutte_embedding.png","Tutte's embedding on a small triangulated disc: the boundary vertices (red) are pinned to a convex polygon, and every interior vertex (blue) is moved to the average of its neighbours, a linear system. Tutte's theorem guarantees the result has no flipped or overlapping triangles; mean value weights replace the plain average for better shapes.")

# mesh definitions
fig,axs=plt.subplots(1,3,figsize=(10,3.2))
ax=axs[0]; Vm=np.array([[0,0],[1.2,0],[2.2,0.4],[0.5,1],[1.6,1.2]]); F=[(0,1,3),(1,4,3),(1,2,4)]
for f in F: ax.add_patch(Polygon(Vm[list(f)],fc="#eef3f8",ec=C,lw=1.5))
ax.add_patch(Polygon(Vm[[1,4,3]],fc="#d9ead3",ec=C,lw=1.5)); ax.text(1.1,0.75,"face",ha="center",fontsize=9)
ax.plot(*Vm[[1,4]].T,color=R1,lw=3); ax.text(1.5,0.5,"edge",color=R1,fontsize=9)
ax.plot(*Vm[3],"o",color="k",ms=7); ax.text(0.3,1.08,"vertex",fontsize=9)
ax.set_title("manifold: each edge has ≤ 2 faces",fontsize=9.5); clean(ax)
ax=axs[1]; e0,e1=np.array([1,0]),np.array([1,1.4])
for q in ([0,0.8],[2,0.8],[1.6,0.2]): ax.add_patch(Polygon([e0,e1,q],fc=LB,ec=C,alpha=0.6))
ax.plot(*np.c_[e0,e1],color=R1,lw=3); ax.set_title("non-manifold edge: 3 faces",fontsize=9.5); clean(ax)
ax=axs[2]; c=np.array([1,0.7])
for q in ([[0,0],[0,1.4]],[[2,0],[2,1.4]]): ax.add_patch(Polygon([c]+q,fc=LB,ec=C))
ax.plot(*c,"o",color=R1,ms=8); ax.set_title("non-manifold vertex (bow tie)",fontsize=9.5); clean(ax)
save(fig,"mesh_manifold.png","Mesh vocabulary: vertices, edges and faces (left). In a manifold mesh every edge borders at most two faces and every vertex neighbourhood is a single fan; an edge shared by three faces (middle) or two faces touching at one vertex (right) is non-manifold.")

# zero crossing
d1,d2=-1.0,3.0; tz=d1/(d1-d2)
fig,ax=plt.subplots(figsize=(5.6,3)); ax.plot([0,1],[d1,d2],color=C,lw=2); ax.axhline(0,color=GR,lw=0.8)
for x,y,l in [(0,d1,"p₁, d₁ = −1"),(1,d2,"p₂, d₂ = 3")]: ax.plot(x,y,"o",color="k"); ax.text(x+0.03,y,l,fontsize=10)
ax.plot(tz,0,"o",color=R1,ms=8); ax.text(tz+0.02,-0.55,f"s = p₁ + d₁/(d₁ − d₂)(p₂ − p₁)\n   = p₁ + {tz:.2f}(p₂ − p₁)",color=R1,fontsize=9.5)
ax.set_xticks([0,1]); ax.set_xticklabels(["p₁","p₂"]); ax.set_ylabel("scalar value"); ax.set_xlim(-0.1,1.4)
save(fig,"zero_crossing.png",f"Where a linearly varying field crosses zero between p₁ (value −1) and p₂ (value 3): similar triangles give s = p₁ + d₁/(d₁ − d₂)(p₂ − p₁), here a fraction {tz:.2f} of the way. Marching cubes uses this to place surface vertices on cube edges.")

# laplacian stencil
fig,axs=plt.subplots(1,2,figsize=(7.5,3.6))
for ax,W,t in [(axs[0],np.array([[0,1,0],[1,-4,1],[0,1,0]]),"4-neighbour: f(x±1) + f(y±1) − 4f"),(axs[1],np.array([[1,1,1],[1,-8,1],[1,1,1]]),"8-neighbour (adds diagonals)")]:
    ax.imshow(W,cmap="RdBu",vmin=-8,vmax=8)
    for i in range(3):
        for j in range(3): ax.text(j,i,str(W[i,j]),ha="center",va="center",fontsize=14,color="w" if W[i,j]==-8 else "k")
    ax.set_xticks([]); ax.set_yticks([]); ax.set_title(t,fontsize=10)
save(fig,"laplacian_stencil.png","Sampling the continuous Laplacian ∂²f/∂x² + ∂²f/∂y² on a pixel grid with spacing 1: each second derivative becomes f(x+1) − 2f(x) + f(x−1), giving the 4-neighbour kernel (left). Adding the diagonal neighbours gives the 8-neighbour version (right). Both kernels sum to zero, so flat regions give 0.")

# EM spectrum
bands=[("gamma",1e-14,1e-11),("X-ray",1e-11,1e-8),("UV",1e-8,3.8e-7),("visible",3.8e-7,7.5e-7),("infrared",7.5e-7,1e-3),("microwave",1e-3,1e-1),("radio",1e-1,1e3)]
cols=[PU,C,"#5b9bd5",G,R1,O,"#8c6d31"]
fig,ax=plt.subplots(figsize=(8.5,2.4))
for (n_,lo,hi),cc in zip(bands,cols): ax.barh(0,math.log10(hi)-math.log10(lo),left=math.log10(lo),color=cc,height=0.6); ax.text((math.log10(lo)+math.log10(hi))/2,0.45,n_,ha="center",fontsize=9)
ax.set_xlim(-14,3); ax.set_yticks([]); ax.set_xticks(range(-14,4,2)); ax.set_xticklabels([f"10^{k}" for k in range(-14,4,2)],fontsize=8)
ax.set_xlabel("wavelength λ (m);  shorter λ = higher frequency f = c/λ"); ax.spines["left"].set_visible(False); ax.set_ylim(-0.5,0.8)
save(fig,"em_spectrum.png","The electromagnetic spectrum on a log wavelength scale, from gamma rays to radio waves (band edges are approximate; sources draw them slightly differently). All bands travel at c = 3 × 10⁸ m/s, so frequency f = c/λ rises as wavelength falls; visible light is the narrow 380–750 nm band.")

# illumination reflectance
x=np.linspace(0,1,500); i_=0.2+0.8*np.exp(-((x-0.25)/0.35)**2); r_=np.where((x>0.15)&(x<0.35)|(x>0.6)&(x<0.8),0.9,0.25)
fig,axs=plt.subplots(3,1,figsize=(6,4.4),sharex=True)
for ax,y,t,col in [(axs[0],i_,"illumination i(x): smooth, slow","#d68a1a"),(axs[1],r_,"reflectance r(x): sharp object edges",C),(axs[2],i_*r_,"image f(x) = i(x)·r(x)","k")]:
    ax.plot(x,y,color=col,lw=2); ax.set_title(t,fontsize=9.5,loc="left"); ax.set_ylim(0,1.05); ax.set_yticks([0,0.5,1])
axs[2].set_xlabel("position x"); fig.tight_layout()
save(fig,"illumination_reflectance.png","The illumination–reflectance model in 1D: a slowly varying light field i(x) multiplied by the reflectance r(x) of the objects. The right-hand object is just as bright as the left one in r, but darker in the image because it gets less light; taking log f = log i + log r separates the two (the basis of homomorphic filtering).")

# NURBS weights
P0,P1,P2=np.array([1,0]),np.array([1,1]),np.array([0,1]); t=np.linspace(0,1,200)
fig,ax=plt.subplots(figsize=(5,4.6))
for w,col in [(0.3,G),(math.sqrt(2)/2,R1),(1,C),(3,O)]:
    b0,b1,b2=(1-t)**2,2*t*(1-t)*w,t**2; den=b0+b1+b2; Q=(np.outer(b0,P0)+np.outer(b1,P1)+np.outer(b2,P2))/den[:,None]
    ax.plot(*Q.T,color=col,lw=2.2 if abs(w-0.7071)<1e-3 else 1.4,label=f"w₁ = {w:.3g}"+("  (exact quarter circle)" if abs(w-0.7071)<1e-3 else ""))
ax.plot(*np.c_[P0,P1,P2],"o--",color=GR,lw=1); ax.text(1.03,1.03,"P₁ (weight w₁)"); ax.text(1.03,-0.06,"P₀"); ax.text(-0.1,1.04,"P₂")
tt=np.linspace(0,np.pi/2,100); ax.plot(np.cos(tt),np.sin(tt),color="k",lw=0.6,ls=":")
ax.legend(frameon=False,fontsize=9,loc="lower left"); ax.set_aspect("equal"); ax.set_xlim(-0.15,1.4); ax.set_ylim(-0.15,1.3)
save(fig,"nurbs_weights.png","Effect of a NURBS weight on a quadratic curve with control points P₀, P₁, P₂: a larger weight on P₁ pulls the curve towards it, a smaller one pushes it away. With w₁ = √2/2 the rational curve is an exact quarter circle, which no polynomial spline can represent.")
json.dump(CAPS,open("/tmp/caps_applied2.json","w"),ensure_ascii=False); print(len(CAPS))
