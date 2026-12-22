import json, math
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"common.py")).read())
A=np.array([1.2,2.6]); B=np.array([0,0]); Cp=np.array([4,0])
a=np.linalg.norm(Cp-B); b=np.linalg.norm(Cp-A); c=np.linalg.norm(A-B)
angA,angB,angC=ang(A,B,Cp),ang(B,A,Cp),ang(Cp,A,B)

# sine rule
fig,ax=plt.subplots(figsize=(5.6,3.8))
ax.add_patch(Polygon([A,B,Cp],fill=False,color=C,lw=2))
D=np.array([A[0],0]); ax.plot(*np.c_[A,D],color=R1,ls="--",lw=1.5); ax.text(A[0]+0.08,0.55,"h₁ = c sin B\n     = b sin C",color=R1,fontsize=10)
ax.plot([D[0],D[0]+0.15,D[0]+0.15],[0.15,0.15,0],color=GR,lw=1)
for p,l,o in [(A,"A",(-0.05,0.1)),(B,"B",(-0.25,-0.1)),(Cp,"C",(0.08,-0.1)),(D,"D",(-0.05,-0.28))]: dot(ax,p,l,o)
ax.text(2,-0.3,"a",color=C,ha="center"); ax.text(*(A+Cp)/2+[0.1,0.1],"b",color=C); ax.text(*(A+B)/2+[-0.3,0],"c",color=C)
angle_arc(ax,B,A,Cp,0.45,G); angle_arc(ax,Cp,A,B,0.45,G)
ax.text(0.55,0.15,f"B={angB:.0f}°",color=G,fontsize=10); ax.text(2.8,0.12,f"C={angC:.0f}°",color=G,fontsize=10)
ax.text(-0.2,3.05,f"a/sin A = b/sin B = c/sin C = {a/math.sin(math.radians(angA)):.2f}",fontsize=10.5)
clean(ax); ax.set_xlim(-0.5,4.5); ax.set_ylim(-0.5,3.3)
save(fig,"sine_rule.png",f"The sine rule: dropping the height h₁ from A gives h₁ = c sin B = b sin C. For this triangle (a = {a:.2f}, b = {b:.2f}, c = {c:.2f}) all three ratios side / sine of opposite angle equal {a/math.sin(math.radians(angA)):.2f}.")

# circumcircle
def circum(A,B,C):
    ax_,ay=A;bx,by=B;cx,cy=C; d=2*(ax_*(by-cy)+bx*(cy-ay)+cx*(ay-by))
    ux=((ax_**2+ay**2)*(by-cy)+(bx**2+by**2)*(cy-ay)+(cx**2+cy**2)*(ay-by))/d
    uy=((ax_**2+ay**2)*(cx-bx)+(bx**2+by**2)*(ax_-cx)+(cx**2+cy**2)*(bx-ax_))/d
    return np.array([ux,uy])
Oc=circum(A,B,Cp); R=np.linalg.norm(A-Oc)
fig,ax=plt.subplots(figsize=(5,5))
ax.add_patch(Circle(Oc,R,fill=False,color="k",lw=1.5)); ax.add_patch(Polygon([A,B,Cp],fill=False,color=C,lw=2))
N=(B+Cp)/2; ax.plot(*np.c_[Oc,B],color=R1,lw=1.5); ax.plot(*np.c_[Oc,Cp],color=R1,lw=1.5); ax.plot(*np.c_[Oc,N],color=G,ls="--",lw=1.5)
for p,l,o in [(A,"A",(-0.05,0.12)),(B,"B",(-0.28,-0.1)),(Cp,"C",(0.1,-0.1)),(Oc,"O",(0.08,0.06)),(N,"N",(0.05,-0.3))]: dot(ax,p,l,o)
angle_arc(ax,A,B,Cp,0.4,O); ax.text(A[0]-0.15,A[1]-0.75,"A",color=O)
angle_arc(ax,Oc,B,N,0.35,O); ax.text(Oc[0]+0.07,(Oc[1]+N[1])/2-0.06,"∠BON = A",color=O,fontsize=9)
ax.text(*(Oc+B)/2+[-0.1,0.12],"R",color=R1)
ax.text(Oc[0]-R,Oc[1]-R-0.35,f"a = 2R sin A:  {a:.2f} = 2·{R:.2f}·sin {angA:.0f}°",fontsize=10)
clean(ax); ax.set_xlim(Oc[0]-R-0.2,Oc[0]+R+0.2); ax.set_ylim(Oc[1]-R-0.5,Oc[1]+R+0.2)
save(fig,"circumcircle.png",f"Circumcircle: O is the centre, ON is perpendicular to BC and bisects it, and the central angle BON equals A. In triangle BON, sin A = (a/2)/R, so a = 2R sin A; here R = {R:.2f}.")

