"""r = 12 (q = 2): six independent classes on each side; exists an integer vector M with (8.1) and v.G^-1.v = V (V from an independent accurate integral), signature (1,5)?  auditor's code"""
from flow4 import *
from flow4 import _A6
from vol2 import V2
def srch(names,v,V,tol=3e-8):
    G0=gramm(names,np.zeros(6)); a=np.linalg.solve(G0,v); Gi=np.linalg.inv(G0); s=1+0.5*np.einsum('ij,jk,ik->i',_A6,Gi,_A6); ok=s>1e-9; A=_A6[ok]; val=v@a-0.5*(A@a)**2/s[ok]
    r=abs(val/V-1); i=np.argsort(r)[:4]; return [(r[j],A[j].astype(int)) for j in i],v@a,(r<1e-3).sum()
if __name__=='__main__':
    for seed in range(int(sys.argv[1])):
        rng=np.random.default_rng(1200000+seed)
        while True:
            C=norm1(haar(rng)); cr=crit(C)
            if any(c[1] is None for c in cr) or sum(c[3] for c in cr)!=12: continue
            d=info(C)
            if d is not None and d['clo']<1e-6 and len(split(d)[0])==6 and len(split(d)[2])==6: break
        nm,v,NM,V_=split(d); V=V2(qarr(C),cr)[0]
        print(seed,d['L'],''.join(p[0] for p in d['ph']),'closure %.1e'%d['clo'],'V %.7f'%V)
        for names,w in ((nm,v),(NM,V_)):
            R,bd,num=srch(names,w,V); print('    ',names,'bound %.5f'%bd,'number within 1e-3: ',num,[('%.1e'%r,list(M)) for r,M in R])
