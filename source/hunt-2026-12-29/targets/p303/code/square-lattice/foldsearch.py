"""Test only: Theorem D of the note. Random coins with r >= rmin real critical points; a random walk inside the component of G is
continued until its next step would cross a wall where two critical points of different type (saddle, extremum) merge, that is, a fold.
(The number r of real critical points is even. An odd r in the output means that the program missed one of them.)
usage: python3 foldsearch.py seed rmin number_of_coins seconds_per_coin"""
import numpy as np, sys, time
from collections import Counter
from critlib import haar, crit, same, word, canon, expi, direction
def kd(x,y): return min(np.abs(np.angle(np.exp(1j*(x[2]-y[2]+s)))).max() for s in (0,np.pi))
def wall(o,p):
    if len(p)!=len(o): return 'fold'
    lv=np.array([x[0] for x in o]); d=np.diff(np.r_[lv,lv[0]+2*np.pi]); i=int(np.argmin(d)); a,b=o[i],o[(i+1)%len(o)]
    if (a[1]=='s')!=(b[1]=='s'): return 'fold' if kd(a,b)<0.1 else 'other'
    return 'two saddle levels' if a[1]=='s' else 'other'
def walk(C,rng,tmax,h=0.03):
    o=crit(C); ev=Counter(); A=None; t0=time.time()
    while time.time()-t0<tmax:
        if A is None or rng.random()<0.02: A=direction(rng)
        hh=h; ok=False; last=None
        while hh>1e-5:
            C1=C@expi(A,hh); p=crit(C1)
            if same(o,p,0.6)=='ok': C,o=C1,p; ok=True; break
            hh/=4; last=p
        if not ok:
            t=wall(o,last); ev[t]+=1; A=None
            if t=='fold': return True,ev
    return False,ev
if __name__=="__main__":
    seed,rmin,num,tmax=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]); rng=np.random.default_rng([77,seed]); st=Counter(); n=0
    while n<num:
        C=haar(4,rng); o=crit(C)
        if len(o)<rmin: continue
        n+=1; f,ev=walk(C,rng,tmax); st[(len(o),f)]+=1
        if not f: print('no fold found within',tmax,'s:',canon(word(o)),dict(ev),flush=True)
    print('coins:',n)
    for (r,f),k in sorted(st.items()): print('r = %d: fold %s: %d coins'%(r,'reached' if f else 'NOT reached',k))