# incircle
s=(a+b+c)/2; area=math.sqrt(s*(s-a)*(s-b)*(s-c)); r=area/s
I=(a*A+b*B+c*Cp)/(a+b+c)
def foot(P,Q,X): d=Q-P; t=(X-P)@d/(d@d); return P+t*d
L=foot(B,Cp,I); M=foot(Cp,A,I); Nn=foot(A,B,I)
fig,ax=plt.subplots(figsize=(5.6,3.9))
for tri,col in [([B,I,Cp],"#c6dbef"),([Cp,I,A],"#d9ead3"),([A,I,B],"#fde9d9")]: ax.add_patch(Polygon(tri,color=col))
ax.add_patch(Polygon([A,B,Cp],fill=False,color=C,lw=2)); ax.add_patch(Circle(I,r,fill=False,color=R1,lw=1.8))
for F in (L,M,Nn): ax.plot(*np.c_[I,F],color=R1,lw=1.3)
for p,l,o in [(A,"A",(-0.05,0.1)),(B,"B",(-0.25,-0.1)),(Cp,"C",(0.08,-0.1)),(I,"O",(0.05,0.06)),(L,"L",(0.03,-0.28)),(M,"M",(0.07,0.03)),(Nn,"N",(-0.3,0.0))]: dot(ax,p,l,o)
ax.text(I[0]+0.05,(I[1]+L[1])/2,"r",color=R1)
ax.text(-0.2,3.0,f"area = ½ar + ½br + ½cr = rs  →  r = {area:.2f} / {s:.2f} = {r:.2f}",fontsize=10)
clean(ax); ax.set_xlim(-0.5,4.5); ax.set_ylim(-0.45,3.2)
save(fig,"incircle.png",f"Incircle: the radii OL, OM, ON meet the sides at right angles and split the triangle into three triangles of heights r. Their areas add to rs, with s = (a+b+c)/2; here area = {area:.2f}, s = {s:.2f}, r = {r:.2f}.")

# general solutions
th=math.asin(0.5)
x=np.linspace(-2*np.pi,4*np.pi,800)
fig,ax=plt.subplots(figsize=(8,3.2))
ax.plot(x,np.sin(x),color=C,lw=2,label="sin x"); ax.axhline(0.5,color=R1,lw=1.3,ls="--"); ax.axhline(0,color=GR,lw=0.6)
for k in range(-1,2):
    ax.plot(th+2*k*np.pi,0.5,"o",color=G,ms=7); ax.plot(np.pi-th+2*k*np.pi,0.5,"s",color=O,ms=7)
ax.plot([],[],"o",color=G,label="x = θ + 2kπ"); ax.plot([],[],"s",color=O,label="x = π − θ + 2kπ")
ax.set_xticks(np.arange(-2,5)*np.pi); ax.set_xticklabels(["−2π","−π","0","π","2π","3π","4π"])
ax.text(4*np.pi+0.2,0.5,"y = ½",color=R1,va="center"); ax.legend(loc="lower left",frameon=False,fontsize=9.5,ncol=3)
ax.set_ylim(-1.5,1.3); ax.set_ylabel("y"); ax.set_xlim(-2*np.pi-0.3,4*np.pi+1.6)
save(fig,"trig_general_solutions.png","General solution of sin x = sin θ, here sin x = ½ with θ = π/6: every crossing of the line y = ½ is either θ + 2kπ (circles) or π − θ + 2kπ (squares), the second family coming from the symmetry of sine about π/2.")

