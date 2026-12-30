"""examine crossings of complex pairs in G phases (seed 11, coins 5, 45, 51)"""
from coinfix import *
import sys
def herm(rng):
    A=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); H=(A+A.conj().T)/2
    H-=np.trace(H).real/4*np.eye(4); return H/np.linalg.norm(H)
def expi(H,t):
    e,V=np.linalg.eigh(H); return (V*np.exp(1j*t*e))@V.conj().T
if __name__=="__main__":
    rng=np.random.default_rng(11); want={5:0.100,45:0.382,51:0.296}
    for t in range(max(want)+1):
        C=haar(rng); K=Coin2(C)
        if len(K.real_crit())==16: continue
        H=herm(rng)
        if t not in want: continue
        s0=want[t]
        print('coin',t)
        for s in np.linspace(s0-0.006,s0+0.004,11):
            K=Coin2(C@expi(H,s))
            L=K.word()
            # min gap between eigenphases on a grid
            n=60; k=np.arange(n)*2*np.pi/n; g=9
            for a in k:
                for b in k:
                    e=np.linalg.eigvals(np.diag(np.exp(1j*np.array([a,-a,b,-b])))@K.C); ph=np.sort(np.angle(e)); d=np.min(np.append(np.diff(ph),ph[0]+2*np.pi-ph[-1]))
                    if d<g: g=d; arg=(a,b)
            cc=[(abs(w),np.angle(w)%(2*np.pi),abs(X/np.sqrt(abs(w))),abs(Y/np.sqrt(abs(w)))) for X,Y,w in K.complex_crit() if abs(abs(w)-1)<0.02]
            print('  s=%.4f'%s,'min eigenphase gap %.4f'%g,'near-circle levels:',[tuple(round(x,5) for x in c) for c in cc],'n real',len(L), [(ty,round(a,3),round(b,3)) for l,ty,(a,b) in L if ty=='G'])
