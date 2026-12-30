"""All r: the integers (mu_1, mu_2, m_S) for a base of 7 classes (h_1, h_2, b_2, the existing a_j, c_j, spheres R_i from N_1 to critical values inside the disc) as the shortest integer relation
M^T G^{-1} Y = 0 (x_- is orthogonal to D_-; G = matrix of Lemma 7.2 without the m-terms, Y = numerical pairings).  Tests (exact): M^T G^{-1} M = -2, i.e. D_-^2 = -8 with (S.D_-) = 2m;
m_S = G_S G^{-1} M is an integer for all other classes S (b_1 and the spheres from N_2)."""
from gramwall3 import *
from ints_plus import relation
from fractions import Fraction as Fr
from collections import Counter
if __name__=='__main__':
    import sys
    rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2]); quota=int(sys.argv[3]); done=0; cnt=Counter(); good=Counter(); fail=Counter(); gap=[]; big=0; munz=Counter()
    while sum(cnt.values())<N:
        C=haar(rng); K=Coin2(C); r=len(K.real_crit())
        if cnt[r]>=quota: continue
        for name,ty,wh,part in (('T_-','N','v',lambda t:t.imag),('T_+','G','r',lambda t:t.real)):
            try: o,e,P_=per2(K,ty,wh,part)
            except Exception as ex: fail[r]+=1; continue
            base=['h1','h2','b2']+[k for k in ('a1','c1','a2','c2') if k in o]+['R%d_1'%i for i in range(1,P_+1)]
            if len(base)!=7: print('base',base); fail[r]+=1; continue
            G=gram(base); Gi=np.round(4*np.linalg.inv(G)); assert abs(Gi@G-4*np.eye(7)).max()<1e-12
            Y=np.array([o[k] for k in base]); rel,res,rel2,res2=relation(list(Gi@Y),1e9); M=np.array(rel)
            norm=Fr(int(M@Gi.astype(int)@M),4); rest={k:Fr(int(np.array([gram([k,b])[0,1] for b in base]).astype(int)@Gi.astype(int)@M),4) for k in o if k not in base}
            ok=norm==-2 and all(v.denominator==1 for v in rest.values()) and abs(res)<1e-6
            cnt[r]+=1; good[r]+=ok; gap.append(max(map(abs,rel2))); big=max(big,max(map(abs,rel))); munz[(r,tuple(sorted(map(abs,rel[:2]))))]+=1
            if not ok: print('BAD',name,r,rel,norm,rest,'%.1e'%res,'%.1e'%e,flush=True)
    print('tests',dict(cnt),'all conditions exact',dict(good),'failures of the integrator',dict(fail),'largest entry',big,'smallest maximum of the second vector',min(gap)); print('|mu| patterns',dict(munz))
