"""for the coins of m1test.py: distance of the second-sheet poles from the cluster, against the outer radius x2=0.5 D of the rotating part of the contour"""
import sys, numpy as np, cmath, math, mpmath as mp
import sixfold as S
for seed,lam in ((1,'0.1'),(2,'0.1'),(3,'0.1'),(4,'0.1'),(6,'0.05')):
    F=S.Family(seed); C,th0,p=F.solve(lam,'0.1'); m=lambda *s: S.minor(C,s); z=mp.expj(th0+mp.mpf(lam)**4*3)
    L=[(-m(0,1,2)*z**3-m(2)*z, m(0,2)*z**2, m(1,2)*z**2),(-m(0,1,3)*z**3-m(3)*z, m(0,3)*z**2, m(1,3)*z**2)]
    k=[-1j*cmath.log(r) for a,b,c in L for r in np.roots([complex(b),complex(a),complex(c)])]
    c0=complex((F.last[0][0]+F.last[1][0])/2); D=abs(complex(F.last[2][0])-c0)
    print('seed',seed,'lambda',lam,'nearest pole at distance %.3f'%min(abs(x-c0) for x in k),' outer radius of the rotating part about %.3f'%(0.5*D*4/3),flush=True)
