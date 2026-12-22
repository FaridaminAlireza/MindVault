# Illustration scripts: python3 <script>.py <output folder>  (writes PNGs; copy them into attachments/illustrations)
import numpy as np, matplotlib, sys
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Polygon, Circle, Arc, FancyArrowPatch, Rectangle, FancyBboxPatch
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False})
C="#1f4e79"; R1="#c0504d"; G="#4f8a3a"; O="#d68a1a"; P="#7a4fa0"; GR="#555"; LB="#9dc3e6"
OUTS=sys.argv[1:]
CAPS={}
def save(fig,name,cap):
    for o in OUTS: fig.savefig(f"{o}/{name}",dpi=200,bbox_inches="tight")
    plt.close(fig); CAPS[name]=cap
def dot(ax,p,lab=None,off=(0.06,0.06),c="k",fs=11):
    ax.plot(p[0],p[1],"o",color=c,ms=5,zorder=5)
    if lab: ax.text(p[0]+off[0],p[1]+off[1],lab,fontsize=fs)
def clean(ax): ax.set_aspect("equal"); ax.axis("off")
def arrow(ax,a,b,c="k",lw=1.5,ms=12,ls="-",cs="arc3"):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle="-|>",mutation_scale=ms,color=c,lw=lw,ls=ls,connectionstyle=cs,shrinkA=0,shrinkB=0))
def angle_arc(ax,V,P1,P2,r=0.3,c="k",lw=1.5):
    a1=np.degrees(np.arctan2(*(P1-V)[::-1])); a2=np.degrees(np.arctan2(*(P2-V)[::-1]))
    d=(a2-a1)%360
    if d>180: a1,d=a2,360-d
    ax.add_patch(Arc(V,2*r,2*r,theta1=a1,theta2=a1+d,color=c,lw=lw))
    m=np.radians(a1+d/2); return V+np.array([np.cos(m),np.sin(m)])*r*1.6
def ang(V,P1,P2):
    u,v=P1-V,P2-V; return np.degrees(np.arccos(u@v/np.linalg.norm(u)/np.linalg.norm(v)))
