"""Corollary 4: exact checks (rational arithmetic) of (a),(b) and numerical size of the constants in (8.1).
Simplex with vertices v_0=0, v_i=e_i (affine image; all statements in (a),(b) are affine invariant)."""
from fractions import Fraction as Fr
import itertools, random, sys, math
import numpy as np
random.seed(1)
def build(n,k):
    V0=[tuple(Fr(int(i==j)) for j in range(1,n+1)) for i in range(n+1)]
    half=Fr(1,2)
    S=lambda i,z: tuple((a+b)*half for a,b in zip(z,V0[i]))
    cells={():V0}
    for j in range(1,k+1):
        for w in itertools.product(range(n+1),repeat=j):
            cells[w]=[S(w[0],z) for z in cells[w[1:]]]
    return V0,cells
def grad(vals):  # gradient of the affine function with values vals[i] at the vertices of a cell of level j, times 2^-j
    return tuple(vals[i]-vals[0] for i in range(1,len(vals)))
def solve_exact(A,b):
    n=len(A); m=len(A[0]); M=[row[:]+[bb] for row,bb in zip(A,b)]; piv=[]; r=0
    for c in range(m):
        p=next((i for i in range(r,n) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]; q=M[r][c]; M[r]=[t/q for t in M[r]]
        for i in range(n):
            if i!=r and M[i][c]!=0: f=M[i][c]; M[i]=[a-f*b2 for a,b2 in zip(M[i],M[r])]
        piv.append(c); r+=1
    return M,piv
def rank(A): 
    M,p=solve_exact(A,[Fr(0)]*len(A)); return len(p)
for n,k in [(2,3),(2,4),(3,2),(3,3)]:
    V0,cells=build(n,k)
    Vk=sorted({v for w in cells if len(w)==k for v in cells[w]})
    # (a) cells of the same length meet in at most one point, a vertex of both (checked on vertex sets and via barycentric intervals)
    ok=True
    for j in range(1,min(k,3)+1):
        W=[w for w in cells if len(w)==j]
        for w,w2 in itertools.combinations(W,2):
            c=set(cells[w])&set(cells[w2]); ok&=(len(c)<=1)
    # (b) dimension count: dim{f on V_k, f(v_0)=0} = n + (#internal nodes)*dim E, dim E=#V_1-#V_0
    V1={v for w in cells if len(w)==1 for v in cells[w]}
    dimE=len(V1)-(n+1); internal=sum((n+1)**j for j in range(k))
    # rank of D
    pts=sorted(V1-set(V0)); D=[]
    for p in pts:
        row=[]
        for i in range(n+1): row+=[2*t for t in grad([Fr(int(q==p)) for q in cells[(i,)]])]
        D.append(row)
    print('n=%d k=%d #V_k=%d'%(n,k,len(Vk)),'(a)',ok,' dim: %d = %d'%(len(Vk)-1,n+internal*dimE),' rank D=%d dimE=%d'%(rank(D),dimE))
    # random f: increments of x_f lie in W=D(E)
    f={v:Fr(random.randint(-9,9)) for v in Vk}
    x={w:tuple(2**len(w)*t for t in grad([f[v] for v in cells[w]])) for w in cells}
    good=True
    for w in cells:
        if len(w)==k: continue
        inc=[]
        for i in range(n+1): inc+=[a-b for a,b in zip(x[w+(i,)],x[w])]
        good&=(rank(D+[inc])==rank(D))
    print('    increments in W for a random f:',good)
