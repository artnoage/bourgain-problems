from chain import run
import numpy as np
# whole chains, i=0..N, N=2^(m-1)
for m,st in ((5,8),(6,8),(7,5)):
    run(m,1.0,0,2**(m-1),.5,st,seed=m)
# interior noise of size 0.6 in all phases (starting curves far from the edges)
run(5,1.0,0,16,.5,8,seed=11,noise=.6)
run(6,1.0,0,32,.5,5,seed=12,noise=.6)
# decreasing w at fixed m: where does the interior minimum disappear?
for w in (.25,.09,.04,.01,.0025,.0001):
    run(6,w,0,32,.5,4,seed=3)
# small box R=0.1 as in the text, a few edges with large m
run(10,1.0,170,172,.1,5,seed=5)
run(10,.04,170,172,.1,5,seed=5)
run(11,1.0,341,343,.1,4,seed=6)