# arc length
fig,ax=plt.subplots(figsize=(4.6,4.2)); t=1.1
ax.add_patch(Circle((0,0),1,fill=False,color="#bbb",lw=1.2))
ax.add_patch(Arc((0,0),2,2,theta1=0,theta2=np.degrees(t),color=R1,lw=3.5))
ax.plot([0,1],[0,0],color=C,lw=2); ax.plot([0,np.cos(t)],[0,np.sin(t)],color=C,lw=2)
ax.add_patch(Arc((0,0),0.5,0.5,theta1=0,theta2=np.degrees(t),color=G,lw=1.5)); ax.text(0.3,0.13,"θ",color=G)
ax.text(0.45,-0.12,"r",color=C); ax.text(1.0,0.55,"s = rθ",color=R1)
ax.text(-1.1,-1.3,f"θ = {t} rad, r = 1  →  s = {t}",fontsize=10)
dot(ax,(0,0)); clean(ax); ax.set_xlim(-1.2,1.5); ax.set_ylim(-1.4,1.15)
save(fig,"arc_length_circle.png","Arc length on a circle: an arc that subtends θ radians at the centre has length s = rθ. One radian is the angle whose arc equals the radius.")

# polar jacobian
fig,ax=plt.subplots(figsize=(5,4.3)); r0,dr,t0,dt=1.4,0.35,0.55,0.3
for rr in np.arange(0.5,2.2,0.35): ax.add_patch(Arc((0,0),2*rr,2*rr,theta1=0,theta2=90,color="#ccc",lw=0.8))
for tt in np.arange(0,np.pi/2+0.01,0.15): ax.plot([0,2.1*np.cos(tt)],[0,2.1*np.sin(tt)],color="#ccc",lw=0.8)
ax.add_patch(Wedge((0,0),r0+dr,np.degrees(t0),np.degrees(t0+dt),width=dr,color=O,alpha=0.8))
ax.plot([0,r0*np.cos(t0)],[0,r0*np.sin(t0)],color=C,lw=1.8); ax.text(0.45,0.4,"r",color=C)
ax.annotate("dr",xy=((r0+dr/2)*np.cos(t0)+0.06,(r0+dr/2)*np.sin(t0)-0.12),fontsize=10)
mid=t0+dt/2; ax.annotate("r dθ",xy=((r0+dr)*np.cos(mid),(r0+dr)*np.sin(mid)),xytext=(1.85,1.55),arrowprops=dict(arrowstyle="->"),fontsize=10)
ax.add_patch(Arc((0,0),0.6,0.6,theta1=np.degrees(t0),theta2=np.degrees(t0+dt),color=G,lw=1.5)); ax.text(0.33,0.33,"dθ",color=G,fontsize=9)
ax.text(0,-0.3,"dA ≈ (dr)(r dθ) = r dr dθ,   |∂(x,y)/∂(r,θ)| = r",fontsize=10)
dot(ax,(0,0)); clean(ax); ax.set_xlim(-0.1,2.4); ax.set_ylim(-0.45,2.2)
save(fig,"polar_jacobian.png","Area element in polar coordinates: a small cell between r and r + dr and between θ and θ + dθ is nearly a rectangle of sides dr and r dθ, so dx dy = r dr dθ; the factor r is the Jacobian determinant.")

