"""The operator Y at GENERIC fold coins, one or two in each piece of the A_2 stratum with sigma = +1 (signs of tau, v_2, v_1y_2-v_2y_1); C -> conj C gives the pieces with sigma = -1 and Y -> conj Y.
Y is computed from M itself: (4.1) from vanishing cycle integrals, N = M^-1 on the six-fold circle |sigma| = rs around the level, coefficient of |sigma|^-1 on both sides.  No use of 4.4, 4.5.
Conclusion of 4.4-4.6 to be tested: Y/delta^3 has four different eigenvalues for generic coins of every piece (Y is not in D).  Also tested: Y(delta) = O(delta^3) (two values of h)."""
import sys, os
from multiprocessing import Pool
os.environ.setdefault("SEED","0")
import jumpA
from jumpA import *
from findfold import alllevels
def pattern(p): return (int(mp.sign(p['tau'])),int(mp.sign(p['v2'])),int(mp.sign(p['v1']*p['y'][1]-p['v2']*p['y'][0])))
def choose(per=2,start=5000):
    got={}; s=start
    while len(got)<8 or min(len(v) for v in got.values())<per:
        s+=1; p=par(s); c=abs(2*p['tau']*p['v1']*p['v2']*(p['v1']*p['y'][1]-p['v2']*p['y'][0]))
        if c<.4 or len(got.get(pattern(p),[]))>=per: continue
        w,lo,hi=alllevels(cf(p)); d=sorted(abs(x-1) for x in w)
        if d[2]<.12: continue
        got.setdefault(pattern(p),[]).append(s)
    return got
def job(a):
    s,h=a; jumpA.SEED=s
    try:
        K=RCH(mp.mpf(h)); K.prepare(); Fp,Fm,dm=K.Yop(216,1); Y=Fp+Fm; Z=Y/K.d**3; ev=sorted(mp.eigh((Z+Z.H)/2,eigvals_only=True),key=lambda x:-abs(x))
        return s,h,mp.nstr(K.d,6),[mp.nstr(x,10) for x in ev],mp.nstr(nrm(Z-Z.H)/nrm(Z),3),mp.nstr(K.err41,3),mp.nstr(dm,3)
    except Exception as e: return s,h,"failed: "+repr(e)[:80]
if __name__=="__main__":
    mp.mp.dps=95; g=choose(int(sys.argv[1])); print("seeds",g,flush=True)
    L=[(s,h) for k in sorted(g) for s in g[k] for h in ("1e-6","-1e-6")]
    with Pool(int(sys.argv[2])) as P:
        for r in P.imap(job,L,chunksize=1):
            k=[k for k in g if r[0] in g[k]][0]; print("piece (tau,v2,cubic)",k,"seed",r[0],"h",r[1],"delta",r[2],"eigenvalues of Y/delta^3:",*r[3:],flush=True)
