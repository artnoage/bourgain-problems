import numpy as np
from corollaries import enumerate_lambda, bump, G
X=3000.0; F,p=enumerate_lambda(0.02/X); lam=1/abs(F[:,1,0])**2; k=bump(np.log(X*lam)/0.7)>0; l=np.sort(np.log(lam[k])); g=np.diff(l)>1e-9; n=g.sum()+1
idx=np.flatnonzero(np.r_[True,g]); m=np.diff(np.r_[idx,len(l)]); print('terms',len(l),'distinct lambda',n,'mean multiplicity %.2f, sum m^2/sum m = %.2f'%(len(l)/n,(m**2).sum()/m.sum()))
A=bump(np.log(X*lam)/0.7)[k][np.argsort(np.log(lam[k]))]; s=np.add.reduceat(A,idx); print('rms size of the sum with multiplicities: %.4f, times 2.5: %.4f'%(np.sqrt((s**2).sum())/X**G.delta,2.5*np.sqrt((s**2).sum())/X**G.delta))