# matrix transform
M=np.array([[2,1],[0.5,1.5]])
fig,axs=plt.subplots(1,2,figsize=(8.5,4))
for ax,T,title in [(axs[0],np.eye(2),"before: unit square"),(axs[1],M,"after: A = [[2, 1], [0.5, 1.5]]")]:
    for k in range(-3,4):
        for d in ([1,0],[0,1]):
            p=np.array([[k*d[1]-3*d[0],k*d[0]-3*d[1]],[k*d[1]+3*d[0],k*d[0]+3*d[1]]]) if False else None
        L1=np.array([[k,-3],[k,3]]).T; L2=np.array([[-3,k],[3,k]]).T
        for Lw in (L1,L2): q=T@Lw; ax.plot(q[0],q[1],color="#ddd",lw=0.8)
    sq=T@np.array([[0,1,1,0],[0,0,1,1]]); ax.add_patch(Polygon(sq.T,color=LB,alpha=0.7))
    arrow(ax,(0,0),T@[1,0],R1,2); arrow(ax,(0,0),T@[0,1],G,2)
    e1=T@[1,0]; e2=T@[0,1]
    ax.text(e1[0]+0.05,e1[1]-0.3,"Ae₁" if T is M else "e₁",color=R1); ax.text(e2[0]-0.45,e2[1]+0.05,"Ae₂" if T is M else "e₂",color=G)
    ax.set_xlim(-1,3.6); ax.set_ylim(-1,2.6); ax.set_aspect("equal"); ax.set_title(title,fontsize=10.5)
    ax.axhline(0,color=GR,lw=0.6); ax.axvline(0,color=GR,lw=0.6)
axs[1].text(1.5,-0.7,f"area scales by det A = {np.linalg.det(M):.1f}",fontsize=10)
save(fig,"matrix_transform.png",f"A matrix as a transformation: the columns of A are where e₁ and e₂ land (Ae₁ = (2, 0.5), Ae₂ = (1, 1.5)); the whole grid follows, and the unit square becomes a parallelogram of area det A = {np.linalg.det(M):.1f}.")

# span
from mpl_toolkits.mplot3d import Axes3D
fig=plt.figure(figsize=(5.5,4.6)); ax=fig.add_subplot(projection="3d")
v1=np.array([1,0,0.5]); v2=np.array([0,1,0.3]); v3=v1+v2
s_,t_=np.meshgrid(np.linspace(-1.2,1.6,8),np.linspace(-1.2,1.6,8))
X=s_*v1[0]+t_*v2[0]; Y=s_*v1[1]+t_*v2[1]; Z=s_*v1[2]+t_*v2[2]
ax.plot_surface(X,Y,Z,alpha=0.25,color=LB)
for v,cc,l in [(v1,R1,"v₁"),(v2,G,"v₂"),(v3,P,"v₃ = v₁ + v₂")]:
    ax.quiver(0,0,0,*v,color=cc,lw=2,arrow_length_ratio=0.12); ax.text(*(v*1.05+np.array([0,0,0.12])),l,color=cc,fontsize=10)
ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("z"); ax.view_init(22,-55); ax.tick_params(labelsize=8)
ax.set_title("span{v₁, v₂, v₃} is a plane: rank 2",fontsize=10.5)
save(fig,"span_plane.png","Span and rank: v₁ and v₂ are independent and span a plane in ℝ³; v₃ = v₁ + v₂ lies in that plane, so the three vectors are dependent and the matrix [v₁ v₂ v₃] has rank 2.")

# ellipse
aa,bb=3,2; cc=math.sqrt(aa*aa-bb*bb); t=np.linspace(0,2*np.pi,300)
fig,ax=plt.subplots(figsize=(6,4.2)); ax.plot(aa*np.cos(t),bb*np.sin(t),color="k",lw=2)
F1,F2=np.array([-cc,0]),np.array([cc,0]); Pp=np.array([aa*np.cos(1.1),bb*np.sin(1.1)])
ax.plot(*np.c_[F1,Pp],color=R1,lw=1.6); ax.plot(*np.c_[F2,Pp],color=R1,lw=1.6)
ax.plot([0,aa],[0,0],color=C,lw=2); ax.plot([0,0],[0,bb],color=G,lw=2)
ax.text(1.4,-0.3,"a",color=C); ax.text(-0.3,1.45,"b",color=G); ax.text(-cc/2-0.1,-0.35,"c",color=GR)
for p,l,o in [(F1,"F₁",(-0.1,-0.35)),(F2,"F₂",(-0.1,-0.35)),(Pp,"P",(0.05,0.12)),((0,0),None,(0,0))]: dot(ax,p,l,o)
ax.text(-3,-2.75,f"PF₁ + PF₂ = 2a = {2*aa},   c² = a² − b²  →  c = {cc:.2f}",fontsize=10)
clean(ax); ax.set_xlim(-3.4,3.4); ax.set_ylim(-3,2.4)
save(fig,"ellipse_geometry.png",f"Ellipse x²/a² + y²/b² = 1 with a = 3, b = 2: the foci sit at ±c with c² = a² − b² (c = {cc:.2f}), and every point P satisfies PF₁ + PF₂ = 2a. An ellipsoid adds a third semi-axis c along z.")

