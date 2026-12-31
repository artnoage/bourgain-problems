import numpy as np
from evolve import *
w3=np.exp(2j*np.pi/3); b=2**-.5
coins={
 'C_F^3 (tri)':(np.array([[1,1,1],[1,w3,w3**2],[1,w3**2,w3]])/3**.5,TRI),
 'Eriksson tri':(np.array([[0,b,b],[b,.5,-.5],[b,-.5,.5]]),TRI),
 'Eriksson sq (-e2,e1,e2,-e1)':(np.array([[0,0,0,1],[b,.5,-.5,0],[b,-.5,.5,0],[0,b,b,0]]),np.array([(0,-1),(1,0),(0,1),(-1,0)]))}
for name,(C,V) in coins.items():
    R,a,_=Rseq(C,V,450); print(name,np.round(np.linalg.eigvalsh(R[-1])[::-1],6))
