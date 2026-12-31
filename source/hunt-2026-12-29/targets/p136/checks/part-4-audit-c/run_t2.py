import subprocess, sys
from run213 import CASES, setup
R=int(sys.argv[1]); names=sys.argv[2].split(';'); sides=[int(c) for c in sys.argv[3]]
Lmin=sys.argv[4] if len(sys.argv)>4 else '4'
for nm in names:
    poly,b0,viol=CASES[nm]; B,P,beta,f=setup(poly,b0)
    for one in sides:
        mu=3.0 if one else (1.8 if viol else 2.0)
        print('###',nm,'(21.5)', 'violated' if viol else 'true', flush=True)
        print(subprocess.run(['./t2',repr(B),str(P),str(beta),str(R),str(one),str(mu),'1.0',Lmin],capture_output=True,text=True).stdout,flush=True)
