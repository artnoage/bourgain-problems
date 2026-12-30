# Monte Carlo: P( min over pairwise different a,b,c,d of |E_a+E_b-E_c-E_d| <= eta ), and |l|=2, (2,-2), (2,-1,-1), box n x n (d=2)
import os
os.environ["OMP_NUM_THREADS"]="1"
import numpy as np, sys, multiprocessing as mp
from sq_box import lap
def minquad(E):
    n=len(E)
    i,j=np.triu_indices(n,1)
    S=E[i]+E[j]; o=np.argsort(S); S=S[o]; I=i[o]; J=j[o]
    best=np.inf
    k=1
    # disjoint pairs: neighbours in sorted list, look ahead until gap >= best
    while True:
        D=S[k:]-S[:-k]
        dis=(I[k:]!=I[:-k])&(I[k:]!=J[:-k])&(J[k:]!=I[:-k])&(J[k:]!=J[:-k])
        if dis.any(): best=min(best,D[dis].min())
        if D.min()>best or k>60: break
        k+=1
    # (2,-1,-1): 2E_a = E_c+E_d
    b3=np.inf
    pos=np.searchsorted(S,2*E)
    for sft in range(-3,3):
        p=np.clip(pos+sft,0,len(S)-1)
        ok=(I[p]!=np.arange(n))&(J[p]!=np.arange(n))
        if ok.any(): b3=min(b3,np.abs(S[p]-2*E)[ok].min())
    b2=np.diff(np.sort(E)).min()
    return best,b3,b2
def work(a):
    seed,n,W,M=a
    rng=np.random.default_rng(seed); T=lap(n)
    out=np.empty((M,3))
    V=rng.uniform(0,W,(M,n*n))
    for s in range(0,M,500):
        B=V[s:s+500]
        H=np.repeat(T[None],len(B),0).copy(); idx=np.arange(n*n); H[:,idx,idx]+=B
        E=np.linalg.eigvalsh(H)
        for q in range(len(B)): out[s+q]=minquad(E[q])
    return out
if __name__=="__main__":
    n=int(sys.argv[1]); M=int(sys.argv[2])
    with mp.Pool(8) as P:
        for W in [float(x) for x in sys.argv[3:]]:
            R=np.concatenate(P.map(work,[(1000+k,n,W,M//40) for k in range(40)]))
            print("box %dx%d W=%g samples %d"%(n,n,W,len(R)))
            for name,c in (("(1,1,-1,-1)",0),("(2,-1,-1)",1),("(1,-1)",2)):
                line="  %-12s "%name
                for e in range(1,9):
                    eta=10.0**(-e); p=(R[:,c]<=eta).mean()
                    line+=" 1e-%d:%.2e"%(e,p)
                print(line)
