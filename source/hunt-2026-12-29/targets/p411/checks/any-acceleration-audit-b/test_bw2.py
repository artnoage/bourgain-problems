# Illustration for item (e): fraction of x for which a local value at site 0 is eps-close to a
# local value near the site k, for (i) a potential with a degenerate critical point,
# (ii) a potential that is almost 1/2-periodic (sigma small).
import numpy as np, sys
om=(np.sqrt(5)-1)/2
lam=np.e
def loc(v,x,R=14,c=3):
    # eigenvalues of the box [-R,R] at phase x whose eigenvector has its maximum in |n|<=c
    n=np.arange(-R,R+1)
    V=v(x[:,None]+n[None,:]*om)
    H=np.zeros((len(x),2*R+1,2*R+1))
    H[:,np.arange(2*R+1),np.arange(2*R+1)]=V
    H[:,np.arange(2*R),np.arange(1,2*R+1)]=1; H[:,np.arange(1,2*R+1),np.arange(2*R)]=1
    w,U=np.linalg.eigh(H)
    m=np.argmax(np.abs(U),axis=1)-R
    w=np.where(np.abs(m)<=c,w,np.nan)
    return w
def test(name,v,ks,N=20000):
    print(name,flush=True)
    rng=np.random.default_rng(1)
    x=rng.random(N)
    for k in ks:
        cnt=np.zeros(5)
        for ch in np.array_split(x,20):
            a=loc(v,ch,c=0); b=loc(v,ch+k*om,c=3)
            d=np.nanmin(np.nanmin(np.abs(a[:,:,None]-b[:,None,:]),axis=2),axis=1)
            for i,e in enumerate([1e-1,1e-2,1e-3,1e-4,1e-5]): cnt[i]+=np.nansum(d<=e)
        f=k*om-np.round(k*om); f2=2*k*om-np.round(2*k*om)
        print("  k=%4d ||k om||=%.4f ||2k om||=%.4f  fractions eps=1e-1..1e-5:"%(k,abs(f),abs(f2)),cnt/N,flush=True)
import warnings; warnings.filterwarnings("ignore")
ks=[17,72,89,377]
test("degenerate critical point: 2l(cos2pix-cos4pix/4)",lambda x:2*lam*(np.cos(2*np.pi*x)-0.25*np.cos(4*np.pi*x)),ks)
for s in [0.1,0.001]:
    test("almost half-periodic: 2l cos4pix+%g cos2pix"%s,lambda x,s=s:2*lam*np.cos(4*np.pi*x)+s*np.cos(2*np.pi*x),ks)
