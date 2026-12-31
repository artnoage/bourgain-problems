# Continuation of num_three_search.py from the best partition found there (start 3), with more iterations and a doubled period.
import re
src=open('num_three_search.py').read().split("f=model(16,80)")[0]
import numpy as np
for R_,NB_,K,n,its,rep in ((4.0,20,16,80,260,1),(8.0,40,28,120,260,2)):
    ns={}; exec(src.replace('R=4.0; NB=20','R=%r; NB=%d'%(R_,NB_)),ns); f=ns['model'](K,n); rng=np.random.default_rng(7)
    lo=np.array(list('13133131313333311113'),int); up=np.array(list('22222222222222222222'),int)
    if rep==1: b=np.r_[lo,up]
    else: b=np.r_[np.tile(best[:20],2),np.tile(best[20:],2)]
    v=f(b); print('R=%g start %.4f'%(R_,v),flush=True); T=.02; bb,bv=b.copy(),v
    for it in range(its):
        c=b.copy(); NB=NB_; i=rng.integers(0,2*NB); l=rng.integers(1,4); w=rng.integers(1,4); c[i:min(i+w,(i//NB+1)*NB)]=l
        if len(set(c))<3: continue
        vc=f(c)
        if vc<v or rng.random()<np.exp((v-vc)/T): b,v=c,vc
        if v<bv: bb,bv=b.copy(),v
        T*=.985
    best=bb; print('R=%g best %.4f'%(R_,bv),''.join(map(str,bb[:NB_])),''.join(map(str,bb[NB_:])),flush=True)
    for K2,n2 in ((2*K,2*n),(3*K,3*n)): print('   same partition, K=%d: %.4f'%(K2,ns['model'](K2,n2)(bb)),flush=True)
