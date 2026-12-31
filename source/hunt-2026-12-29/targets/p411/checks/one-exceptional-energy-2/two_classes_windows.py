exec(open('two_classes.py').read().split("rng=np.random")[0])
import numpy as np
rng=np.random.default_rng(5)
v=lambda x:12*(np.cos(2*np.pi*x)+np.cos(4*np.pi*x)); dv=lambda x:12*(-2*np.pi*np.sin(2*np.pi*x)-4*np.pi*np.sin(4*np.pi*x))
en=[]
while len(en)<400:
    x=rng.random()
    for e,a in states(v,x,9):
        if -12<e<-1: en.append(e)
en=en[:400]
c=count(v,40000,9,en); c2=count(v,80000,12,en)
bad=sorted(e for e,k in zip(en,c) if k==(1,1)); print(len(bad),[round(b,2) for b in bad]); print('same with finer grid and larger box:',c==c2)
