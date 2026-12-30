"""Coins with a symmetry: is X_C smooth?  50-digit critical levels (mplev.py).
Statement tested: C = C^T is impossible for a smooth X_C.  (p_{C^T} = p_C, and l(C)+l(C^T) = A_Q; so C = C^T would give l' = 0, but l'^2 = -2.  If X_C has m nodes of corank 2 with exceptional curves E_i, the same
argument gives 2l' = +-(E_1+..+E_m), l'^2 = -m/2, so m = 4.)
For every coin: number of double levels among the 16 critical levels; for each double level: |w|, the two smallest singular values of 1-dC at the critical point (corank 2 iff both are 0) and |q_w| (X_C is smooth at the critical point iff q_w /= 0).
usage: symsmooth.py seed num classes"""
import sys,os
exec(open(os.path.dirname(os.path.abspath(__file__))+'/symcoins.py').read().split("rng=np.random.default_rng")[0])
import mpmath as mp
from mplev import levels_mp
from itertools import combinations
def look(C,w):
    A=coeffs(C); w=complex(w); X,Y=node(A,w); z=np.sqrt(w); x,y=X/z,Y/z; d=np.array([z*x,z/x,z*y,z/y]); sv=np.linalg.svd(np.eye(4)-d[:,None]*C,compute_uv=False)[-2:]
    qw=np.einsum('ijk,i,j,k->',A,[1,X,X*X],[1,Y,Y*Y],[0,1,2*w]); return sv,abs(qw)
rng=np.random.default_rng(int(sys.argv[1])); num=int(sys.argv[2])
for name in sys.argv[3].split(','):
    tot=[]
    for i in range(num):
        C=gen[name](rng); W=[l[0] for l in levels_mp(C)]; dd=[(a,b) for a,b in combinations(range(len(W)),2) if abs(W[a]-W[b])<mp.mpf(10)**-12]; out=[]; m=0
        for a,b in dd:
            sv,qw=look(C,W[a]); two=sv[0]<1e-8; m+=two; out.append("(|w| %.4f sv %.0e %.0e |q_w| %.0e%s)"%(float(abs(W[a])),sv[0],sv[1],qw,' CORANK 2' if two else ''))
        tot.append((len(dd),m)); print("%s %d  double levels %d, corank 2 at %d of them"%(name,i,len(dd),m),' '.join(out),flush=True)
    print(name,'coins',num,'(number of double levels, number of nodes of corank 2):',sorted(set(tot)),flush=True)
