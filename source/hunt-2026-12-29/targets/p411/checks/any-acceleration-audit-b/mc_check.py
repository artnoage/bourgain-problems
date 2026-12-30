import numpy as np, re
src=open('test_lemma51b.py').read().split("for rkill in")[0]
src=src.replace("np.random.default_rng(12345)","np.random.default_rng(777)")
exec(src)
for rkill in [0.2,0.35]:
    q=fibre(-0.3)[0]; tot=0;n=0
    for b in range(6):
        z,k=run(q,rkill,nwalk=500000,tol=1e-7); tot+=(k==2).sum(); n+=len(k)
    p=tot/n; print("rkill",rkill,"omega(Z) MC = %.6f +- %.6f"%(p,np.sqrt(p*(1-p)/n)),flush=True)
