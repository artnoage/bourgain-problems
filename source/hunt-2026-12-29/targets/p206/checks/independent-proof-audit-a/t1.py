import time, numpy as np
t=time.time(); a=np.random.rand(625,625); a=a+a.T; np.linalg.eigh(a); print('eigh625',time.time()-t)
t=time.time(); a=np.random.rand(3125,3125); a=a+a.T; np.linalg.eigh(a); print('eigh3125',time.time()-t)
