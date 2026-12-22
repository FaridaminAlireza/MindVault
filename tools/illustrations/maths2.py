import json, math, os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"common.py")).read())

# terminology
fig,axs=plt.subplots(1,2,figsize=(9,4))
ax=axs[0]; A=np.array([0,0]); B=np.array([3,0]); Cc=np.array([3,2])
ax.add_patch(Polygon([A,B,Cc],fill=False,color=C,lw=2)); ax.plot([2.8,2.8,3],[0,0.2,0.2],color=GR,lw=1)
angle_arc(ax,A,B,Cc,0.6,G); ax.text(0.7,0.15,"θ",color=G,fontsize=12)
ax.text(1.5,-0.3,"adjacent",ha="center",color=C); ax.text(3.1,1,"opposite",color=C); ax.text(1.1,1.2,"hypotenuse",color=C,rotation=33.7)
ax.text(0,2.6,"sin θ = opp/hyp   cos θ = adj/hyp   tan θ = opp/adj",fontsize=9.5)
clean(ax); ax.set_xlim(-0.3,4.3); ax.set_ylim(-0.5,2.9)
ax=axs[1]; t=0.7; P=np.array([np.cos(t),np.sin(t)])
ax.add_patch(Circle((0,0),1,fill=False,color="#999")); ax.axhline(0,color=GR,lw=0.6); ax.axvline(0,color=GR,lw=0.6)
ax.plot([0,P[0]],[0,P[1]],color="k",lw=1.5); ax.plot([P[0],P[0]],[0,P[1]],color=R1,lw=2.5); ax.plot([0,P[0]],[0,0],color=C,lw=2.5)
T=np.array([1,np.tan(t)]); ax.plot([1,1],[0,T[1]],color=O,lw=2.5); ax.plot([0,1],[0,T[1]],color="k",lw=0.8,ls=":")
S=np.array([1/np.cos(t),0]); ax.plot([P[0],S[0]],[P[1],0],color="#7a4fa0",lw=1.5,ls="--")
ax.text(P[0]-0.2,P[1]/2,"sin",color=R1); ax.text(P[0]/2,-0.13,"cos",color=C,ha="center"); ax.text(1.04,T[1]/2,"tan",color=O)
ax.text(S[0]-0.1,-0.15,"sec",color="#7a4fa0",fontsize=9.5); dot(ax,P,"P",(0.03,0.05))
ax.add_patch(Arc((0,0),0.4,0.4,theta1=0,theta2=np.degrees(t),color=G)); ax.text(0.22,0.07,"θ",color=G)
ax.set_title("unit circle (radius 1)",fontsize=10.5); clean(ax); ax.set_xlim(-1.15,1.6); ax.set_ylim(-1.15,1.15)
save(fig,"trig_terminology.png","Left: the right-triangle definitions of sine, cosine and tangent. Right: the same functions as lengths on the unit circle — sin θ and cos θ are the coordinates of P, tan θ is the tangent segment at x = 1 (the origin of the name), and sec θ is where the tangent line at P meets the x-axis.")

# identity
fig,ax=plt.subplots(figsize=(4.4,4.2)); t=0.9; P=np.array([np.cos(t),np.sin(t)])
ax.add_patch(Circle((0,0),1,fill=False,color="#999")); ax.plot([-1.1,1.1],[0,0],color=GR,lw=0.6); ax.plot([0,0],[-1.1,1.1],color=GR,lw=0.6)
ax.add_patch(Polygon([[0,0],[P[0],0],P],color=LB,alpha=0.6)); ax.plot([0,P[0]],[0,P[1]],color="k",lw=1.8)
ax.plot([P[0],P[0]],[0,P[1]],color=R1,lw=2.5); ax.plot([0,P[0]],[0,0],color=C,lw=2.5)
ax.text(P[0]+0.04,P[1]/2,"sin θ",color=R1); ax.text(P[0]/2,-0.14,"cos θ",color=C,ha="center"); ax.text(0.15,0.42,"1",fontsize=11)
dot(ax,P,"(cos θ, sin θ)",(0.04,0.05)); ax.text(-1.1,-1.3,"Pythagoras:  sin²θ + cos²θ = 1",fontsize=10.5)
clean(ax); ax.set_xlim(-1.15,1.6); ax.set_ylim(-1.4,1.15)
save(fig,"unit_circle_identity.png","The basic identity sin²θ + cos²θ = 1 is Pythagoras' theorem in the right triangle under the point (cos θ, sin θ) on the unit circle. Dividing by cos²θ or sin²θ gives 1 + tan²θ = sec²θ and 1 + cot²θ = csc²θ.")