# finite differences
f=np.sin; x0,h=1.0,0.6; xs=np.linspace(0,2.2,300)
fig,ax=plt.subplots(figsize=(6.2,4))
ax.plot(xs,f(xs),color="k",lw=2,label="f(x) = sin x")
def line(m,px,py,col,lab,ls="-"): xx=np.linspace(0.1,2.1,2); ax.plot(xx,py+m*(xx-px),color=col,lw=1.5,ls=ls,label=lab)
fwd=(f(x0+h)-f(x0))/h; bwd=(f(x0)-f(x0-h))/h; cen=(f(x0+h)-f(x0-h))/(2*h)
line(math.cos(x0),x0,f(x0),"k","exact slope f′(1) = %.3f"%math.cos(x0),":")
line(fwd,x0,f(x0),R1,"forward  %.3f"%fwd); line(bwd,x0,f(x0),G,"backward %.3f"%bwd); line(cen,x0-h,f(x0-h),C,"central  %.3f"%cen,"--")
for xx in (x0-h,x0,x0+h): ax.plot(xx,f(xx),"o",color="k",ms=5)
ax.set_xticks([x0-h,x0,x0+h]); ax.set_xticklabels(["x − h","x","x + h"]); ax.legend(frameon=False,fontsize=9,loc="lower center")
ax.set_ylim(-0.4,1.4); ax.set_title(f"Slopes at x = 1 with h = {h}",fontsize=10.5)
save(fig,"finite_differences.png",f"Finite differences for f(x) = sin x at x = 1, h = {h}: forward ({fwd:.3f}) and backward ({bwd:.3f}) differences miss the true slope {math.cos(x0):.3f} by O(h); the central difference ({cen:.3f}, dashed, parallel to the chord) misses it only by O(h²).")

# cobweb
fig,axs=plt.subplots(1,2,figsize=(9,4.2))
def cobweb(ax,g,x0,n,lo,hi,title):
    xx=np.linspace(lo,hi,300); ax.plot(xx,g(xx),color=C,lw=2,label="y = g(x)"); ax.plot(xx,xx,color=GR,lw=1,label="y = x")
    x=x0; pts=[(x,lo)]
    for _ in range(n):
        y=g(x); pts+= [(x,y),(y,y)]; x=y
    pts=np.array(pts); ax.plot(pts[:,0],pts[:,1],color=R1,lw=1.2); ax.plot(x0,lo,"o",color=R1)
    ax.set_xlim(lo,hi); ax.set_ylim(lo,hi); ax.set_aspect("equal"); ax.set_title(title,fontsize=10.5); ax.text(hi-0.02*(hi-lo),hi-0.1*(hi-lo),"y = x",ha="right",color=GR,fontsize=9.5)
    return x
xe=cobweb(axs[0],np.cos,0.1,12,0,1.2,"g(x) = cos x: converges")
axs[0].text(0.3,0.08,f"fixed point 0.739,  |g′| = {abs(math.sin(0.739085)):.2f} < 1",fontsize=9.5); axs[0].text(0.05,1.05,"y = cos x",color=C,fontsize=9.5)
cobweb(axs[1],lambda x:3/x,1.5,6,1,2.5,"g(x) = 3/x: cycles 1.5 → 2 → 1.5")
axs[1].text(1.55,1.07,"g′(√3) = −1: no contraction",fontsize=9.5); axs[1].text(1.05,2.3,"y = 3/x",color=C,fontsize=9.5)
save(fig,"fixed_point_cobweb.png","Cobweb diagrams of fixed-point iteration xₙ₊₁ = g(xₙ): go up to the curve, across to y = x, repeat. Left: g = cos x contracts (|g′| < 1 near the fixed point) and converges to 0.739. Right: g = 3/x has g′(√3) = −1, so the iterates cycle between 1.5 and 2 forever.")

