import numpy as np, re
src=open('a9_lemmas.py').read()
pre=src.split('# (A) Lemma 5.1')[0]+src.split('# (B) Lemma 4.2')[1].split('from scipy.linalg import expm')[0]
exec(pre)
from scipy.linalg import expm
t=np.linspace(1.0001,3.9999,200001); c=chi(t); print("2 sup |t chi'(t)| =",2*np.max(abs(t[1:]*np.diff(c)/np.diff(t))))
H=np.array([[1.,0],[0,-1]]); X=np.array([[0,1.],[0,0]])
from scipy.sparse.linalg import svds
for nm,M0 in (("H",H),("X",X)):
  for size in (1e-3,1e-2):
    r=[]
    for l in range(0,10):
        N=int(4*2**l*np.exp(2*size)*1.1)+40; ns,R=rho_mat(expm(size*M0),N,1<<int(np.ceil(np.log2(4*N+200))))
        c=chi(abs(ns)/2.0**l); K=R*c[None,:]-c[:,None]*R
        r.append((svds(K,k=1,return_singular_vectors=False)[0] if N>100 else np.linalg.norm(K,2))/size)
    print(f"M={size}*{nm}: "+" ".join(f"{x:.2f}" for x in r),flush=True)
