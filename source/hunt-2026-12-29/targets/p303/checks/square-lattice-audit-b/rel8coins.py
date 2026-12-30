"""r = 8 (no a_j, c_j): integers mu_1, mu_2, m_b1, m_b2 and m of four spheres R_i (over arcs from N_1 to the critical values inside the disc) as the shortest integer relation between
the numerical pairings; test: the norm condition that follows from Lemma 7.2 (rank 6 of the Gram matrix after removal of D_-), which has to hold exactly."""
from gramwall3 import *
from ints_plus import rel8
from collections import Counter
if __name__=='__main__':
    import sys
    rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2]); done=0; good=0; cnt=Counter(); un=[]; fail=0
    while done<N:
        C=haar(rng); K=Coin2(C)
        if len(K.real_crit())!=8: continue
        for name,ty,wh,part in (('T_-','N','v',lambda t:t.imag),('T_+','G','r',lambda t:t.real)):
            try: o,e,_=per2(K,ty,wh,part)
            except Exception as ex: fail+=1; continue
            done+=1; x=rel8(o)
            if x[3]==-4 and abs(x[4])<1e-7: good+=1; cnt[(name,)+x[:2]]+=1
            else: un.append((name,x,e)); print('unresolved',name,x,'%.1e'%e,flush=True)
    print('tests',done,'norm exactly as predicted',good,'failures of the integrator',fail)
    for k,v in cnt.most_common(12): print(v,k)
