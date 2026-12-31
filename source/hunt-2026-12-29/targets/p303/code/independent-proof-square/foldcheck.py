# synthetic check of the log coefficient B(t) at a fold: M = Mreg + i sum P_ij F_ij, exact Puiseux arithmetic (double precision)
import numpy as np
from mpmath import mp, mpf, gamma, rgamma, pi, exp, binomial
mp.dps=30
W=7; K=4   # weights -1..W ; powers of t 0..K-1
def J(m,b):
    a=mpf(m+1)/3
    BB=lambda p,q: gamma(p)*gamma(q)*rgamma(p+q)
    return BB(a,b+1)/3+(-1)**m*BB(a,-b-a)/3+exp(1j*pi*b)*BB(b+1,-a-b)/3
class S:  # series with weight index w=-1..W, t power k ; coefficient of s^{(w-4k)/6} t^k
    def __init__(s,a): s.a=a
def zero(n=4,m=4): return np.zeros((W+2,K,n,m),complex)
def mul(A,B):
    # weights: index = w+1 ; product weight w1+w2 ; result must have weight>=-1
    n,m=A.shape[2],B.shape[3]; R=np.zeros((W+2,K,n,m),complex)
    for i in range(W+2):
        for a in range(K):
            if not A[i,a].any(): continue
            for j in range(W+2):
                w=(i-1)+(j-1)
                if w<-1 or w>W: 
                    if w<-1 and any(B[j,b].any() for b in range(K-a)): raise ValueError('neg',w)
                    continue
                for b in range(K-a): R[w+1,a+b]+=A[i,a]@B[j,b]
    return R
def F(m,yy=0):
    # int int x^m y^{yy} /(s-y^2-x^3+3tx)
    out=np.zeros((W+2,K),complex); e=mpf(-1)/2 if yy==0 else mpf(1)/2
    for k in range(K):
        b=e-k; c=-1j*pi*binomial(e,k)*3**k*J(m+k,b)
        j6=2*(m+k+1)+int(6*b)  # power of s times 6
        w=j6+4*k
        if -1<=w<=W: out[w+1,k]=complex(c)
    return out
def scalmat(f,P): return np.einsum('wk,ij->wkij',f,P)
rng=np.random.default_rng(1)
def crand(*sh): return rng.normal(size=sh)+1j*rng.normal(size=sh)
def build(u,M00,M01,M10,Pt=None):
    # u: dict (i,j)->vector ; P=u u^*
    M=zero()
    M[1,0]+=M00; M[5,1]+=M01; M[7,0]+=M10   # weights 0, t:4 (index5), s:6 (index7)
    for (i,j),a in u.items():
        for (i2,j2),b in u.items():
            ii,jj=i+i2,j+j2
            if jj%2==1 or jj>2: continue
            f=F(ii,jj)
            M+=1j*scalmat(f,np.outer(a,b.conj()))
    return M
def inverse(M,u0):
    # block inversion with unitary Q, first column u0/|u0|
    Q,_=np.linalg.qr(np.column_stack([u0,crand(4,3)])); 
    T=np.einsum('ia,wkij,jb->wkab',Q.conj(),M,Q)
    a=T[:,:,:1,:1]; b=T[:,:,:1,1:]; c=T[:,:,1:,:1]; D=T[:,:,1:,1:]
    assert abs(D[0]).max()<1e-12 and abs(b[0]).max()<1e-12
    D=D.copy(); b=b.copy(); c=c.copy(); D[0]=0; b[0]=0; c[0]=0
    D0i=np.linalg.inv(D[1,0]); 
    def neum(D,D0i,n):
        X=np.zeros((W+2,K,n,n),complex); X[1,0]=np.eye(n)
        E=np.einsum('ij,wkjl->wkil',D0i,D).copy(); E[1,0]-=np.eye(n); E=-E
        P=X.copy()
        for _ in range(40):
            P=mul(P,E); 
            if abs(P).max()<1e-300: break
            X+=P
        return np.einsum('wkij,jl->wkil',X,D0i)
    Di=neum(D,D0i,3)
    sc=a-mul(b,mul(Di,c))
    # sc has weight -1 leading; shift by one weight, invert, shift back
    lead=np.zeros_like(sc); lead[1:]=sc[:-1]
    li=np.array([[1/lead[1,0,0,0]]])
    al=neum(lead,li,1); al2=np.zeros_like(al); al2[1:]=al[:-1]; al=al2   # 1/sc has weight +1
    N=zero()
    N[:,:,:1,:1]=al; N[:,:,:1,1:]=-mul(al,mul(b,Di)); N[:,:,1:,:1]=-mul(Di,mul(c,al)); N[:,:,1:,1:]=Di+mul(Di,mul(c,mul(al,mul(b,Di))))
    return np.einsum('ia,wkab,jb->wkij',Q,N,Q.conj())
def Bk(N,k):
    R=np.zeros((4,4),complex)
    for a in range(k+1):
        b=k-a
        for w1 in range(-1,W+1):
            i=w1-4*a
            j=-6-i; w2=j+4*b
            if -1<=w2<=W: R+=N[w1+1,a].conj().T@N[w2+1,b]*(1-np.exp(1j*np.pi*j/3))
    return R
if __name__=='__main__':
    u={ (0,0):crand(4),(1,0):crand(4),(2,0):crand(4),(0,1):crand(4),(3,0):crand(4),(1,1):crand(4),(0,2):crand(4)}
    H=crand(4,4); M00=2*np.eye(4)+0.3*(H-H.conj().T)+0.1*(H@H.conj().T); M01=crand(4,4); M10=crand(4,4)
    M=build(u,M00,M01,M10); N=inverse(M,u[(0,0)])
    chk=mul(M,N); chk[1,0]-=np.eye(4); print('check MN=1 up to weight',[float(abs(chk[w+1]).max().round(12)) for w in range(-1,W)])
    for k in range(0,4):
        B=Bk(N,k); print('B_%d'%k,'herm err',abs(B-B.conj().T).max(),'eig',np.linalg.eigvalsh((B+B.conj().T)/2))
    # formula
    u0,u1,u2,w1=u[(0,0)],u[(1,0)],u[(2,0)],u[(0,1)]
    Mi=np.linalg.inv(M00); kap=1/(u0.conj()@Mi@u0); N0=Mi-kap*np.outer(Mi@u0,u0.conj()@Mi); v0=kap*Mi@u0; v0p=(kap*(u0.conj()@Mi)) # row
    beta=v0p; X1=u1.conj()@N0; X2=u2.conj()@N0; Z=w1.conj()@N0; v1=N0@u1; vw=N0@w1
    B3=Bk(N,3); B3=(B3+B3.conj().T)/2
    # dual basis: rows beta,X1,X2,Z
    Rw=np.array([beta,X1,X2,Z]); E=np.linalg.inv(Rw)
    print('B3 in coordinates (beta,x1,x2,z):'); print(np.round(E.conj().T@B3@E,8))
    print('|v0|^2',np.vdot(v0,v0).real,'<v0,v1>',np.vdot(v0,v1),'<v0,vw>',np.vdot(v0,vw),'kappa',kap)