# compound
fig,ax=plt.subplots(figsize=(4.8,4.4)); a,b=0.5,0.6
ax.add_patch(Arc((0,0),2,2,theta1=-5,theta2=100,color="#999")); ax.plot([-0.1,1.15],[0,0],color=GR,lw=0.6); ax.plot([0,0],[-0.1,1.1],color=GR,lw=0.6)
for th,col,l in [(a,C,"A"),(a+b,R1,"A + B")]:
    P=np.array([np.cos(th),np.sin(th)]); ax.plot([0,P[0]],[0,P[1]],color=col,lw=2); dot(ax,P,None)
ax.add_patch(Arc((0,0),0.5,0.5,theta1=0,theta2=np.degrees(a),color=C,lw=1.5)); ax.text(0.3,0.08,"A",color=C)
ax.add_patch(Arc((0,0),0.8,0.8,theta1=np.degrees(a),theta2=np.degrees(a+b),color=G,lw=1.5)); ax.text(0.33,0.33,"B",color=G)
P=np.array([np.cos(a+b),np.sin(a+b)]); ax.plot([P[0],P[0]],[0,P[1]],color=R1,ls="--",lw=1); ax.plot([0,P[0]],[P[1],P[1]],color=R1,ls="--",lw=1)
ax.text(P[0]+0.03,P[1]+0.05,"(cos(A+B), sin(A+B))",color=R1,fontsize=9.5)
v1=math.sin(a+b); v2=math.sin(a)*math.cos(b)+math.cos(a)*math.sin(b)
ax.text(-0.15,-0.35,f"sin(A+B) = sin A cos B + cos A sin B\n{v1:.4f} = {v2:.4f}   (A = {a}, B = {b})",fontsize=9.5)
clean(ax); ax.set_xlim(-0.2,1.6); ax.set_ylim(-0.6,1.15)
save(fig,"compound_angles.png",f"Compound angle: rotating by A and then by B lands at angle A + B on the unit circle, whose coordinates are cos(A + B) and sin(A + B). The expansion sin(A + B) = sin A cos B + cos A sin B checks numerically ({v1:.4f} on both sides for A = {a}, B = {b}).")

# principal angles CAST
fig,ax=plt.subplots(figsize=(4.8,4.6))
ax.add_patch(Circle((0,0),1,fill=False,color="#999")); ax.axhline(0,color=GR,lw=0.8); ax.axvline(0,color=GR,lw=0.8)
for (x,y,t) in [(0.62,0.3,"A: all > 0"),(-0.55,0.55,"S: sin > 0"),(-0.55,-0.55,"T: tan > 0"),(0.55,-0.55,"C: cos > 0")]: ax.text(x,y,t,ha="center",va="center",fontsize=9.5,color=GR)
th=np.radians(60); ax.plot([0,1.2*np.cos(th)],[0,1.2*np.sin(th)],color=R1,lw=2)
tt=np.linspace(0,np.radians(420),300); rr=0.18+0.06*tt/ (2*np.pi)
ax.plot(rr*np.cos(tt),rr*np.sin(tt),color=C,lw=1.5); ax.annotate("",xy=(rr[-1]*np.cos(tt[-1]),rr[-1]*np.sin(tt[-1])),xytext=(rr[-5]*np.cos(tt[-5]),rr[-5]*np.sin(tt[-5])),arrowprops=dict(arrowstyle="-|>",color=C))
ax.text(0.62,1.05,"420° and −300° and 60°:\nsame ray, principal angle 60°",color=R1,fontsize=9.5)
clean(ax); ax.set_xlim(-1.2,1.9); ax.set_ylim(-1.2,1.45)
save(fig,"principal_angles.png","Angles that differ by a multiple of 360° end on the same ray: 420° (blue spiral), −300° and 60° all give the principal angle 60°. The quadrant letters (CAST) show which functions are positive in each quadrant.")

