import numpy as np
z0=np.load('t3_0_30_0.002.npz'); Y=z0['Y']; dy=Y[1]-Y[0]; P0=z0['eta0']-z0['f']
nr=lambda g: np.sqrt(np.sum(np.abs(g)**2)*dy)
R={}
for e in (0.1,0.05,0.025):
    z=np.load('t3_%g_30_0.002.npz'%e); P=z['eta0']-z['f']
    R[e]=(P-P0)/e**2
    print(e,'||Psi||/e^2 raw %.4f'%(nr(P)/e**2),' after subtraction of the splitting error: %.5f'%nr(R[e]))
print('||R(.1)-R(.05)|| %.4f  ||R(.05)-R(.025)|| %.4f'%(nr(R[.1]-R[.05]),nr(R[.05]-R[.025])),' ratio %.3f (2 expected for a cubic correction)'%(nr(R[.1]-R[.05])/nr(R[.05]-R[.025])))
# localisation of the second order term
r=R[.025]
for a in (2,4,8,16,32): print('fraction of ||Psi_2|| in |y|>%d: %.4f'%(a,nr(np.where(np.abs(Y)>a,r,0))/nr(r)))
