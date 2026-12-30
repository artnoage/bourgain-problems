import mpmath as mp, random, sys
from mirror_common import *
mp.mp.dps=60
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 3); N=int(sys.argv[2]) if len(sys.argv)>2 else 8
n=2400
for trial in range(N):
    l1,l2,ph=random.uniform(1.0,2.0),random.uniform(0,1.5),random.uniform(0,6.28)
    x,x2=mp.mpf(random.random()),mp.mpf(random.random())
    v=lambda z: 2*l1*mp.cos(2*mp.pi*z)+2*l2*mp.cos(4*mp.pi*z+ph)
    a0,a1=mp.mpf(random.uniform(-2,2)),mp.mpf(random.uniform(-6,6))
    eh=lambda t: a0+a1*t
    K=random.randint(24,34); q=K-random.randint(6,10); r=mp.mpf(random.uniform(0.02,0.05))
    s1=mp.mpf(10)**(-14)
    R=lambda t,a,b: [v(x+t+k*gold) for k in range(a,b+1)]
    Lft=lambda t,a,b: [ (2*eh(t)-v(x+t+k*gold)+s1*mp.cos(k+t)) if k<=q else v(x2+t-k*gold) for k in range(a,b+1)]
    ths=[mp.expjpi(2*(mp.mpf(k)+mp.mpf(1)/2)/n) for k in range(n)]
    ts=[r*w for w in ths]
    def suffix(vals,e):   # P_{[a,K]} for all a (1-based), returned as dict a->P
        out={}; pm,p=mp.mpf(0),mp.mpf(1); out[len(vals)+1]=p
        for a in range(len(vals),0,-1): pm,p=p,(e-vals[a-1])*p-pm; out[a]=p
        return out
    SL=[suffix(Lft(t,1,K),eh(t)) for t in ts]; SR=[suffix(R(t,1,K),eh(t)) for t in ts]
    pL=wind_from([s[1] for s in SL]); pR=wind_from([s[1] for s in SR])
    mL=[s[2]/s[1] for s in SL]; mR=[s[2]/s[1] for s in SR]
    de=[mL[i]+mR[i]-(eh(ts[i])-eh(ts[i])) for i in range(n)]
    dn=[neg(f(r,1,K),eh(r))-neg(f(-r,1,K),eh(-r)) for f in (Lft,R)]
    P=max(pL,pR,1)
    def form(m):
        mom=[(mp.fsum([ths[i]**(k+1)*m[i] for i in range(n)])/n).real for k in range(2*P-1)]
        H=mp.matrix(P,P)
        for i in range(P):
            for j in range(P): H[i,j]=mom[i+j]
        return H
    HL,HR=form(mL),form(mR); E=HL+HR
    eL=mp.eigsy(HL,eigvals_only=True); eR=mp.eigsy(HR,eigvals_only=True); eE=mp.eigsy(E,eigvals_only=True)
    nE=max(abs(z) for z in eE)
    sL=sum(1 if z>0 else -1 for z in sorted(eL,key=lambda z:-abs(z))[:pL]); sR=sum(1 if z>0 else -1 for z in sorted(eR,key=lambda z:-abs(z))[:pR])
    smL=sum(1 for z in sorted(eL,key=lambda z:-abs(z))[:pL] if abs(z)<=nE); smR=sum(1 for z in sorted(eR,key=lambda z:-abs(z))[:pR] if abs(z)<=nE)
    # Lyapunov estimate
    lyap=mp.fsum([mp.log(abs(PP([v(x+t+k*gold) for k in range(1,201)],eh(0)+mp.mpc(0,'0.001')))) for t in [mp.mpf(j)/7 for j in range(7)]])/1400
    tot=abs(sum(dn)); d=q
    while d>0:
        p1=wind_from([s[min(d+2,K+1)] for s in SL])+wind_from([s[min(d+2,K+1)] for s in SR])
        if tot<=p1: break
        d-=1
    print('K=%d q=%d L=%s pL=%d pR=%d sig=(%d,%d) dn=(%d,%d) -log|E|/2L=%s small eigenvalues=(%d,%d): chain %s ; |sum|<=p1L+p1R holds from depth d=%d'%(K,q,mp.nstr(lyap,3),pL,pR,sL,sR,dn[0],dn[1],mp.nstr(-mp.log(nE)/2/lyap,4),smL,smR,'ok' if tot<=smL+smR else 'VIOLATED',d)); sys.stdout.flush()
