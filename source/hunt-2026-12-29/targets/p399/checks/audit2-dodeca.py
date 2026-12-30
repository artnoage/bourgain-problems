# Limit set with circles crossing at right angles: right-angled dodecahedron, reflection in one face removed.
# Gamma = <11 face reflections> is convex cocompact of infinite volume; Omega = orbit of the disc D0 behind the removed face;
# the planes of the 6 faces not adjacent to it have boundary circles inside Lambda, adjacent ones cross at right angles.
import numpy as np, math, sys, time
from collections import deque
rng=np.random.default_rng(0)
p=(1+5**.5)/2
ico=np.array([(0,a,b*p) for a in(1,-1) for b in(1,-1)]+[(a,b*p,0) for a in(1,-1) for b in(1,-1)]+[(b*p,0,a) for a in(1,-1) for b in(1,-1)],float); ico/=np.linalg.norm(ico,axis=1)[:,None]
# rotate so that face 0 points to north pole
n0=ico[0]; e3=np.array([0,0,1.]); v=np.cross(n0,e3); c=n0@e3; Kx=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); Rm=np.eye(3)+Kx+Kx@Kx/(1+c); ico=(Rm@ico.T).T
d=math.atanh(5**-.25); U=np.hstack([math.cosh(d)*ico,np.full((12,1),math.sinh(d))]); J=np.diag([1,1,1,-1.])
G=U@J@U.T; print('Gram values:',sorted(set(np.round(G.ravel(),6))))
adj0=[j for j in range(1,12) if abs(G[0,j])<1e-9]; far=[j for j in range(1,12) if j not in adj0]
def circ(u):
    # plane {x: <u,x>=0}; circle n.v = t on S^2 (u=(a,s): a.v = s); stereographic projection from north pole: v=(2x,2y,|z|^2-1)/(|z|^2+1)
    a,s=u[:3],u[3]; A=a[2]-s; # 2a1x+2a2y+a3(r2-1)-s(r2+1)=0
    cen=-(a[0]+1j*a[1])/A; rad=1/abs(A)*math.sqrt(max(a@a-s*s,0)); return cen,rad
gens=[np.eye(4)-2*np.outer(U[j],U[j]@J) for j in range(1,12)]
print('outer circle of Lambda:',circ(U[0])); 
F=[(j,)+circ(U[j]) for j in far]; 
for f in F: print('circle in Lambda from face',f[0],'centre %.4f%+.4fi radius %.4f'%(f[1].real,f[1].imag,f[2]))
def orbit(rmin):
    seen={tuple(np.round(U[0],4))}; q=deque([U[0]]); out=[]
    while q:
        u=q.popleft(); out.append(circ(u))
        for S in gens:
            w=S@u; k=tuple(np.round(w,4))
            if k in seen: continue
            ce,ra=circ(w)
            if ra<rmin: continue
            seen.add(k); q.append(w)
    return out
def X_cells(ce0,side,h,orb):
    n=int(side/h); g=(np.arange(n)-n/2+.5)*h; Z=ce0+g[None,:]+1j*g[:,None]; keep=np.abs(Z-orb[0][0])<=orb[0][1]+h
    for ce,ra in orb[1:]:
        if ra<=h or abs(ce-ce0)>side+ra: continue
        keep&=~(np.abs(Z-ce)<ra-h)
    return Z[keep],n*n
def norm_op(x,y,h,it=50):
    T=2/h; K=np.empty((len(x),len(y)),np.complex64)
    for i in range(0,len(x),512): K[i:i+512]=np.exp(1j*T*np.log(np.abs(x[i:i+512,None]-y[None,:])))
    K*=h*h/(2*np.pi*h); v=(rng.normal(size=len(y))+1j*rng.normal(size=len(y))).astype(np.complex64); v/=np.linalg.norm(v); s=0
    for _ in range(it): u=K@v; v=np.conj(np.conj(u)@K); s=np.linalg.norm(v); v/=s
    return math.sqrt(s)
# two orthogonal circles in Lambda and their crossing points
best=None
for a in range(len(F)):
    for b in range(a):
        ja,ca,ra=F[a]; jb,cb,rb=F[b]
        if abs(G[ja,jb])>1e-9: continue
        D=abs(ca-cb); t=(D*D+ra*ra-rb*rb)/(2*D); hh=math.sqrt(ra*ra-t*t); e=(cb-ca)/D
        P,Q=ca+t*e+1j*hh*e,ca+t*e-1j*hh*e
        if best is None or abs(P-Q)>abs(best[2]-best[3]): best=(F[a],F[b],P,Q)
C1,C2,P,Q=best; D=abs(P-Q); print('orthogonal circles from faces',C1[0],C2[0],'crossing points',np.round(P,4),np.round(Q,4),'distance %.4f'%D)
if __name__=='__main__':
    side=.55*D
    prev=None
    for q in [25,50,100,150,200]:
        h=D/q/2; t0=time.time(); orb=orbit(h*.8); x,n1=X_cells(P,side,h,orb); y,n2=X_cells(Q,side,h,orb)
        # full squares and neighbourhoods of the two circles for comparison
        s=norm_op(x,y,h); 
        cx=x[np.abs(np.abs(x-C1[1])-C1[2])<h]; cy=y[np.abs(np.abs(y-C2[1])-C2[2])<h]; sc=norm_op(cx,cy,h)
        line='D/h=%d discs=%d cells %d/%d, %d/%d  norm=%.4f  |  C1(h),C2(h) only: %.4f'%(2*q,len(orb),len(x),n1,len(y),n2,s,sc)
        if prev: line+='  exponents %.3f, %.3f'%(math.log(prev[1]/s)/math.log(prev[0]/h),math.log(prev[2]/sc)/math.log(prev[0]/h))
        prev=(h,s,sc); print(line,' %.0fs'%(time.time()-t0)); sys.stdout.flush()
