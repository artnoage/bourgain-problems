"""as r12.py, but large range: five entries in [-R,R], the sixth solved from the quadratic equation.  auditor's code"""
from flow4 import *
from vol2 import V2
def big(names,v,V,R=9,tol=2e-8):
    n=6; G0=gramm(names,np.zeros(6)); Gi=np.linalg.inv(G0); a=Gi@v; bd=v@a; D=bd-V; best=[]
    g=np.arange(-R,R+1); E=np.array(np.meshgrid(*[g]*4,indexing='ij')).reshape(4,-1).T.astype(float)
    for m0 in range(0,R+1):
        A=np.concatenate([np.full((len(E),1),m0),E],1); p=A@a[:5]; Q=np.einsum('ij,jk,ik->i',A,Gi[:5,:5],A); l=A@Gi[:5,5]
        # 1/2 (p+a5 m)^2 = D (1+ (Q+2 l m+Gi55 m^2)/2)
        c2=a[5]**2/2-D*Gi[5,5]/2; c1=p*a[5]-D*l; c0=p*p/2-D*(1+Q/2)
        disc=c1*c1-4*c2*c0; ok=disc>=0; sq=np.sqrt(np.where(ok,disc,0))
        for sg in (1,-1):
            m=(-c1+sg*sq)/(2*c2) if abs(c2)>1e-12 else -c0/c1
            mi=np.round(m); s=1+(Q+2*l*mi+Gi[5,5]*mi*mi)/2; val=bd-0.5*(p+a[5]*mi)**2/np.where(abs(s)<1e-9,np.inf,s); r=abs(val/V-1)
            k=np.where(ok&(s>1e-9)&(r<tol)&(abs(mi)<=40))[0]
            for j in k: best.append((float(r[j]),[int(x) for x in A[j]]+[int(mi[j])]))
    best=sorted(best,key=lambda x:(x[0])); 
    return best[:6],bd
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
            R,bd=big(names,w,V); print('    ',names,'bound %.5f'%bd,[('%.1e'%r,M) for r,M in R])
        sys.stdout.flush()
