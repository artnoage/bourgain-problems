import sys, mpmath as mp
import c10_test2 as c
from c10_test import Model
mode=sys.argv[1]
if mode=='a':
    sq2=mp.sqrt(2)-1
    two2=Model([(1,'1.2',0),(2,'1.2','1.1'),(3,'0.3','2.0')],sq2)
    print(c.run('3 harmonics linear (old mismatch)',two2,30,22,'0.31','0.07','0.04',['-1.3','-6'],n=9000))
else:
    src=open('c10_recheck.py').read().split("seed=int(sys.argv[1])")[0]
    ns={}; exec(src,ns)
    print(c.run(*ns['cases'](3)[5],n=16000))