# projectile
u,v,g=8.0,10.0,9.81; T=2*v/g; tt=np.linspace(0,T,200); X=u*tt; Z=v*tt-0.5*g*tt**2
h_,k_=u*v/g,v*v/(2*g)
fig,ax=plt.subplots(figsize=(6.5,3.6)); ax.plot(X,Z,color=C,lw=2)
ax.plot(h_,k_,"o",color=R1); ax.plot([h_,h_],[0,k_],color=R1,ls="--",lw=1); ax.plot([0,h_],[k_,k_],color=R1,ls="--",lw=1)
ax.text(h_+0.3,k_+0.15,f"vertex (uv/g, v²/2g) = ({h_:.2f}, {k_:.2f})",color=R1,fontsize=10)
arrow(ax,(0,0),(u*0.25,v*0.25),G,2); ax.text(2.3,1.7,"(u, v)",color=G)
ax.set_xlabel("x (m)"); ax.set_ylabel("z (m)"); ax.set_ylim(0,6.2)
ax.text(9.0,0.35,"z = k − (g/2u²)(x − h)²",fontsize=10)
save(fig,"projectile.png",f"Projectile launched with horizontal speed u = 8 m/s and vertical speed v = 10 m/s (g = 9.81 m/s²). In vertex form z = k − (g/2u²)(x − h)², the top of the path is (h, k) = (uv/g, v²/2g) = ({h_:.2f} m, {k_:.2f} m).")

# differentiability
fig,ax=plt.subplots(figsize=(6,4)); fx=lambda x: np.exp(0.6*x)
x0=0.5; xs=np.linspace(-0.6,2.2,300); hh=1.2
ax.plot(xs,fx(xs),color="k",lw=2,label="f")
ax.plot(xs,fx(x0)+0.6*fx(x0)*(xs-x0),color=C,lw=1.6,ls="--",label="f(x) + L(h),  L(h) = f′(x)h")
X1=x0+hh; lin=fx(x0)+0.6*fx(x0)*hh
ax.plot([X1,X1],[lin,fx(X1)],color=R1,lw=2.5,label="r(h): r(h)/h → 0")
ax.plot([x0,X1],[fx(x0)-0.25]*2,color=G,lw=1.5); ax.text(x0+hh/2,fx(x0)-0.4,"h",color=G,ha="center")
dot(ax,(x0,fx(x0))); ax.set_xticks([x0,X1]); ax.set_xticklabels(["x","x + h"]); ax.legend(frameon=False,fontsize=9.5,loc="upper left")
save(fig,"differentiability.png","Differentiability as linear approximation: f(x + h) = f(x) + L(h) + r(h), where L is linear (the tangent) and the remainder r(h) shrinks faster than h. The same definition works in higher dimensions with L a linear map.")

# number e
n=np.arange(1,21)
fig,ax=plt.subplots(figsize=(6.2,3.8))
ps=np.cumsum([1/math.factorial(k) for k in range(20)])
ax.plot(n,ps,"o-",color=C,ms=4,label="series 1 + 1 + 1/2! + … (n terms)")
ax.plot(n,(1+1/n)**n,"s-",color=O,ms=4,label="(1 + 1/n)ⁿ")
ax.axhline(math.e,color=R1,ls="--",lw=1.2); ax.text(20.3,math.e,"e",color=R1,va="center")
ax.set_xlabel("n"); ax.set_ylim(0.9,2.85); ax.legend(frameon=False,fontsize=9.5,loc="lower right"); ax.set_xticks([1,5,10,15,20])
save(fig,"number_e.png",f"Two definitions of e: the exponential series reaches e = 2.71828 to five decimals after 9 terms, while (1 + 1/n)ⁿ creeps up slowly (n = 20 gives {(1+1/20)**20:.4f}). Both converge to the same number.")

