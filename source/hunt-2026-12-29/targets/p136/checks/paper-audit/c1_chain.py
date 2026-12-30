# exact checks of Section 5.1 and 6.1 (integers / rationals only)
from fractions import Fraction as Fr
import itertools, math
import sympy as sp

def poly_mul(p,q):
    r=[0]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q): r[i+j]+=a*b
    return r
cub=[-1,3,-3,1]            # (z-1)^3
def vec(p,shift,n):
    v=[0]*n
    for i,a in enumerate(p): v[i+shift]+=a
    return v
def rank(M): return sp.Matrix(M).rank()

for B,m in [(2,4),(2,5),(3,4),(5,4),(7,5)]:
    n=5*m+5
    ks=[vec(poly_mul(cub,[-1,0,0,0,0,B]),i,n) for i in range(5*m-3)]
    Y=[vec(cub,5*m+io-1,n) for io in (1,2)]
    fr=[2*i+2 for i in range(n)]
    for k in ks+Y:
        assert sum(k)==0 and sum(a*f for a,f in zip(k,fr))==0 and sum(a*f*f for a,f in zip(k,fr))==0
    assert all(sum(map(abs,k))==8*(B+1) for k in ks)
    sharp=lambda y:[Fr(y[i%5],B**(i//5)) for i in range(n)]
    y1=[-1,3,-3,1,0]; y2=[0,-1,3,-3,1]
    U=[sharp(y1),sharp(y2)]
    Tn=[sharp([r**s for r in range(5)]) for s in range(3)]
    Q=[[i**s for i in range(n)] for s in range(3)]
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    assert rank(ks)==5*m-3
    assert all(dot(k,u)==0 for k in ks for u in U)
    assert all(dot(v,w)==0 for v in ks+U+Y for w in Tn+Q)
    assert rank(ks+U)==5*m-1 and rank(ks+U+Y)==5*m-1 and rank(ks+U+Tn+Q)==n
    kap=Fr(1,B**m)
    for io,(yy,yo) in enumerate(((y1,y2),(y2,y1))):
        assert dot(Y[io],sharp(yy))==kap*20 and dot(Y[io],sharp(yo))==-15*kap
    G=sp.Matrix([[dot(a,b) for b in ks] for a in ks])
    import numpy as np
    ev=np.linalg.eigvalsh(np.array(G.tolist(),dtype=float))
    print("B,m",B,m,"det Gram",G.det(),"eig min/max",ev[0],ev[-1],"bounds kappa^46=%.2e 64(B+1)^2=%d"%(float(kap)**46,64*(B+1)**2))
    assert G.det()>=1 and ev[-1]<=64*(B+1)**2 and ev[0]>=float(kap)**46
print("log(8(B+1))/log B, B=2..6:",[round(math.log(8*(B+1))/math.log(B),4) for B in range(2,7)])
# k_P
kP={1:-1,3:3,5:-3,7:1}
print("k_P moments",[sum(v*f**s for f,v in kP.items()) for s in range(3)], sum(v*v for v in kP.values()))
# switch frequencies pairwise different
seen={}
for B in range(2,60):
    for s in range(B,B+60):
        nf=2**s+2*B+1
        assert nf not in seen and nf%2==1 and nf>=9,(B,s,seen.get(nf))
        seen[nf]=(B,s)
print("switch frequencies distinct for B<60, 60 values of m each; smallest:",sorted(seen)[:5])
# projection y*
r=sp.symbols('r')
T=sp.Matrix([[1]*5,list(range(5)),[i*i for i in range(5)]])
Pj=sp.eye(5)-T.T*(T*T.T).inv()*T
ys=Pj*sp.Matrix([0,1,0,0,0]); print("y* =",list(ys)," |y*|^2 =",(ys.T*ys)[0], " y*_1 =",ys[1], " bound 2*rho*y1 >=",2/16*math.sqrt(22/35*0.75))
