"""Recomputation of the case that mirror_test2.py marks "chain VIOLATED" (seed and position as arguments).
Prints the eigenvalues of B_L, B_R, the norm of E = B_L+B_R and the relative difference in the comparison |z| <= |E|."""
import sys, re
seed, pos = int(sys.argv[1]), int(sys.argv[2])
src = open('mirror_test2.py').read()
src = src.replace("random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 3); N=int(sys.argv[2]) if len(sys.argv)>2 else 8",
                  "random.seed(%d); N=%d" % (seed, pos))
src = src.replace("    # Lyapunov estimate",
"""    if trial==N-1:
        srt=lambda e: sorted(e,key=lambda z:-abs(z))
        print('eigenvalues of B_L:',[mp.nstr(z,12) for z in srt(eL)[:max(pL,1)]],' of B_R:',[mp.nstr(z,12) for z in srt(eR)[:max(pR,1)]])
        print('norm of E:',mp.nstr(nE,12))
        print('relative differences (|z|-|E|)/|E|, B_L:',[mp.nstr((abs(z)-nE)/nE,5) for z in srt(eL)[:pL]],' B_R:',[mp.nstr((abs(z)-nE)/nE,5) for z in srt(eR)[:pR]])
        tol=nE*(1+mp.mpf(10)**(-25))
        a=sum(1 for z in srt(eL)[:pL] if abs(z)<=tol); b=sum(1 for z in srt(eR)[:pR] if abs(z)<=tol)
        print('small eigenvalues with relative tolerance 1e-25: (%d,%d), |sum of signatures| = %d'%(a,b,abs(sum(dn))))
    # Lyapunov estimate""")
exec(compile(src,'mirror_test2_mod','exec'))