# cosine with vectors
fig,ax=plt.subplots(figsize=(4.8,3.6)); Av=np.array([3,0.6]); Bv=np.array([1,2])
arrow(ax,(0,0),Av,C,2); arrow(ax,(0,0),Bv,G,2); arrow(ax,Bv,Av,R1,2)
ax.text(*Av+[0.05,-0.2],"A",color=C,fontsize=12); ax.text(*Bv+[-0.2,0.05],"B",color=G,fontsize=12); ax.text(*(Av+Bv)/2+[0.1,0.1],"C = A − B",color=R1)
angle_arc(ax,np.zeros(2),Av,Bv,0.5,"k"); ax.text(0.45,0.3,"θ")
th=ang(np.zeros(2),Av,Bv); lhs=np.linalg.norm(Av-Bv)**2; rhs=Av@Av+Bv@Bv-2*np.linalg.norm(Av)*np.linalg.norm(Bv)*math.cos(math.radians(th))
ax.text(-0.2,-0.7,f"|C|² = |A|² + |B|² − 2A·B:  {lhs:.2f} = {rhs:.2f}",fontsize=9.5)
clean(ax); ax.set_xlim(-0.3,3.6); ax.set_ylim(-0.9,2.3)
save(fig,"cosine_rule_vectors.png",f"Cosine rule with vectors: the third side is C = A − B, and expanding |C|² = (A − B)·(A − B) = |A|² + |B|² − 2A·B, with A·B = |A||B| cos θ, gives c² = a² + b² − 2ab cos θ (here {lhs:.2f} on both sides).")

# angular frequency
f0=2.0; T=1/f0; w=2*np.pi*f0; t=np.linspace(0,1.25,600)
fig,ax=plt.subplots(figsize=(6.5,3)); ax.plot(t,np.sin(w*t),color=C,lw=2)
ax.annotate("",xy=(0.125+T,1.15),xytext=(0.125,1.15),arrowprops=dict(arrowstyle="<->")); ax.text(0.125+T/2,1.22,f"period T = {T} s",ha="center")
ax.set_xlabel("time t (s)"); ax.set_ylim(-1.3,1.5); ax.axhline(0,color=GR,lw=0.6)
ax.text(0.78,-1.2,f"f = 1/T = {f0:.0f} Hz,   ω = 2πf = {w:.2f} rad/s",fontsize=10)
save(fig,"angular_frequency.png",f"sin(ωt) with frequency f = {f0:.0f} Hz: one cycle takes T = 1/f = {T} s. The angular frequency ω = 2πf = {w:.2f} rad/s counts radians per second, because each cycle is a full turn of 2π radians.")

# gaussian
fig,axs=plt.subplots(1,2,figsize=(9,3.8)); x=np.linspace(-3,3,400)
ax=axs[0]; ax.plot(x,np.exp(-x**2),color=C,lw=2); ax.fill_between(x,np.exp(-x**2),color=LB)
ax.text(1.9,0.6,f"∫ e^(−x²) dx\n= √π ≈ {math.sqrt(math.pi):.4f}",ha="center"); ax.set_xlabel("x"); ax.set_title("I = ∫ e^(−x²) dx over ℝ",fontsize=10.5)
ax=axs[1]; g=np.linspace(-2.5,2.5,300); X,Y=np.meshgrid(g,g); ax.contourf(X,Y,np.exp(-(X**2+Y**2)),levels=12,cmap="Blues")
ax.add_patch(Wedge((0,0),1.3,30,48,width=0.25,color=O)); ax.text(1.35,0.9,"r dr dθ",color=O)
ax.set_aspect("equal"); ax.set_title("I² = ∬ e^(−(x²+y²)) dx dy = π",fontsize=10.5); ax.set_xticks([]); ax.set_yticks([])
save(fig,"gaussian_integral.png","The Gaussian integral trick: square I, rename the second variable (x → y) to get a 2D integral of e^(−(x² + y²)), which is radially symmetric. In polar coordinates the area element r dr dθ makes it elementary: I² = π, so I = √π ≈ 1.7725.")

