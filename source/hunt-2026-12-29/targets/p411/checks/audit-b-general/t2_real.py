"""Real energies: phase x(e) of an eigenvalue branch of h_v(x) on a box with centre near 0, against Re theta_±(e)=±(N(e)-1)/2+a(e)."""
from qp import *
lam=1.7
v=Pot({1:lam,2:lam*(0.10-0.12j),3:lam*0.03j})
om=GOLD
y0=0.15
# integrated density of states from a large box, averaged over phases
E=[]
Nbig=6000; P=8
for p in range(P):
    E.append(box_eigs(v,om,p/P+0.01234,0,Nbig-1))
E=np.sort(np.concatenate(E)); tot=len(E)
def IDS(e): return np.searchsorted(E,e)/tot
def a_real(e):
    W,wd=Wfun(v,om,e,y0,1024,200)
    return W.imag/TWOPI, W.real
np.save('E_pot1.npy',E)
print('range of spectrum',E[0],E[-1], ' int v dnu check: mean',E.mean(),' second',np.mean(E**2),' third',np.mean(E**3))
x=np.arange(4096)/4096; vv=v.real(x)
print('int v=%.6f, 2+int v^2=%.6f, int v^3=%.6f'%(vv.mean(),2+(vv**2).mean(),(vv**3).mean()))
# largest gaps with their labels
g=np.diff(E); idx=np.argsort(g)[::-1][:24]
def label(Nv,kmax=400):
    ks=np.arange(-kmax,kmax+1); d=np.abs((ks*om-Nv+0.5)%1-0.5)
    good=np.where(d<6e-4)[0]
    if len(good)==0: return None
    k=ks[good]; return int(k[np.argmin(np.abs(k))])
print('gaps: length, IDS, label')
for i in idx[:16]: print('  %.5f  %.5f  %s'%(g[i],(i+1)/tot,label((i+1)/tot)))
# eigenvalue branches
n=150
def centre(x):
    ev,U=box_eigs(v,om,x,-n,n,True)
    c=np.argmax(np.abs(U),axis=0)-n
    return ev,U,c
# collect all pairs (x mod 1, e): x+n_c om, e, for eigenvectors well inside
pts=[]
for x in np.arange(0,1,0.02)+0.003:
    ev,U,c=centre(x)
    for j in range(len(ev)):
        if abs(c[j])<60: pts.append(((x+c[j]*om)%1,ev[j],np.max(np.abs(U[:,j])),c[j]))
pts=np.array(pts)
A=np.array([a_real(e)[0] for e in pts[:,1]]); NN=np.array([IDS(e) for e in pts[:,1]])
tp=(NN-1)/2+A; tm=-(NN-1)/2+A
dp=(pts[:,0]-tp+0.5)%1-0.5; dm=(pts[:,0]-tm+0.5)%1-0.5
# predicted: dp or dm in Z om + Z with small multiple
def near(d,K=40):
    ks=np.arange(-K,K+1)
    r=np.abs((d[:,None]-ks[None,:]*om+0.5)%1-0.5)
    # weight small |k| preferred: smallest |k| with r<tol
    tol=4e-4
    out=np.full(len(d),999)
    for i in range(len(d)):
        g=np.where(r[i]<tol)[0]
        if len(g): out[i]=ks[g[np.argmin(np.abs(ks[g]))]]
    return out,r.min(axis=1)
kp,rp=near(dp); km,rm=near(dm)
best=np.minimum(np.abs(kp),np.abs(km))
print('number of eigenpairs',len(pts))
for K in (0,1,2,3,5,8,13,21): print('  fraction with |k|<=%d: %.4f'%(K,np.mean(best<=K)))
# chance level: probability that a random point is within tol of 2(2K+1) points
print('  chance level for K=2: %.4f'%(2*5*2*4e-4))
# comparison: same test when a(e) is replaced by a constant (its mean): shows that a(e) is needed
A0=np.full_like(A,A.mean())
dp0=(pts[:,0]-((NN-1)/2+A0)+0.5)%1-0.5; dm0=(pts[:,0]-(-(NN-1)/2+A0)+0.5)%1-0.5
k1,_=near(dp0); k2,_=near(dm0); b0=np.minimum(np.abs(k1),np.abs(k2))
print('  with a(e)=const: fraction |k|<=2: %.4f'%np.mean(b0<=2),' range of a(e):',A.min(),A.max())
