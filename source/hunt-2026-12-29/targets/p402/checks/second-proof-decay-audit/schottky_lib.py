"""Exponents of the data of Section 4 from Z_m(alpha)=sum_{|w|=m} s_w^alpha (Lemma 4.1): root of Z_{m+1}(a)=Z_m(a)."""
import numpy as np, math
def gens(p,r,th,bar):
    M=[]
    for a in range(len(p)):
        b=bar[a]; s=np.sqrt(-th[a]*r[a]*r[b]+0j)
        M.append(np.array([[p[a],-p[a]*p[b]+th[a]*r[a]*r[b]],[1,-p[b]]],dtype=complex)/s)
    return M
def words(M,bar,m):
    k=len(M); cur=[(M[a][None,:,:],a) for a in range(k)]
    lev=[np.concatenate([np.abs(x[:,1,0]) for x,_ in cur])]
    for _ in range(m-1):
        new=[]
        for x,a in cur:
            for b in range(k):
                if b!=bar[a]: new.append((x@M[b],b))
        cur=[(np.concatenate([x for x,l in new if l==b]),b) for b in range(k)]
        lev.append(np.concatenate([np.abs(x[:,1,0]) for x,_ in cur]))
    return lev
def delta(lev,i):
    f=lambda a: math.log(np.sum(lev[i+1]**(-2*a)))-math.log(np.sum(lev[i]**(-2*a)))
    lo,hi=1e-4,2.5
    for _ in range(60):
        mid=(lo+hi)/2
        if f(mid)>0: lo=mid
        else: hi=mid
    return lo
