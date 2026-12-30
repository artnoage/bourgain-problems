# Spectral gap of Lemma 5.1 for larger m (floating point, own code)
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, sys
exec(open('t1_finite.py').read().split('# (C2)')[0].replace('print(','(lambda *a,**k:None)('))
D=44
def build(m):
    E=[c*D+n for c in range(m+1) for n in range(D) if n not in sw]+[m*D+n for n in sorted(sw)]
    pos={n:i for i,n in enumerate(E)}
    rows=set()
    def add(d,s):
        t=tuple(sorted((pos[n+s],x) for n,x in d.items())); u=tuple((a,-x) for a,x in t)
        if u not in rows: rows.add(t)
    for j in range(m):
        for d in K0: add(d,j*D)
        add(L2,j*D); add(L3,j*D)
    for j in range(m+1): add(L1,j*D)
    add(S0,m*D); add(S1,m*D)
    r,c,v=[],[],[]
    for a,t in enumerate(sorted(rows)):
        for b,x in t: r.append(a);c.append(b);v.append(float(x))
    return E,pos,sp.csr_matrix((v,(r,c)),shape=(len(rows),len(E)))
for m in (1,2,4,8,12,16,24,32,48,64):
    E,pos,K=build(m); G=(K.T@K).toarray()
    w=np.linalg.eigvalsh(G); nul=int((w<1e-9*w[-1]).sum())
    exp=2*(m+1)+1+3+(m+2)
    cnt=np.asarray((abs(K)>0).sum(axis=0)).ravel()
    print("m=%2d modes=%4d harmonics=%5d null=%3d expected=%3d gap=%.4e gap*(m+1)^4=%.3e largest=%.1f max harmonics per mode=%d"%(m,len(E),K.shape[0],nul,exp,w[nul],w[nul]*(m+1)**4,w[-1],cnt.max()),flush=True)
