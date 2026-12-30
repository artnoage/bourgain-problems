# sloped lines: maximal number of equally spaced points; T_i(L)=max_m min(2L/m, 1/||m w_i||)
import numpy as np, math
def T(L,w):
    m=np.arange(1,2*L+1,dtype=np.float64); d=np.abs(m*w-np.round(m*w)); return np.minimum(2*L/m,1/d).max()
for name,(w1,w2) in {"sqrt2,sqrt3":(math.sqrt(2)-1,math.sqrt(3)-1),"pi,e":(math.pi-3,math.e-2)}.items():
    for L in (10,100,1000,10**4,10**5,10**6):
        t=min(T(L,w1),T(L,w2)); print(name,L,"collinear points on a sloped line <=",round(1+t,1)," /L^0.5 =",round((1+t)/L**.5,2)," /L^0.51=",round((1+t)/L**.51,2))