# linear systems
fig,axs=plt.subplots(1,3,figsize=(9.5,3),sharey=True); x=np.linspace(-1,4,2)
for ax,(l1,l2,t) in zip(axs,[((1,-1,-1),(1,1,3),"one solution"),((1,-1,-1),(1,-1,1),"no solution (parallel)"),((1,-1,-1),(2,-2,-2),"infinitely many (same line)")]):
    for (a_,b_,c_),col,ls in [(l1,C,"-"),(l2,R1,"--")]: ax.plot(x,(c_-a_*x)/b_,color=col,ls=ls,lw=2)
    ax.set_title(t,fontsize=10); ax.set_xlim(-1,4); ax.set_ylim(-1,5); ax.set_xlabel("x")
axs[0].plot(1,2,"o",color="k"); axs[0].text(1.15,1.6,"(1, 2)"); axs[0].set_ylabel("y")
save(fig,"linear_systems.png","Two linear equations in two unknowns are two lines: they meet once (one solution, det A ≠ 0), are parallel (no solution), or coincide (infinitely many). In n unknowns the same three cases hold for hyperplanes.")

# det 3x3
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
Av=np.array([2,0,0.3]); Bv=np.array([0.6,1.8,0]); Cv=np.array([0.4,0.5,1.6]); vol=abs(np.linalg.det(np.c_[Av,Bv,Cv]))
fig=plt.figure(figsize=(5.2,4.6)); ax=fig.add_subplot(projection="3d"); O0=np.zeros(3)
V=[O0,Av,Bv,Cv,Av+Bv,Av+Cv,Bv+Cv,Av+Bv+Cv]
faces=[[O0,Av,Av+Bv,Bv],[Cv,Av+Cv,Av+Bv+Cv,Bv+Cv],[O0,Av,Av+Cv,Cv],[Bv,Av+Bv,Av+Bv+Cv,Bv+Cv],[O0,Bv,Bv+Cv,Cv],[Av,Av+Bv,Av+Bv+Cv,Av+Cv]]
ax.add_collection3d(Poly3DCollection(faces,alpha=0.15,facecolor=LB,edgecolor="#888"))
for v,cc,l in [(Av,R1,"A"),(Bv,G,"B"),(Cv,C,"C")]: ax.quiver(0,0,0,*v,color=cc,lw=2.2,arrow_length_ratio=0.1); ax.text(*(v*1.1),l,color=cc,fontsize=12)
ax.set_xlim(0,3); ax.set_ylim(0,2.4); ax.set_zlim(0,2); ax.tick_params(labelsize=7); ax.view_init(20,-60)
ax.set_title(f"volume = |det[A B C]| = |A · (B × C)| = {vol:.2f}",fontsize=10.5)
save(fig,"det3_volume.png",f"The 3×3 determinant as volume: the parallelepiped spanned by A, B and C has volume |det[A B C]| = |A · (B × C)| ({vol:.2f} here). The sign of the determinant tells whether A, B, C form a right-handed set; zero means the vectors lie in one plane.")

