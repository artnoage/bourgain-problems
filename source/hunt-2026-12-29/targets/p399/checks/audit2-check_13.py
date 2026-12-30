# elementary inequalities (1.1) and the slope bounds in step (3) of Lemma 1.3 (units (rho H)^{1/2})
import numpy as np
E=np.concatenate([np.linspace(-.375,.375,200001),.375+np.logspace(-9,8,400001)])
T=7/(np.sqrt(E+8)+np.sqrt(E+1))
small=E<=.375
J=np.where(small,2*np.sqrt(np.maximum(E+.375,0)),.75/(np.sqrt(E+.375)+np.sqrt(np.maximum(E-.375,0))))
hull=np.where(small,np.sqrt(E+8)+np.sqrt(np.maximum(E+.375,0)),np.sqrt(E+8)-np.sqrt(np.maximum(E-.375,0)))
print('min |T|/(|J|/2) =',(T/(J/2+1e-300)).min(),'  max |hull|/|T| =',(hull/T).max(),'  max |T| =',T.max())
# slope of g_C on T: |f'|=2s/rho, s<=sqrt(E+8)(rho H)^{1/2}; constraint 2 L2 H <= |J|  => (H/rho)^{1/2} <= J/(2 L2)
for L2 in [65,200,1000]:
    q=np.minimum(J/(2*L2),L2**-.5)           # (H/rho)^{1/2}, also rho>=L2 H
    fp=2*np.sqrt(E+8)*q
    print('L2=%d: max |<n_C,tau>| * L2^{1/2} = %.4f (text: 3)'%(L2,(fp/2).max()*L2**.5))
