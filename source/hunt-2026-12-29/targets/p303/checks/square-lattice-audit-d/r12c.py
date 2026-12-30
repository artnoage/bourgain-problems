"""r = 12: is there an integer vector M with det(G0+MM^T/2)=0 and kernel orthogonal to v (dependent classes)?  auditor's code"""
from flow4 import *
from flow4 import _A6
def dep(names,v):
    G0=gramm(names,np.zeros(6)); Gi=np.linalg.inv(G0); a=Gi@v; s=1+0.5*np.einsum('ij,jk,ik->i',_A6,Gi,_A6); ok=abs(s)<1e-9; A=_A6[ok]; r=abs(A@a)/np.linalg.norm(A@Gi,axis=1); i=np.argsort(r)[:4]
    return [(float(r[j]),[int(x) for x in A[j]],[float(x) for x in np.round(Gi@A[j],3)]) for j in i],ok.sum()
if __name__=='__main__':
    for seed in range(int(sys.argv[1])):
        rng=np.random.default_rng(1200000+seed)
        while True:
            C=norm1(haar(rng)); cr=crit(C)
            if any(c[1] is None for c in cr) or sum(c[3] for c in cr)!=12: continue
            d=info(C)
            if d is not None and d['clo']<1e-6 and len(split(d)[0])==6 and len(split(d)[2])==6: break
        nm,v,NM,V_=split(d)
        print(seed,d['L'],''.join(p[0] for p in d['ph']),'closure %.1e'%d['clo'],[(round(float(t),3),float('%.2g'%s)) for t,s in d['nonreal']][::2])
        for names,w in ((nm,v),(NM,V_)):
            R,k=dep(names,w); print('    ',names,k,[('%.1e'%r,M,K) for r,M,K in R])
        sys.stdout.flush()
