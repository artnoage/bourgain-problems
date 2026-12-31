# cubic NLS: six-wave resonant coefficients after Step 0 vanish if inner modes are not truncated (check of (3.1),(3.4) and of my conventions)
from fractions import Fraction as F
from collections import Counter
import itertools
def amp(a,b):            # letters a (3 modes, +), b (3 modes, -), reduced, D=0. Sum over trees with 2 vertices of 1/2{P_S,F}, P=1/2 sum' u u ub ub
    lam=[(n,1) for n in a]+[(n,-1) for n in b]
    tot=F(0)
    # choose 3 letters for the G-vertex, the others for the F-vertex; inner letter determined
    for S in itertools.combinations(range(6),3):
        G=[lam[i] for i in S]; H=[lam[i] for i in range(6) if i not in S]
        ch=sum(s for n,s in G)
        if abs(ch)!=1: continue
        n=-sum(s*n for n,s in G)*(-ch)*(-1)*(-1)
        c=(n,-ch)                                  # letter that completes G
        assert sum(s for _,s in G+[c])==0
        n=sum(s*m for m,s in G)/ (ch)
        c=(int(n),-ch); assert sum(s*m for m,s in G+[c])==0
        cb=(c[0],ch); assert sum(s*m for m,s in H+[cb])==0
        def ok(v):
            p=sorted(m for m,s in v if s==1); q=sorted(m for m,s in v if s==-1); return p!=q
        if not (ok(G+[c]) and ok(H+[cb])): continue
        D=sum(-s*m*m for m,s in H+[cb])
        # {G,F} = - sum (d_u G d_ub FF - d_ub G d_u FF): sign + if the letter of F is (n,-)
        sg = -1 if cb[1]==-1 else 1
        tot+= sg*F(1,D)
    return tot
R=range(-8,9); cnt=0; nz=0
for a in itertools.combinations_with_replacement(R,3):
    for b in itertools.combinations_with_replacement(R,3):
        if set(a)&set(b) or a>=b or sum(a)!=sum(b) or sum(x*x for x in a)!=sum(x*x for x in b): continue
        cnt+=1
        if amp(a,b)!=0: nz+=1
print("six-wave resonances in |n|<=8:",cnt," with non-zero coefficient:",nz)
