"""
One-particle double resonances (sanity test for Prop. 7.3 / Lemma 7.2).
Local eigenvalues near 0: eigenvalues of h_{[-N,N]}(x) whose eigenvector has its maximum at |n|<=n0.
dist_k(x) = min |e_i(x) - e_j(x+k omega)|.  We print the fraction of x with dist_k(x) <= eps.
"""
import numpy as np
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(1)
om=(np.sqrt(5)-1)/2
def local(v,x,N=22,n0=2):
    d=v(x+om*np.arange(-N,N+1)); o=np.ones(2*N)
    w,V=eigh_tridiagonal(d,o)
    c=np.argmax(np.abs(V),axis=0)-N
    return w[np.abs(c)<=n0]
lam=np.e
pots={
 "2l cos(2pi x)":lambda x:2*lam*np.cos(2*np.pi*x),
 "2l cos(4pi x)  (acceleration 2)":lambda x:2*lam*np.cos(4*np.pi*x),
 "2l(cos2pix+0.7cos4pix)":lambda x:2*lam*(np.cos(2*np.pi*x)+0.7*np.cos(4*np.pi*x)),
}
X=(np.arange(40000)+rng.random())/40000
eps=[1e-1,1e-2,1e-3,1e-4]
for name,v in pots.items():
    print(name)
    base=[local(v,x) for x in X]
    for k in [7,17,34,72,89,100,377]:
        cnt=np.zeros(len(eps))
        for i,x in enumerate(X):
            e1=base[i]; e2=local(v,x+k*om)
            d=np.min(np.abs(e1[:,None]-e2[None,:]))
            cnt+= d<=np.array(eps)
        print("  k=%4d ||k om||=%.4f ||2k om||=%.4f  fractions for eps=1e-1..1e-4: "%(k,abs(k*om-round(k*om)),abs(2*k*om-round(2*k*om))),cnt/len(X))
