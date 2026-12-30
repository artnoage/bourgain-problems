"""Absolute projection constant of Lip(V_k)/const with the path metric of the gasket graph (n=2), i.e. of the cycle-constraint space
{(f(q)-f(p))_e} in l_infty^{edges}.  LP: min ||P||, P: l_infty^E -> X, P|_X = id.  Numerical evidence only."""
import numpy as np, itertools, scipy.sparse as sp, time, sys
from scipy.optimize import linprog
def graph(k,n=2):
    V0=[tuple(int(i==j) for j in range(n+1)) for i in range(n+1)]
    # integer barycentric coordinates with denominator 2^k
    cells=[[tuple(2**k*c for c in v) for v in V0]]
    for j in range(k):
        new=[]
        for c in cells:
            for i in range(n+1): new.append([tuple((a+b)//2 for a,b in zip(v,c[i])) for v in c])
        cells=new
    pts=sorted({v for c in cells for v in c}); idx={v:i for i,v in enumerate(pts)}
    E=[(idx[c[a]],idx[c[b]]) for c in cells for a,b in itertools.combinations(range(n+1),2)]
    return pts,E
def projconst(k,n=2):
    pts,E=graph(k,n); m=len(E); N=len(pts)
    B=np.zeros((m,N)); 
    for e,(a,b) in enumerate(E): B[e,b]=1; B[e,a]=-1
    # group of symmetries (permutations of coordinates), acting on edges with signs
    G=[]
    pi={p:i for i,p in enumerate(pts)}; ei={}
    for e,(a,b) in enumerate(E): ei[(a,b)]=(e,1); ei[(b,a)]=(e,-1)
    for s in itertools.permutations(range(n+1)):
        perm=[pi[tuple(p[s[i]] for i in range(n+1))] for p in pts]
        G.append([ei[(perm[a],perm[b])] for a,b in E])
    # orbits of entries (i,j) of P (m x m), signed; P_{g i,g j}=sgn P_{i,j}
    orb=-np.ones((m,m),int); sg=np.zeros((m,m),int); reps=[]; zero=set()
    for i in range(m):
        for j in range(m):
            if orb[i,j]>=0: continue
            o=len(reps); reps.append((i,j))
            for g in G:
                gi,si=g[i]; gj,sj=g[j]
                if orb[gi,gj]==o and sg[gi,gj]!=si*sj: zero.add(o)
                orb[gi,gj]=o; sg[gi,gj]=si*sj
    q=len(reps)
    # row orbits
    rowrep=[]; seen=set()
    for i in range(m):
        if i in seen: continue
        rowrep.append(i)
        for g in G: seen.add(g[i][0])
    # variables: P_o = u_o - v_o, t.  constraints: rows sum |P| <= t; P B = B (P|_X=id); range in X: C P = 0 with C cycle space
    # range in X: P = B F  -> column of P are in range(B): left null space of B
    U,s,_=np.linalg.svd(B); r=int((s>1e-9).sum()); C=null_cycles(E,N)
    rows=[];cols=[];vals=[];b=[];rr=0
    for i in rowrep:
        Bi=B
        for v in range(N):
            nz=np.nonzero(B[:,v])[0]
            for j in nz: rows.append(rr); cols.append(orb[i,j]); vals.append(sg[i,j]*B[j,v])
            b.append(B[i,v]); rr+=1
    colrep=rowrep
    for c in C:
        for j in range(m):
            for e,sgn in c: rows.append(rr); cols.append(orb[e,j]); vals.append(sgn*sg[e,j])
            b.append(0); rr+=1
    A=sp.csr_matrix((vals,(rows,cols)),shape=(rr,q))
    A=sp.hstack([A,-A,sp.csr_matrix((rr,1))]).tocsr()
    rows=[];cols=[];vals=[]
    for a,i in enumerate(rowrep):
        for j in range(m): rows+= [a,a]; cols+=[orb[i,j],q+orb[i,j]]; vals+=[1,1]
        rows.append(a); cols.append(2*q); vals.append(-1)
    Au=sp.csr_matrix((vals,(rows,cols)),shape=(len(rowrep),2*q+1))
    c=np.zeros(2*q+1); c[-1]=1
    bd=[(0,0) if (o%q in zero) else (0,None) for o in range(2*q)]+[(0,None)]
    res=linprog(c,A_ub=Au,b_ub=np.zeros(len(rowrep)),A_eq=A,b_eq=b,bounds=bd,method='highs-ipm' if k>=3 else 'highs')
    return res.fun,res.status,m,N
def null_cycles(E,N):
    """fundamental cycles as lists (edge,sign)"""
    par=[-1]*N; pe=[None]*N; dep=[0]*N; adj=[[] for _ in range(N)]
    for e,(a,b) in enumerate(E): adj[a].append((b,e,1)); adj[b].append((a,e,-1))
    seen=[False]*N; seen[0]=True; st=[0]; tree=set()
    from collections import deque
    dq=deque([0])
    while dq:
        a=dq.popleft()
        for b,e,s in adj[a]:
            if not seen[b]: seen[b]=True; par[b]=a; pe[b]=(e,s); dep[b]=dep[a]+1; tree.add(e); dq.append(b)
    C=[]
    for e,(a,b) in enumerate(E):
        if e in tree: continue
        c=[(e,1)]  # a->b then b->root, root->a
        x=b
        up={}
        while par[x]>=0: up[pe[x][0]]=up.get(pe[x][0],0)-pe[x][1]; x=par[x]
        x=a
        while par[x]>=0: up[pe[x][0]]=up.get(pe[x][0],0)+pe[x][1]; x=par[x]
        c+=[(k,v) for k,v in up.items() if v!=0]; C.append(c)
    return C
if __name__=='__main__':
    for k in [int(a) for a in sys.argv[1:]]:
        t=time.time(); print('k=%d'%k,projconst(k),'time %.1f'%(time.time()-t),flush=True)
