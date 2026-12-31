# numerical check of  J = int_{g in U} |g'|^2/|g| (2/pi) log(1/|z|) dA  <=  C |Im g|_1   (second derivation, Step 2)
# and of |int N(Re g) dm| <= C |Im g|_1 ; random polynomials and near-real star polynomials, d=2,3
import numpy as np
rng=np.random.default_rng(11)
def J_of(c):     # c[d,k], k=0..deg, c[:,0]=0
    d,K=c.shape; M=max(1024,8*K)
    # radial grid, refined towards 1 : 1-r = exp(-u)
    u=np.linspace(0,np.log(40*K),500); r=1-np.exp(-u); wr=np.gradient(r)
    J=0; k=np.arange(K)
    for ri,w in zip(r[1:],wr[1:]):
        C=np.zeros((d,M),complex); C[:,:K]=c*ri**k; g=np.fft.ifft(C,axis=1)*M
        D=np.zeros((d,M),complex); D[:,:K]=c*k*ri**np.maximum(k-1,0); D[:,:K]=D[:,:K]; gp=np.fft.ifft(D,axis=1)*M   # g'(z) e^{i th}
        n2=(abs(g)**2).sum(0); q=abs((g**2).sum(0))/np.maximum(n2,1e-300)
        f=np.where((q>=.25)&(q<=.5),(abs(gp)**2).sum(0)/np.sqrt(np.maximum(n2,1e-300)),0).mean()
        J+=f*2*np.pi*ri*w*(2/np.pi)*np.log(1/ri)
    C=np.zeros((d,M),complex); C[:,:K]=c; g=np.fft.ifft(C,axis=1)*M
    return J,np.sqrt((g.imag**2).sum(0)).mean(),np.sqrt((abs(g)**2).sum(0)).mean()
best={}
for trial in range(600):
    d=int(rng.integers(2,4)); kind=trial%3
    if kind==0:
        K=int(rng.integers(2,40)); c=(rng.normal(size=(d,K))+1j*rng.normal(size=(d,K)))*np.exp(-rng.uniform(0,.3)*np.arange(K))
    else:
        K=int(rng.integers(50,400)); m=int(rng.integers(2,7)); th=2*np.pi*(rng.random()+rng.random(m)*10**(-rng.uniform(0,1.5))); a=rng.normal(size=(d,m))
        if kind==2: a-=a.mean(1,keepdims=True)
        k=np.arange(K); c=np.array([sum(1j*a[j,i]*np.exp(-1j*k*th[i]) for i in range(m)) for j in range(d)])*(1-k/K)
    c[:,0]=0
    J,im,n=J_of(c); key=("random","star","star, balanced")[kind]
    b=best.setdefault(key,[0,0,9,0]); b[0]=max(b[0],J/im); b[1]=max(b[1],J/n); b[2]=min(b[2],im/n); b[3]+=1
for k,b in best.items(): print("%-15s n=%d  max J/|Im g|_1 = %.3f,  max J/|g|_1 = %.3f,  min |Im g|/|g| = %.3f"%(k,b[3],b[0],b[1],b[2]))
