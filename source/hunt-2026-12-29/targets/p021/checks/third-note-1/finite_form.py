# Finite form of Lemma 1.1 for d=2 and (1.2):  near-real g in (H^1_0)^2, namely g = i * (P+iQ)_rho * A,
# A an R^2-valued discrete measure on T with A(T)=0.  Im g = P_rho*A, Re g = -Q_rho*A.
# explicit approximant f in H^1_0 :  f = i*(P+iQ)_rho * N(A)  minus its value at 0.
import numpy as np, sys
rng=np.random.default_rng(3)
def N3(x):      # x1^3/(x1^2+x2^2)
    n=x[0]**2+x[1]**2
    return np.where(n>0,x[0]**3/np.where(n>0,n,1),0)
def N5(x):      # a second odd function: x1 x2^2 (x1^2-x2^2)/|x|^4 + 0.3 x2
    n=x[0]**2+x[1]**2; n=np.where(n>0,n,1)
    return x[0]*x[1]**2*(x[0]**2-x[1]**2)/n**2+0.3*x[1]
def Neven(x): 
    n=x[0]**2+x[1]**2; return np.where(n>0,x[0]*x[1]/np.sqrt(np.where(n>0,n,1)),0)
def Nmin(x):    # sgn(x1) min(|x1|,|x2|) : odd, not smooth
    return np.sign(x[0])*np.minimum(abs(x[0]),abs(x[1]))
def herglotz(idx,mass,rho,L):
    """i*sum mass_k (xi_k+rho z)/(xi_k-rho z) on the grid of L points; xi_k = grid point idx_k; mass real (m,)"""
    A=np.zeros(L); np.add.at(A,idx,mass)
    F=np.fft.fft(A)            # sum_k mass_k conj(xi_k)^n
    n=np.arange(L)
    c=np.zeros(L,complex); H=L//2
    c[1:H]=2j*F[1:H]*np.exp(n[1:H]*np.log(rho)); c[0]=1j*F[0].real
    return np.fft.ifft(c)*L, c
def test(idx,a,rho,L,label):
    g=[];
    for j in range(2):
        v,_=herglotz(idx,a[j],rho,L); g.append(v)
    g=np.array(g)
    n1=np.sqrt((abs(g)**2).sum(0)).mean(); im=np.sqrt((g.imag**2).sum(0)).mean()
    out=[]
    for name,NN in (('x1^3/|x|^2',N3),('N5',N5),('sgn(x1)min(|x1|,|x2|)',Nmin),('EVEN x1x2/|x|',Neven)):
        f,c=herglotz(idx,NN(a),rho,L); f=f-c[0]
        d=abs(NN(g.real)-f).mean()
        # orientation: even N gives N(-x)=N(x); try both signs
        d2=abs(NN(g.real)+f).mean()
        low=abs((NN(g.real)).mean())      # h = 1
        out.append((name,min(d,d2),low))
    print("%-26s |g|_1=%8.3f |Im g|_1=%6.3f ratio %.4f || "%(label,n1,im,im/n1)+"  ".join("%s: d/|g|=%.4f d/|Im g|=%.3f low/|g|=%.4f;"%(nm,d/n1,d/im,lo/n1) for nm,d,lo in out))
if __name__=="__main__":
    L=2**21
    print("star with 5 poles")
    m=5; idx=np.sort(rng.choice(L,m,replace=False)); a=rng.normal(size=(2,m)); a-=a.mean(1,keepdims=True)
    for k in (1,2,3,4,4.5): test(idx,a,1-10.0**(-k),L,"star 1-rho=1e-%g"%k)
    print("Cantor-type measures (ratio 1/4, levels n), masses: Bernoulli(p1)-Bernoulli(p2), Bernoulli(p3)-Bernoulli(p4)")
    def cantor(n,ps,ratio=0.25):
        pos=np.zeros(1); w=[np.ones(1) for _ in ps]
        for l in range(n):
            s=ratio**l*(1-ratio)
            pos=np.concatenate([pos,pos+s])
            w=[np.concatenate([p*v,(1-p)*v]) for p,v in zip(ps,w)]
        return pos,w
    for n in range(1,10):
        pos,w=cantor(n,(0.3,0.6,0.5,0.8))
        idx=np.round(pos*0.7*L).astype(int)%L
        a=np.array([w[0]-w[1],w[2]-w[3]])
        test(idx,a,1-0.25**n*0.3,L,"Cantor n=%d"%n)
    print("random martingale-type measures on a dyadic Cantor tree (ratio 1/4): random splitting in R^2")
    for n in range(1,10):
        pos=np.zeros(1); a=np.zeros((2,1))
        r2=np.random.default_rng(11)
        for l in range(n):
            s=0.25**l*0.75
            pos=np.concatenate([pos,pos+s])
            t=r2.uniform(0.2,0.8,size=a.shape[1]); 
            nr=np.sqrt((a**2).sum(0)); xi=r2.normal(size=a.shape)*0.25*nr if l>0 else np.array([[1.0],[0.4]])
            a=np.concatenate([t*a+xi,(1-t)*a-xi],axis=1)
        idx=np.round(pos*0.7*L).astype(int)%L
        test(idx,a/np.sqrt((a**2).sum(0)).sum(),1-0.25**n*0.3,L,"random tree n=%d"%n)
