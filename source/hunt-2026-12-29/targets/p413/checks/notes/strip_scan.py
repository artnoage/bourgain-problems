import numpy as np
from strip_lyap import expo
w=(np.sqrt(5)-1)/2; lam=20.0
for u in [1.0,3.0,8.0,-5.0]:
    best=[]
    for dE in np.linspace(-0.12,0.12,97)+1.234e-4:
        best.append((expo(lam,u,0.5,u+dE,3,3000,w,0.1234),dE))
    v=np.array([b[0] for b in best])
    print('u=%g: fraction of energies in [u-0.12,u+0.12] with exponent <0.02: %.3f, <0.05: %.3f'%(u,(v<0.02).mean(),(v<0.05).mean()),flush=True)
    best.sort()
    for g,dE in best[:3]:
        print('   dE=%.5f'%dE,' '.join('L=%d K=%d: %.5f'%(L,K,expo(lam,u,0.5,u+dE,K,L,w,0.1234)) for (L,K) in [(3000,3),(24000,3),(24000,5)]),flush=True)
