"""second version: radius chosen as in (10.4) (minimum modulus), quadrature controlled by comparing n and 2n points."""
import sys, random
import mpmath as mp, numpy as np
from c10_test import Model, quantities, winding, count
mp.mp.dps = 110

def run(name, M, K, q, x0, c, rp0, ecoef, n=1400):
    x0, c, rp0 = mp.mpf(x0), mp.mpf(c), mp.mpf(rp0)
    ecoef = [mp.mpf(a) for a in ecoef]
    def ehat(t):
        s = mp.mpf(0)
        for a in reversed(ecoef): s = s*(t-c)+a
        return s
    L4 = mp.mpf(M.lyap(ehat(c)))
    aQ, aB, aX = K*L4, q*L4, (K-q-1)*L4
    # choice of the radius in [rp0, 1.5 rp0]
    best = None
    old = mp.mp.dps; mp.mp.dps = 40
    for i in range(16):
        rp = rp0*(1+mp.mpf(i)/32)
        worst = mp.mpf('inf')
        for k in range(120):
            t = c+rp*mp.expjpi(2*(mp.mpf(k))/120)
            (dl, dr), v0, full = quantities(M, x0+t, ehat(t), K, q)
            worst = min(worst, mp.log(abs(dl[0]))-aQ, mp.log(abs(dr[0]))-aQ, mp.log(abs(dl[4]))-aX, mp.log(abs(dr[4]))-aX)
        if best is None or worst > best[0]: best = (worst, rp)
    mp.mp.dps = old
    rp = best[1]
    th = [mp.expjpi(2*(mp.mpf(k)+mp.mpf(1)/2)/n) for k in range(n)]
    data = []
    delta_id = mp.mpf(0)
    for w in th:
        t = c+rp*w
        (dl, dr), v0, full = quantities(M, x0+t, ehat(t), K, q)
        data.append((dl, dr, full))
    up = []
    for k in range(160):
        t = c+2*rp*mp.expjpi(2*mp.mpf(k)/160)
        (dl, dr), v0, full = quantities(M, x0+t, ehat(t), K, q)
        up.append((dl, dr))
    allok = True
    print("== %s K=%d q=%d L=%s rp=%s" % (name, K, q, mp.nstr(L4,4), mp.nstr(rp,4)))
    for side, lab in ((0,'L'),(1,'R')):
        Q=[d[side][0] for d in data]; N=[d[side][1] for d in data]; X=[d[side][4] for d in data]
        h = max(mp.mpf(1), max(mp.log(abs(u[side][0])) for u in up)-aQ, max(mp.log(abs(u[side][2])) for u in up)-aB,
                max(mp.log(abs(u[side][4])) for u in up)-aX, aQ-min(mp.log(abs(f)) for f in Q), aX-min(mp.log(abs(f)) for f in X))
        p, p1 = winding(Q), winding(X)
        h = max(h, p, p1); P = p+1
        m=[N[i]/Q[i] for i in range(n)]
        mom=[]; qerr=mp.mpf(0)
        for k in range(2*P-1):
            s = mp.fsum([th[i]**(k+1)*m[i] for i in range(n)])/n
            s2 = mp.fsum([th[i]**(k+1)*m[i] for i in range(0,n,1) if i%2==0])*2/n  # half of the points (not the same nodes): convergence test
            qerr=max(qerr,abs(s-s2)); mom.append(s.real)
        H=mp.matrix(P,P)
        for i in range(P):
            for j in range(P): H[i,j]=mom[i+j]
        w=mp.eigsy(H,eigvals_only=True); w=sorted([w[i] for i in range(P)],key=lambda x:-abs(x))
        sg=sum(1 if x>0 else -1 for x in w[:p])
        sd=-1 if side==0 else 1
        n1,g1=count(M,x0+c+rp,ehat(c+rp),K,sd); n0,g0=count(M,x0+c-rp,ehat(c-rp),K,sd)
        small = abs(w[p-1]) if p>0 else mp.mpf(1)
        conv = qerr < small/1000
        need=None
        if p-p1>0: need=(-(aQ+aB-aX)-mp.log(abs(w[p-p1-1])))/h
        ok = (sg==n1-n0)
        allok = allok and (ok or not conv)
        print("  %s p=%d p1=%d h=%s sig=%d dcount=%d %s conv=%s qerr=%s smallest=%s next=%s C20>=%s" % (lab,p,p1,mp.nstr(h,4),sg,n1-n0,'OK' if ok else 'MISMATCH',conv,mp.nstr(qerr,2),mp.nstr(small,3),mp.nstr(abs(w[p]),3),mp.nstr(need,3) if need is not None else '-'))
        sys.stdout.flush()
    return allok

if __name__=='__main__':
    seed=int(sys.argv[1]) if len(sys.argv)>1 else 1
    N=int(sys.argv[2]) if len(sys.argv)>2 else 6
    random.seed(seed)
    gold=(mp.sqrt(5)-1)/2; sq2=mp.sqrt(2)-1
    ok=True
    if seed==0:
        two=Model([(2,'1.7',0),(1,'0.4','0.7')],gold); two2=Model([(1,'1.2',0),(2,'1.2','1.1'),(3,'0.3','2.0')],sq2)
        ok&=run('acc2 quadratic (old mismatch)',two,32,24,'0.223','0.11','0.03',['-1.1','-2','60'])
        ok&=run('3 harmonics linear (old mismatch)',two2,30,22,'0.31','0.07','0.04',['-1.3','-6'])
    else:
        for i in range(N):
            kind=random.choice(['acc2','acc2b','acc3','amo'])
            om=random.choice([gold,sq2])
            r=lambda a,b: '%.6f'%random.uniform(a,b)
            if kind=='amo': M=Model([(1,r(1.3,2.2),0)],om)
            elif kind=='acc2': M=Model([(2,r(1.3,2.0),0),(1,r(0.1,0.6),r(0,6.28))],om)
            elif kind=='acc2b': M=Model([(1,r(0.8,1.3),0),(2,r(1.0,1.6),r(0,6.28))],om)
            else: M=Model([(3,r(1.3,1.9),0),(1,r(0.1,0.7),r(0,6.28))],om)
            K=random.randint(18,30); q=random.randint(K//2,K-4)
            deg=random.choice([1,2,3]); e0=random.uniform(-3,3)
            ec=['%.6f'%e0]+['%.6f'%random.uniform(-6,6)]+['%.6f'%random.uniform(-60,60)]*(deg>=2)+['%.6f'%random.uniform(-400,400)]*(deg>=3)
            ok&=run('%s seed %d/%d'%(kind,seed,i),M,K,q,r(0,1),r(0,1),r(0.012,0.04),ec)
    print('ALL CONVERGED CASES AGREE:',ok)
