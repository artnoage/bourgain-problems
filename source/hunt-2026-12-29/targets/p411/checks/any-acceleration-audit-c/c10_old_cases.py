"""The two half boxes of c10_test.py with a wrong signature (a zero lies almost on the circle).
(a) same circle, many more nodes;  (b) radius in [r,3r/2] chosen as in (10.4) (largest minimum of the relevant determinants on the circle)."""
import mpmath as mp, sys, io, contextlib
src=open('c10_test.py').read().split("if __name__ == '__main__':")[0]
exec(compile(src,'c10_test_mod','exec'))
mp.mp.dps=110
gold=(mp.sqrt(5)-1)/2; sq2=mp.sqrt(2)-1
two=Model([(2,'1.7',0),(1,'0.4','0.7')],gold)
two2=Model([(1,'1.2',0),(2,'1.2','1.1'),(3,'0.3','2.0')],sq2)
cases=[('acc2 quadratic',two,32,24,'0.223','0.11','0.03',['-1.1','-2','60']),
       ('3 harmonics linear',two2,30,22,'0.31','0.07','0.04',['-1.3','-6'])]
def side_vals(M,z,e,K,q,s):
    vals=[M.v(z+s*j*M.om) for j in range(1,K+1)]
    return dets(vals,e)[K],dets(vals[1:],e)[K-1],dets(vals[q+1:],e)[-1]
def analyse(name,M,K,q,x0,c,rp,ec,s,n):
    eh=lambda t: mp.fsum([mp.mpf(a)*(t-c)**i for i,a in enumerate(ec)])
    th=[mp.expjpi(2*(mp.mpf(k)+mp.mpf(1)/2)/n) for k in range(n)]
    dat=[side_vals(M,x0+c+rp*w,eh(c+rp*w),K,q,s) for w in th]
    Q=[d[0] for d in dat]; p=winding(Q); p1=winding([d[2] for d in dat])
    m=[d[1]/d[0] for d in dat]; P=p+2
    def form(idx):
        mom=[(mp.fsum([th[i]**(k+1)*m[i] for i in idx])/len(idx)).real for k in range(2*P-1)]
        H=mp.matrix(P,P)
        for i in range(P):
            for j in range(P): H[i,j]=mom[i+j]
        return H
    H=form(range(n))
    w=sorted(list(mp.eigsy(H,eigvals_only=True)),key=lambda x:-abs(x))
    sig=sum(1 if x>0 else -1 for x in w[:p])
    n1,g1=count(M,x0+c+rp,eh(c+rp),K,s); n0,g0=count(M,x0+c-rp,eh(c-rp),K,s)
    mn=min(mp.log(abs(f)) for f in Q)-max(mp.log(abs(f)) for f in Q)
    print('%s side %s radius %s nodes %d: p=%d p1=%d signature %d change of count %d %s | smallest nonzero eigenvalue %s, next %s | log(min/max) of |Q| on the circle %s, gap at the ends %.1e'%(
        name,'R' if s==1 else 'L',mp.nstr(rp,8),n,p,p1,sig,n1-n0,'AGREE' if sig==n1-n0 else 'DIFFERENT',mp.nstr(abs(w[p-1]),3),mp.nstr(abs(w[p]),3),mp.nstr(mn,4),min(g0,g1))); sys.stdout.flush()
for (nm,M,K,q,x0,c,rp,ec) in cases:
    x0,c,r=mp.mpf(x0),mp.mpf(c),mp.mpf(rp)
    eh=lambda t: mp.fsum([mp.mpf(a)*(t-c)**i for i,a in enumerate(ec)])
    for s in (1,-1): analyse(nm,M,K,q,x0,c,r,ec,s,12000)
    # choice of the radius as in (10.4)
    best=None
    mp.mp.dps=40
    for i in range(26):
        rr=r*(1+mp.mpf(i)/50); lo=mp.mpf(0)
        for s in (1,-1):
            d=[side_vals(M,x0+c+rr*mp.expjpi(2*(mp.mpf(k)+mp.mpf(1)/2)/300),eh(c+rr*mp.expjpi(2*(mp.mpf(k)+mp.mpf(1)/2)/300)),K,q,s) for k in range(300)]
            for j in (0,2):
                l=[mp.log(abs(u[j])) for u in d]; lo=min(lo,min(l)-max(l))
        # real points of the circle are the places where a real zero is closest
        for s in (1,-1):
            for t in (c+rr,c-rr):
                n0,g0=count(M,x0+t,eh(t),K,s); lo=min(lo,mp.log(g0)*3)
        if best is None or lo>best[0]: best=(lo,rr)
    mp.mp.dps=110
    for s in (1,-1): analyse(nm,M,K,q,x0,c,best[1],ec,s,3000)
