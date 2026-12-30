# Discrete model of Proposition 3.1 (pointwise good scales): Z_N, N=K^n. X = Cantor set with a hole at every level.
# Y = tree set: every path from the root has a hole at >= alpha*n levels, but the levels depend on the path.
# Norm of 1_X F_N 1_Y (F_N unitary DFT). Compare: same levels for all points / path dependent levels.
import numpy as np, itertools, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def cantor(K,n,A):
    s=np.array([0])
    for _ in range(n): s=(s[:,None]*K+np.array(A)[None,:]).ravel()
    return s
def tree(K,n,m,B,mode):
    # nodes: (prefix value, number of holes still required); restricted level: digits in B(random translate), else all digits
    out=[]
    def rec(p,l,need):
        left=n-l
        if left==0: out.append(p); return
        if mode=='early': r=need>0
        elif mode=='late': r=need>=left
        else: r= need>=left or (need>0 and rng.random()<need/left)
        ds=B if r else range(K)
        for d in ds: rec(p*K+d,l+1,need-(1 if r else 0))
    rec(0,0,m); return np.array(out)
def nrm(X,Y,N):
    M=np.exp(-2j*np.pi*np.outer(X,Y)/N)/np.sqrt(N)
    return np.linalg.norm(M,2)
for K,A,B in [(3,[0,2],[0,2]),(3,[0,1],[0,1]),(4,[0,2,3],[0,1,3])]:
    print('K=%d X digits %s, Y hole digits %s'%(K,A,B))
    nmax={3:7,4:5}[K]
    for mode in ['early','late','path']:
        row=[]
        for n in range(1,nmax+1):
            m=(n+1)//2; X=cantor(K,n,A)
            v=max(nrm(X,tree(K,n,m,B,mode),K**n) for _ in range(6 if mode=='path' and K**n<3000 else 1)); row.append(v)
        print('  %-6s'%mode,' '.join('%.3f'%v for v in row)); sys.stdout.flush()
