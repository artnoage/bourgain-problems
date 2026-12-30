# spectral test of the static proposition on a real orbit Z/K x (Z/K)^m with an idealised gadget (iid phases per site)
import numpy as np, itertools, sys
rng=np.random.default_rng(3)
K=int(sys.argv[1]); m=int(sys.argv[2]); h=float(sys.argv[3]); mode=sys.argv[4]; Xi=float(sys.argv[5])
S=K**m; n=K*S
dig=np.array(list(itertools.product(range(K),repeat=m)))           # s vectors
pw=K**np.arange(m-1,-1,-1)
def tau(size): return np.tanh(rng.standard_normal(size))
if mode=='M':
    from scipy.interpolate import interp1d
    g=np.linspace(0,2*np.pi,20001); cdf=(g+np.sin(3*g)/6)/(2*np.pi); inv=interp1d(cdf,g)
    Psi=inv(rng.uniform(size=(K,S)))
else:
    A=float(sys.argv[6]); th=rng.uniform(0,np.pi,K); th[:4]=rng.uniform(-A/2,A/2,4); nn=len(th[4:8]); th[4:8]=np.pi/2+rng.uniform(-A/2,A/2,nn)
    Psi=th[:,None]+A*tau((K,S))
Q=np.zeros((n,n)); D=np.zeros(n)
def T1(x): return np.clip(2-np.abs(x),0,1)
def T(x): return np.clip(1-np.abs(x),0,None)
j=np.arange(K)
cnt={}
for v in dig:
    # all lines of direction v: base points (0,s)
    idx=np.stack([jj*S+((dig+jj*v)%K)@pw for jj in range(K)],1)      # S x K site indices
    psi=Psi.reshape(-1)[idx]
    xi=1/np.tan(psi); z=np.tan(psi)
    C0=xi.mean(1); Wc=np.prod(T1(xi/Xi),1); Wt=np.prod(T1(z/Xi),1)
    fam=[('cot1',Wc,C0,1+xi**2),('tan',Wt,z.mean(1),1+z**2)]
    for r in range(1,(K-1)//2+1):
        Cr=(xi*np.exp(-2j*np.pi*r*j/K)).mean(1); g=np.angle(Cr)
        for t in (1,-1):
            fam.append((f'cot2',Wc*np.clip(np.abs(Cr)-1,0,1),C0-t*np.abs(Cr),(1+xi**2)*(1-t*np.cos(2*np.pi*r*j/K+g[:,None]))))
    for name,W,kap,E in fam:
        w=W*T(kap/h)/h; ok=w>0
        cnt[name]=cnt.get(name,0)+ok.sum()
        if not ok.any(): continue
        E=E[ok]/ (E[ok].max(1,keepdims=True)); ii=idx[ok]; ww=w[ok]/S
        for a in range(K):
            np.add.at(Q,(ii[:,a][:,None],ii),(ww*E[:,a])[:,None]*E)
print('lines used',cnt)
ev,U=np.linalg.eigh((Q+Q.T)/2)
s2=np.sin(2*Psi.reshape(-1)); s2/=np.linalg.norm(s2)
print('smallest eigenvalues',ev[:6],'largest',ev[-1],' overlap of the first eigenvector with sin2Psi',abs(U[:,0]@s2))
