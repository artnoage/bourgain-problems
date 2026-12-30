"""Coins with r=16 moved to m_13 = 0 (failure of (M1)): which rational vectors of T_+ and T_- become orthogonal to x_+ and x_-?"""
import numpy as np, pickle, itertools, sys
from flow2 import *
from flow import B
from t3 import expH
import sympy as sp
# lattice part: octahedron model of the 12 faces = edges {u,u'}; Theta_f.Theta_g = 1 iff in a common triangle
def lattice():
    V=[(i,s) for i in range(3) for s in (1,-1)]; E=[frozenset((a,b)) for a in V for b in V if a<b and a[0]!=b[0]]
    neg=lambda e: frozenset((i,-s) for i,s in e)
    G=sp.zeros(12,12)
    for i,e in enumerate(E):
        for j,f in enumerate(E):
            if i==j: G[i,j]=-2
            elif len(e&f)==1:
                (a,),(b,)=e-f,f-e
                if a[0]!=b[0]: G[i,j]=1
    p=(2,1); faces=[frozenset((p,u)) for u in ((0,1),(1,1),(0,-1),(1,-1))]
    res=[]
    for sign in (1,-1):       # sign=+1: delta (difference), -1: sum type
        rhs=sp.zeros(12,1)
        for i,f in enumerate(faces): rhs[E.index(f)]+=(-1)**i; rhs[E.index(neg(f))]-=sign*(-1)**i
        sol=sp.Matrix(G).gauss_jordan_solve(rhs)[0]; sol=sol.subs({s:0 for s in sol.free_symbols}); res.append((sol.T*rhs)[0])
    return res
print('squares of alpha_Pi+sigma alpha_Pi and alpha_Pi-sigma alpha_Pi (t=1,k=0):',lattice())
def minor(C): return C[0,0]*C[2,2]-C[0,2]*C[2,0]
def move(C,steps=200):
    """steepest path to m_13 = 0 keeping the word"""
    ref=None; d=info(C); ref=(d['ph'],d['th'])
    for it in range(steps):
        m=minor(C); 
        if abs(m)<1e-7: break
        g=np.array([(minor(C@expH(b,1e-6))-minor(C@expH(b,-1e-6)))/2e-6 for b in B]); A=np.stack([g.real,g.imag]); 
        goal=-m if abs(m)<0.05 else -m*0.1
        dx=np.linalg.pinv(A)@np.array([goal.real,goal.imag]); 
        if np.linalg.norm(dx)>.1: dx*=.1/np.linalg.norm(dx)
        C1=C@expH(np.tensordot(dx,B,1),1.); d=info(C1,ref)
        if d is None: return None
        C=C1; ref=(d['ph'],d['th'])
    return C,ref,abs(minor(C))
Q=pickle.load(open('q4ok.pkl','rb')); done=0
Q=sorted(Q,key=lambda r: abs(minor(r['C'])))
for r in Q[:40]:
    m=move(r['C'])
    if m is None or m[2]>1e-6: continue
    C,ref,mm=m; d=info(C,ref); 
    nm=[k for k in d['v'] if k[0] in 'abch']; NM=[k for k in d['v'] if k[0] in 'ABCG']
    s=[]
    for names in (NM,nm):
        v=np.array([d['v'][k] for k in names]); n=len(names)
        A=np.array(list(itertools.product((-2,-1,0,1,2),repeat=n)),float); A=A[np.any(A!=0,axis=1)]
        r_=abs(A@v); o=np.argsort(r_)[:6]; s.append([(float('%.1e'%r_[i]),dict((names[j],int(A[i][j])) for j in range(n) if A[i][j])) for i in o])
        base=np.abs(v).min()
    # integer patterns of both sides
    print(d['L'],'|m_13|=%.1e'%mm,'closure %.1e'%d['clo'],'pattern T_-',r['pat'][0]); 
    for t,x in zip(('T_+','T_-'),s): print('   ',t,'smallest pairings with coefficients in -2..2:',x[:4])
    done+=1
    if done>=4: break
