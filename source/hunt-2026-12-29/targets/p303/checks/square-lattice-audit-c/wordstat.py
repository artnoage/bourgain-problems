"""how often do words (6.3) with some i, j, i', j' >= 2 occur?  random coins; st['ij'] = the four integers of the word"""
import sys,os,collections
OLD=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,OLD); os.chdir(OLD)
import numpy as np
sys.path.insert(1,os.path.dirname(os.path.abspath(__file__))); import polish
from flow14 import *
rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2]); c=collections.Counter(); bad=0
for k in range(N):
    st=struct(haar(rng))
    if st is None: bad+=1; continue
    c[(st['n'],tuple(sorted(st['ij'],reverse=True)))]+=1
print("coins",N,"undecided",bad); [print(k,v) for k,v in sorted(c.items())]