# venn
fig,ax=plt.subplots(figsize=(5,3.4))
ax.add_patch(Rectangle((0,0),5,3.2,fill=False,color="k",lw=1.5)); ax.text(0.15,2.85,"Ω",fontsize=13)
ax.add_patch(Circle((1.9,1.55),1.05,color=C,alpha=0.3)); ax.add_patch(Circle((3.1,1.55),1.05,color=R1,alpha=0.3))
ax.text(1.3,1.5,"A",fontsize=12); ax.text(3.6,1.5,"B",fontsize=12); ax.text(2.5,1.5,"A∩B",ha="center",fontsize=9.5)
ax.text(2.5,-0.35,"P(A ∪ B) = P(A) + P(B) − P(A ∩ B)",ha="center",fontsize=10)
clean(ax); ax.set_xlim(-0.1,5.1); ax.set_ylim(-0.6,3.3)
save(fig,"venn_events.png","Events are subsets of the sample space Ω. Adding P(A) and P(B) counts the overlap A ∩ B twice, hence P(A ∪ B) = P(A) + P(B) − P(A ∩ B); for disjoint events the overlap is empty and probabilities simply add.")

# KDE
rng=np.random.default_rng(4); data=np.r_[rng.normal(-1,0.5,6),rng.normal(1.5,0.7,6)]; hbw=0.45; x=np.linspace(-3,4,500)
fig,ax=plt.subplots(figsize=(6.2,3.4)); bumps=np.exp(-(x[:,None]-data)**2/(2*hbw**2))/(hbw*math.sqrt(2*math.pi))/len(data)
for k in range(len(data)): ax.plot(x,bumps[:,k],color=GR,lw=0.8)
ax.plot(x,bumps.sum(1),color=C,lw=2.5,label=f"KDE (sum of bumps), h = {hbw}"); ax.plot(data,np.zeros_like(data)-0.01,"|",color=R1,ms=14,label="data points")
ax.set_xlabel("x"); ax.set_ylabel("density"); ax.legend(frameon=False,fontsize=9,loc="upper right"); ax.set_ylim(-0.03,0.4)
save(fig,"kde_bumps.png",f"Kernel density estimate of 12 data points: a Gaussian bump of width h = {hbw} sits on each point (grey), each with area 1/n, and their sum (blue) is a smooth density. A larger h smooths more; a smaller h follows individual points.")

# histogram moments
rng=np.random.default_rng(5); L=256; z=np.arange(L)
imgs={"dark, low contrast":np.clip(rng.normal(60,12,50000),0,255),"high contrast":np.clip(np.r_[rng.normal(40,15,25000),rng.normal(200,20,25000)],0,255),"near uniform":rng.uniform(0,256,50000)}
fig,axs=plt.subplots(1,3,figsize=(10,3),sharey=False); caps=[]
for ax,(nm,v) in zip(axs,imgs.items()):
    p=np.bincount(v.astype(int),minlength=L)/len(v); m=(z*p).sum(); sd=math.sqrt(((z-m)**2*p).sum()); nz=p[p>0]; H=-(nz*np.log2(nz)).sum()
    ax.bar(z,p,width=1,color=C); ax.set_ylim(0,p.max()*1.7); ax.set_title(nm,fontsize=10); ax.set_xlabel("gray level"); ax.set_yticks([])
    ax.text(0.98,0.95,f"mean {m:.0f}\nσ {sd:.0f}\nentropy {H:.2f} bits",transform=ax.transAxes,ha="right",va="top",fontsize=9); caps.append((nm,m,sd,H))
save(fig,"histogram_moments.png","Normalised gray-level histograms of three synthetic images with their mean, standard deviation and entropy: "+"; ".join(f"{n}: mean {m:.0f}, σ {s:.0f}, {H:.2f} bits" for n,m,s,H in caps)+". The flattest histogram has the highest entropy (at most 8 bits for 256 levels).")

