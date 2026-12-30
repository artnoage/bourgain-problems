"""max of path metric / Euclidean metric on V_k (regular simplex, n=2,3): the constant in the right inequality of (8.1)."""
import numpy as np, itertools
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import shortest_path
def simplex(n):
    A=np.eye(n+1); A=A-A.mean(0); U,s,Vt=np.linalg.svd(A); X=A@Vt[:n].T; return X/np.linalg.norm(X[0]-X[1])
for n,ks in [(2,range(1,7)),(3,range(1,5)),(4,range(1,4))]:
    V0=simplex(n)
    for k in ks:
        cells=[V0]
        for _ in range(k): cells=[(c+V0[i])/2 for i in range(n+1) for c in cells]
        pts={}; X=[]; E=[]
        for c in cells:
            ids=[]
            for v in c:
                key=tuple(np.round(v*2**k*1e4).astype(int))
                if key not in pts: pts[key]=len(X); X.append(v)
                ids.append(pts[key])
            E+=list(itertools.combinations(ids,2))
        X=np.array(X); E=np.array(E); N=len(X); w=np.linalg.norm(X[E[:,0]]-X[E[:,1]],axis=1)
        G=coo_matrix((w,(E[:,0],E[:,1])),shape=(N,N)).tocsr()
        D=shortest_path(G,directed=False); d=np.linalg.norm(X[:,None]-X[None],axis=2)+np.eye(N)
        print('n=%d k=%d #V_k=%d  max path/Euclid = %.5f'%(n,k,N,(D/d).max()))
