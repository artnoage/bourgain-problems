import sys,time
sys.path.insert(0,'.')
import sweeps
from sweeps import *
from run_sweeps_util import show
sweeps.DEG=(6,8)
# degree 8, c'=0, p'!=0
A=((1,1),(1,1),(1,-1),(4,1),(2,-1),(5,-1))
for s in (1,2): show("deg 8 c'=0",A,s)
# degree 10: lambda' with 8 letters
B=((1,1),(1,1),(1,-1),(4,1),(2,-1),(5,-1),(3,1),(3,-1))
C=((1,1),(2,1),(1,-1),(4,-1),(3,1),(3,-1),(-1,1),(2,-1))
Dd=((1,1),(1,1),(2,1),(2,-1),(3,1),(3,-1),(-1,-1),(4,1))
for name,l in (("deg 10 c'=0 (1)",B),("deg 10 c'=0 (2)",C),("deg 10 c'=2",Dd)):
    for s in (1,2,3): show(name,l,s)