# continuous rv
from math import erf
Phi=lambda z:0.5*(1+erf(z/math.sqrt(2)))
fig,ax=plt.subplots(figsize=(6.2,3.6)); xs=np.linspace(-3.5,3.5,400); pdf=np.exp(-xs**2/2)/math.sqrt(2*np.pi)
lo,hi=-0.5,1.2; m=(xs>=lo)&(xs<=hi)
ax.plot(xs,pdf,color="k",lw=2); ax.fill_between(xs[m],pdf[m],color=LB)
ax.text(0.35,0.06,f"P({lo} ≤ X ≤ {hi})\n= ∫ f(x) dx = {Phi(hi)-Phi(lo):.3f}",ha="center",fontsize=10)
ax.set_xlabel("x"); ax.set_ylabel("density f(x)"); ax.set_ylim(0,0.45)
save(fig,"pdf_area.png",f"A continuous random variable gives probabilities as areas under its density: for the standard normal, P({lo} ≤ X ≤ {hi}) = {Phi(hi)-Phi(lo):.3f}. The area over a single point is 0.")

# covariance
rng=np.random.default_rng(3); fig,axs=plt.subplots(1,3,figsize=(9.5,3.2),sharey=True); caps=[]
for ax,rho,t in zip(axs,[0.8,0.0,-0.8],["positive","near zero","negative"]):
    XY=rng.multivariate_normal([0,0],[[1,rho],[rho,1]],200); cv=np.cov(XY.T)[0,1]
    ax.scatter(XY[:,0],XY[:,1],s=8,color=C,alpha=0.6); ax.set_title(f"{t}: Cov = {cv:.2f}",fontsize=10.5)
    ax.axhline(0,color=GR,lw=0.6); ax.axvline(0,color=GR,lw=0.6); ax.set_aspect("equal"); ax.set_xlim(-3.5,3.5); ax.set_ylim(-3.5,3.5); caps.append(f"{cv:.2f}")
    ax.set_xlabel("X")
axs[0].set_ylabel("Y")
save(fig,"covariance.png",f"Covariance shows how X and Y move together. Each panel has 200 samples with unit variances; the sample covariances are {caps[0]}, {caps[1]} and {caps[2]}. Points in the top-right and bottom-left quadrants add positive products (X − μ)(Y − μ).")

# pascal
fig,ax=plt.subplots(figsize=(6,3.6))
for nrow in range(7):
    for k in range(nrow+1):
        ax.text(k-nrow/2,-nrow,str(math.comb(nrow,k)),ha="center",va="center",fontsize=11,color=R1 if nrow==4 else "k",
                bbox=dict(boxstyle="round,pad=0.25",fc="#fde9d9" if nrow==4 else "#eef3f8",ec="none"))
    ax.text(-4.3,-nrow,f"n = {nrow}",va="center",fontsize=9.5,color=GR)
ax.text(0,-7.0,"(a + b)⁴ = a⁴ + 4a³b + 6a²b² + 4ab³ + b⁴",ha="center",color=R1,fontsize=10.5)
ax.set_xlim(-4.6,3.8); ax.set_ylim(-7.5,0.6); ax.axis("off")
save(fig,"pascal_triangle.png","Pascal's triangle: row n holds the binomial coefficients C(n, k), and each entry is the sum of the two above it. Row 4 gives the coefficients of (a + b)⁴.")

# taylor exp
fig,ax=plt.subplots(figsize=(6.2,4)); xs=np.linspace(-2.5,2.5,300)
ax.plot(xs,np.exp(xs),color="k",lw=2.5,label="eˣ")
for nn,col in [(1,R1),(2,O),(3,G),(5,C)]:
    ax.plot(xs,sum(xs**k/math.factorial(k) for k in range(nn+1)),color=col,lw=1.4,ls="--",label=f"degree {nn}")
ax.set_ylim(-1,8); ax.legend(frameon=False,fontsize=9.5,loc="upper left"); ax.set_xlabel("x"); ax.axhline(0,color=GR,lw=0.6)
s6=sum(1/math.factorial(k) for k in range(6))
save(fig,"taylor_exp.png",f"Taylor polynomials of eˣ around a = 0: each added term fits the curve over a wider range. At x = 1 the first 6 terms (degree 5) give {s6:.4f}, against e = 2.7183.")
json.dump(CAPS,open("/tmp/caps_maths.json","w"),ensure_ascii=False)
print(len(CAPS))
