# Reflection group of the regular hyperideal tetrahedron with dihedral angles pi/m (m>=4): convex cocompact after truncation,
# Lambda = complement of a union of round discs with disjoint closures; all bounding circles lie in Lambda.
# Lorentz form Q(x)=x1^2+x2^2+x3^2-x0^2; circle <-> unit spacelike vector.
import numpy as np, sys, pickle
m=int(sys.argv[1]) if len(sys.argv)>1 else 4
rmin=float(sys.argv[2]) if len(sys.argv)>2 else 0.002
J=np.diag([1.,1.,1.,-1.])
# faces: n_i=(cosh-like) : unit vectors p_i of a regular tetrahedron, n_i=(A p_i, B), A^2-B^2=1, <n_i,n_j>=A^2(-1/3)-B^2=-cos(pi/m)
p=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/np.sqrt(3)
c=np.cos(np.pi/m)  # A^2/3+B^2=c, A^2-B^2=1 -> A^2=1+B^2 -> (1+B^2)/3+B^2=c -> B^2=(3c-1)/4
B=np.sqrt((3*c-1)/4); A=np.sqrt(1+B*B)
N=np.hstack([A*p,np.full((4,1),B)])   # disc {x in S^2: <x,p> A > B}
Gram=N@J@N.T
print('Gram faces:\n',np.round(Gram,6))
# vertex circles: v_k orthogonal to n_i, i!=k
V=[]
for k in range(4):
    M=(N[[i for i in range(4) if i!=k]]@J)
    u,s,vt=np.linalg.svd(M); v=vt[-1]; q=v@J@v
    assert q>0
    v=v/np.sqrt(q)
    # orientation: disc {<x,v>_J>0} should be the disc NOT containing the other stuff: contains -p_k direction
    x=np.append(-p[k],1.0)
    if (v@J@x)<0: v=-v
    V.append(v)
V=np.array(V)
print('vertex circles Gram:\n',np.round(V@J@V.T,6))
# generic rotation so that no special point is at infinity, stereographic projection from a point inside a disc (Omega)
rng=np.random.default_rng(5)
# rotate such that direction of -p_0 + small goes to north pole (inside vertex disc 0)
d=-p[0]+0.12*rng.normal(size=3); d/=np.linalg.norm(d)
z=np.array([0,0,1.]); ax=np.cross(d,z); s=np.linalg.norm(ax); co=d@z; K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]])
R=np.eye(3)+K+K@K*((1-co)/s**2)
R4=np.eye(4); R4[:3,:3]=R
N=N@R4.T; V=V@R4.T
# circle v=(a,b,c,d): {x in S^2: a x1+b x2+c x3 - d =0}; stereographic x=(2X,2Y,|z|^2-1)/(1+|z|^2):
# 2aX+2bY+c(|z|^2-1)-d(|z|^2+1)=0 -> (c-d)|z|^2+2(aX+bY)-(c+d)=0 ; normalised: coefficient a_circ=(c-d), b=(a,b), e=-(c+d): |b|^2-a e = a^2+b^2+(c-d)(c+d)=1 OK
def geom(v):
    ac=v[2]-v[3]
    return np.array([-v[0]/ac,-v[1]/ac]),1/abs(ac)
def reflect(v,n): return v-2*(v@J@n)*n
seen={}; frontier=[]
def key(v): return tuple(np.round(v/ max(1,np.abs(v).max()),9))
for v in V:
    seen[key(v)]=v; frontier.append(v)
gen=0
while frontier:
    new=[]
    for v in frontier:
        for n in N:
            w=reflect(v,n)
            k=key(w)
            if k in seen: continue
            ac=abs(w[2]-w[3])
            if 1/ac<rmin*0.25 : continue
            seen[k]=w; new.append(w)
    frontier=new; gen+=1
    if gen>60: break
circ=np.array(list(seen.values()))
C=[geom(v) for v in circ]; cen=np.array([c[0] for c in C]); rad=np.array([c[1] for c in C])
print('number of circles found with radius >=',rmin,':',(rad>=rmin).sum(),' total',len(rad),' max radius',rad.max())
sel=rad>=rmin
pickle.dump((circ[sel],cen[sel],rad[sel]),open(f'tetra_m{m}.pkl','wb'))
# tangency test: |<v,v'>| over pairs from the 4 basic circles to all others (Gamma-invariance)
G=np.abs(V@J@circ.T); mask=G>1+1e-7
print('min |<v,v\'>| over different circles =',G[mask].min(), ' (=1 would mean tangent, <1 crossing); number with | |<v,v>|-1|<1e-7 (same circle):',(~mask).sum(1))
vals=np.unique(np.round(np.sort(G[mask]),6))[:8]; print('smallest values:',vals)
