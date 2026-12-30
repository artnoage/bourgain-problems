import sys,numpy as np
from gen import *
lam=float(sys.argv[1]); om=float(sys.argv[2]); h=float(sys.argv[3]); dy=float(sys.argv[4]); K=int(sys.argv[5]); j2=int(sys.argv[6])
for d in [float(s) for s in sys.argv[7:]]:
    e,err,out=test({1:lam,j2:d},lam,om,h,dy,K,odd=(j2%2==1))
    print(f'lam={lam} om={om:.4f} j={j2} d={d:+.4f} max e={e[0].real:.3f} valid err={err:.1e} '+' | '.join(f'{s[0][0]:.3e} {s[0][1]:.3e} sgn {int(s[1]):+d}' for s in out)); sys.stdout.flush()
