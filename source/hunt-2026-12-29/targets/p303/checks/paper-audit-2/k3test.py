# cheap checks for Section 8
import numpy as np, itertools
from scipy.spatial import ConvexHull
rng=np.random.default_rng(3)
# 1. polytope
e=[np.array(v,float) for v in ((1,0,0),(0,1,1),(0,1,0),(1,0,1))]     # e1+e2 = e3+e4 = (1,1,1), lattice Z^3 ?
print('relation', e[0]+e[1], e[2]+e[3], 'dets', [round(np.linalg.det(np.array([e[i] for i in t]))) for t in itertools.combinations(range(4),3)])
pts={I:sum((e[i] for i in I),np.zeros(3)) for r in range(5) for I in itertools.combinations(range(4),r)}
P=np.array(list({tuple(v) for v in pts.values()}))
H=ConvexHull(P)
fac={}
for eq,s in zip(H.equations,H.simplices):
    fac.setdefault(tuple(np.round(eq,6)),set()).update(int(i) for i in range(len(P)) if abs(P[i]@eq[:3]+eq[3])<1e-9)
fac=[frozenset(v) for v in fac.values()]
V=sorted(set().union(*fac)); print('vertices',len(V),'facets',len(fac),'facet sizes',sorted(len(f) for f in fac))
edges={frozenset(f&g) for f in fac for g in fac if f!=g and len(f&g)==2}
print('edges',len(edges),'valencies',sorted(sum(v in E for E in edges) for v in V))
inner=[p for p in itertools.product(range(-1,4),repeat=3) if all(np.dot(eq[:3],p)+eq[3]<-1e-9 for eq in H.equations)]
print('interior lattice points',inner)
Ad=np.array([[1 if f!=g and len(f&g)==2 else 0 for g in fac] for f in fac])
print('spectrum of Ad',np.round(np.linalg.eigvalsh(Ad),6))
# primitive normals and lattice distance to the centre
ok=[]
for f in fac:
    p=np.array([P[i] for i in f]); n=np.cross(p[1]-p[0],p[2]-p[0]); n=n/np.gcd.reduce(np.abs(np.round(n)).astype(int)); ok.append(abs(n@(np.array([1,1,1])-p[0])))
print('lattice distances',set(np.round(ok,9)))
# 2. identities
def unitary(n=4):
    Z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); Q,R=np.linalg.qr(Z); return Q@np.diag(np.diag(R)/abs(np.diag(R)))
C=unitary(); minor=lambda I,J: np.linalg.det(C[np.ix_([i-1 for i in I],[j-1 for j in J])]) if I else 1
m=lambda *I: minor(I,I)
print('Sylvester',abs(m(3)*m(1,2,3)-m(1,3)*m(2,3)+minor((1,3),(2,3))*minor((2,3),(1,3))), abs(m(1)*m(1,3,4)-m(1,3)*m(1,4)+minor((1,3),(1,4))*minor((1,4),(1,3))))
print('Jacobi',max(abs(m(*[j for j in range(1,5) if j not in I])-np.linalg.det(C)*np.conj(m(*I))) for r in range(1,4) for I in itertools.combinations(range(1,5),r)))
x,y,z=[rng.normal()+1j*rng.normal() for _ in range(3)]
d=np.array([z*x,z/x,z*y,z/y]); p=lambda d: np.linalg.det(np.eye(4)-np.diag(d)@C)
print('(8.12)',abs(np.conj(p(1/np.conj(d)))-p(d)/(z**4*np.linalg.det(C))))
# 3. number of critical levels w: zeros of the discriminant of the quartic X^2 disc_Y in C^*
def quart(z):
    YS=np.exp(2j*np.pi*np.arange(3)/3); XS=1.1*np.exp(2j*np.pi*np.arange(8)/8); val=[]
    for X in XS:
        f=[np.linalg.det(np.eye(4)-np.diag([z*X,z/X,z*Y,z/Y])@C)*Y for Y in YS]
        co=[sum(f[j]*YS[j]**(-k) for j in range(3))/3 for k in range(3)]
        val.append(X*X*(co[1]**2-4*co[2]*co[0]))
    return np.array([sum(val[j]*XS[j]**(-k) for j in range(8))/8 for k in range(5)])
def disc4(q):
    r=np.roots(q[::-1]); return q[4]**6*np.prod([(r[i]-r[j])**2 for i in range(4) for j in range(i)])
n=96; zs=np.exp(1j*np.pi*np.arange(n)/n); D=np.array([disc4(quart(t)) for t in zs])   # function of w=z^2
co=np.fft.fft(D)/n; big=[k if k<n//2 else k-n for k in range(n) if abs(co[k])>1e-9*abs(co).max()]
print('powers of w in the discriminant: from',min(big),'to',max(big),'-> number of zeros in C^* =',max(big)-min(big))