# surface of revolution
fig=plt.figure(figsize=(5.6,4.4)); ax=fig.add_subplot(projection="3d")
xx=np.linspace(0,1,40); th=np.linspace(0,2*np.pi,50); Xg,Tg=np.meshgrid(xx,th); R=np.sqrt(Xg)
ax.plot_surface(Xg,R*np.cos(Tg),R*np.sin(Tg),alpha=0.35,color=LB,lw=0)
ax.plot(xx,np.sqrt(xx),0*xx,color=R1,lw=2.5,label="y = √x")
x0=0.55; band=np.linspace(0,2*np.pi,80); ax.plot(0*band+x0,np.sqrt(x0)*np.cos(band),np.sqrt(x0)*np.sin(band),color=O,lw=2.5,label="band 2π f(x) ds")
Aex=math.pi/6*(5*math.sqrt(5)-1); ax.legend(frameon=False,fontsize=9,loc="upper left"); ax.tick_params(labelsize=7); ax.view_init(18,-62)
ax.set_title(f"area = 2π ∫ f √(1 + f′²) dx = {Aex:.3f}",fontsize=10.5)
save(fig,"surface_of_revolution.png",f"Surface of revolution of y = √x on [0, 1] about the x-axis: each thin band has circumference 2πf(x) and slant width ds = √(1 + f′(x)²) dx, so A = 2π∫ f √(1 + f′²) dx = (π/6)(5√5 − 1) ≈ {Aex:.3f}.")

# fourier half period
T=1.0; N=1024; t=np.arange(N)/N*T
f1=np.abs(np.sin(2*np.pi*t/T)); f2=np.sign(np.sin(2*np.pi*t/T))
fig,axs=plt.subplots(2,2,figsize=(9,4.8))
for row,(f,t1,lab) in enumerate([(f1,"f(t + T/2) = f(t)  (|sin|)","only even harmonics"),(f2,"f(t + T/2) = −f(t)  (square wave)","only odd harmonics")]):
    axs[row,0].plot(t,f,color=C,lw=2); axs[row,0].set_title(t1,fontsize=10); axs[row,0].set_xticks([0,0.5,1]); axs[row,0].set_xticklabels(["0","T/2","T"])
    c=np.abs(np.fft.rfft(f))/N*2; n=np.arange(1,11); axs[row,1].bar(n,c[1:11],color=[G if k%2==0 else R1 for k in n]); axs[row,1].set_xticks(n); axs[row,1].set_title(f"harmonic amplitudes: {lab}",fontsize=10)
axs[1,1].set_xlabel("harmonic n"); axs[1,0].set_xlabel("t")
fig.tight_layout()
save(fig,"fourier_half_period.png","Half-period symmetry and harmonics (amplitudes computed by FFT). Top: a signal that repeats every T/2 has only even harmonics (2, 4, 6, …). Bottom: a half-wave antisymmetric signal, f(t + T/2) = −f(t), has only odd harmonics (1, 3, 5, …).")

# chain rule tree
fig,ax=plt.subplots(figsize=(5,3.4))
pos={"z":(1.5,2),"x":(0.5,1),"y":(2.5,1),"t1":(0.5,0),"t2":(2.5,0)}
for a_,b_,l in [("z","x","∂z/∂x"),("z","y","∂z/∂y"),("x","t1","dx/dt"),("y","t2","dy/dt")]:
    p,q=np.array(pos[a_]),np.array(pos[b_]); ax.plot(*np.c_[p,q],color=GR,lw=1.5,zorder=1); m=(p+q)/2; ax.text(m[0]+(-0.55 if q[0]<p[0] else 0.1),m[1],l,fontsize=10,color=R1)
for k,(x_,y_) in pos.items(): ax.add_patch(Circle((x_,y_),0.22,fc="#eef3f8",ec=C,lw=1.5,zorder=2)); ax.text(x_,y_,k[0],ha="center",va="center",zorder=3,fontsize=12)
ax.text(1.5,-0.7,"dz/dt = ∂z/∂x · dx/dt + ∂z/∂y · dy/dt",ha="center",fontsize=10.5)
clean(ax); ax.set_xlim(-0.4,3.4); ax.set_ylim(-0.95,2.35)
save(fig,"chain_rule_tree.png","Dependency tree for z = f(x, y) with x = g(t), y = h(t): multiply the derivatives along each path from z down to t, then add the paths. Every extra intermediate variable adds one more path to the sum.")
json.dump(CAPS,open("/tmp/caps_maths2.json","w"),ensure_ascii=False); print(len(CAPS))
