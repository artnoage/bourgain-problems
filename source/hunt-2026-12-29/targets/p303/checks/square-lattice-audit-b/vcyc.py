"""Lemma 6.1: the vanishing cycle at a non-real critical level w_p (|w_p| <= 1) is +-delta_0.  Test: at w = w_p + rho e^{i phi}, rho = 1e-9, the shortest period (vanishing cycle; the other one grows like log rho) equals +- 2 pi i w W(w), the period over delta_0."""
from wall3 import *
import periods as pr, robustW
def ratio(P,wp,rho=1e-9,phi=None):
    w=wp*(1-rho) if phi is None else wp+rho*np.exp(1j*phi)
    o1,o2,e,co=P.lat(w); W=P.W(w)
    r=2j*np.pi*w*W/o1
    # reduced second period
    t=o2/o1; t=t-round(t.real)
    return r,abs(t.imag)
if __name__=='__main__':
    import sys
    rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2])
    dev=[]; tau=[]; fail=0
    done=0
    while done<N:
        for fam in (1,2):
            C,pt=wallcoin(rng,fam)
            if not balanced(C,0.2): continue
            a=analyse3(C,pt)
            if a is None or a[3]<1e-3: continue
            done+=1; n,ty,r,dist,K,w1=a; P=pr.Per(K)
            try: rr,t=ratio(P,w1)
            except ValueError as ex: fail+=1; continue
            dev.append(min(abs(rr-1),abs(rr+1))); tau.append(t)
    print('wall coins (level exactly on the circle): N',done,'fail',fail,'max |ratio -+ 1| %.1e'%max(dev),'Im tau range %.2f %.2f'%(min(tau),max(tau)))
    dev=[]; fail=0; cnt=0
    for t in range(N):
        K=Coin2(haar(rng))
        if K.dup: continue
        P=pr.Per(K)
        for X,Y,w in K.complex_crit():
            if abs(w)<0.999:
                cnt+=1
                try: rr,tt=ratio(P,w,1e-9,2*np.pi*rng.random())
                except ValueError: fail+=1; continue
                dev.append(min(abs(rr-1),abs(rr+1)))
    print('Haar coins, critical values inside the disc:',cnt,'fail',fail,'max |ratio -+ 1| %.1e'%max(dev))
