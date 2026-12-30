"""Coins with a symmetry: Lemma 7.1, 7.2, 8.1(a) numerically.  For every coin of G found: r, residual of the integer relations (Lemma 7.2), smallest pairing of the flat classes and of h_1,h_2.
classes: P: PCP=C (E<->W, N<->S);  T: C=C^T;  O: C real orthogonal;  Q: QCQ=C (E<->N, W<->S);  PT: P C^T P = C;  A: conj(C) = P C P"""
import sys,os
OLD=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,OLD); os.chdir(OLD)
import numpy as np, collections, warnings; warnings.filterwarnings('ignore')
from flow14 import *
P=np.zeros((4,4)); P[0,1]=P[1,0]=P[2,3]=P[3,2]=1; Qm=np.zeros((4,4)); Qm[0,2]=Qm[2,0]=Qm[1,3]=Qm[3,1]=1
def comm(S,rng):
    ev,W=np.linalg.eigh(S); C=np.zeros((4,4),complex)
    for s in (1,-1):
        X=W[:,abs(ev-s)<1e-9]; C+=X@haar(rng,X.shape[1])@X.T
    return C
gen={'P':lambda r:comm(P,r),'T':lambda r:(lambda u:u@u.T)(haar(r)),'O':lambda r:np.linalg.qr(r.normal(size=(4,4)))[0].astype(complex),'Q':lambda r:comm(Qm,r),
     'PT':lambda r:(lambda u:u@u.T@P)(haar(r)),'A':lambda r:(lambda W:W@np.linalg.qr(r.normal(size=(4,4)))[0]@W.conj().T)(np.kron(np.eye(2),np.array([[1,1j],[1,-1j]])/np.sqrt(2)))}
rng=np.random.default_rng(int(sys.argv[1])); num=int(sys.argv[2])
for name,g in gen.items():
    cnt=collections.Counter(); bad=0; res=[]; hid=[]; fl=[]; skipped=0; N=0
    while N<num:
        N+=1; C=g(rng)
        try: st=struct(C)
        except Exception: st=None
        if st is None: skipped+=1; continue
        th=np.sort(np.array(st['th'])%(2*np.pi)); gap=np.min(np.diff(np.concatenate([th,[th[0]+2*np.pi]])))
        if gap<1e-5: skipped+=1; continue
        val=periods(st); sl=slots(st)
        if sl is None: skipped+=1; continue
        cl,b=integers(st,val,sl)
        if not b: bad+=1; continue
        x0=xvec(val,sl); x0=x0/np.sqrt(Qf(x0)); cnt[st['n']]+=1; res.append(b[0][0]); hid.append(min(x0[6],x0[7])); fl.append(min([x0[i] for i in range(4) if sl[i][0]!='E']+[x0[4],x0[5]]))
    print(name,"coins",N,"not in G or not treated",skipped,"r:",dict(sorted(cnt.items())),"no integers",bad,"residual max %.1e, > 3e-4: %d"%(max(res or [0]),sum(a>3e-4 for a in res)),"min (x_-,h_j) %.4f"%min(hid or [9]),"min of the other pairings %.5f"%min(fl or [9]),flush=True)
