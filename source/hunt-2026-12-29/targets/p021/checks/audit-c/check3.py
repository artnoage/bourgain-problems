# Second derivation of Case 2b with a constant row d'.  Theta = (b P + (I-P)) diag(1,s), s singular inner at 1, b(z)=(z-a)/(1-az).
# w_j -> 1; Theta o kappa_{w_j} -> M = (b(1)P+(I-P))diag(1,0), det M = 0;  phi_j = d' Theta o kappa_{w_j}.
# error bound: || V_k(phi_j G) || <= sum_{l<=2k} v_l sum_{i<=l} |phi_j^(i)|  for ||G||<=1
import numpy as np
k=4
v=lambda l: 1.0 if l<=k else 2-l/k
N=2**17
R=0.7   # Taylor coefficients of phi_j computed on |z|=R (all functions analytic in D)
u=R*np.exp(2j*np.pi*np.arange(N)/N)
a=0.3+0.4j
b=lambda z:(z-a)/(1-np.conj(a)*z)
s=lambda z:np.exp(-(1+z)/(1-z))
p=np.array([1,2j])/np.sqrt(5); P=np.outer(p,p.conj())
def Theta(z):
    B=b(z)[:,None,None]*P+(np.eye(2)-P)
    D=np.zeros((len(z),2,2),complex);D[:,0,0]=1;D[:,1,1]=s(z)
    return B@D
M=(b(np.array([1.0+0j]))[0]*P+(np.eye(2)-P))@np.diag([1,0])
U,S,Vh=np.linalg.svd(M); d=U[:,1].conj()   # d M = 0
print("|dM| =",np.abs(d@M).max(),"  det M =",abs(np.linalg.det(M)))
for w in [0.9,0.99,0.999,0.9999,0.99999]:
    z=(u+w)/(1+w*u)
    phi=np.einsum('i,nij->nj',d,Theta(z))
    err=0
    for c in range(2):
        F=np.fft.fft(phi[:,c])/N
        co=[F[i]/R**i for i in range(2*k+1)]
        err+=sum(v(l)*sum(abs(co[i]) for i in range(l+1)) for l in range(2*k+1))
    print("w=",w," bound for sup_G ||V_k(phi_j G)|| :",err)
