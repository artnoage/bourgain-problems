# (2.1), cocycle identities, (3.1) for n=1..4, Lemma 3.1, and formula (8.2), with random non-commuting unitary rho of F and both parities.
import numpy as np
from scipy.stats import unitary_group
rng=np.random.default_rng(5); d=3
g={0:np.array([[2,3],[1,2]],float),1:np.array([[6,35],[1,6]],float)}; g[2]=np.linalg.inv(g[0]); g[3]=np.linalg.inv(g[1])
bar=lambda i:(i+2)%4; I={0:(1,3),1:(5,7),2:(-3,-1),3:(-7,-5)}
R={0:unitary_group.rvs(d,random_state=1),1:unitary_group.rvs(d,random_state=2)}; R[2]=R[0].conj().T; R[3]=R[1].conj().T
A0=rng.normal(size=(d,5))+1j*rng.normal(size=(d,5)); B0=rng.normal(size=(d,5))+1j*rng.normal(size=(d,5))
fn=lambda M,x:M@np.array([1,np.sin(x),np.cos(2*x),x/5,1/(x*x+3)])
H=lambda x:fn(A0,x); B=lambda x:fn(B0,x)
def words(n,last=None):
    W=[((),np.eye(2),np.eye(d))]
    for _ in range(n): W=[(u+(i,),M@g[i],T@R[i]) for u,M,T in W for i in range(4) if not u or i!=bar(u[-1])]
    return W
mob=lambda M,x:(M[0,0]*x+M[0,1])/(M[1,0]*x+M[1,1]); den=lambda M,x:M[1,0]*x+M[1,1]
def Lstep(F,s,th):
    def G(x):
        j=[k for k in range(4) if I[k][0]<=x<=I[k][1]][0]
        return sum(abs(den(g[i],x))**(-2*s)*np.sign(den(g[i],x))**th*(R[i].conj().T@F(mob(g[i],x))) for i in range(4) if i!=bar(j))
    return G
s=.33+1.7j; err=0; err2=0
for th in (0,1):
    F=H
    for n in range(1,5):
        F=Lstep(F,s,th); W=words(n)
        for j in range(4):
            x=I[j][0]+2*rng.random()
            rhs=sum(abs(den(M,x))**(-2*s)*np.sign(den(M,x))**th*(T.conj().T@H(mob(M,x))) for u,M,T in W if u[-1]!=bar(j))
            err=max(err,np.linalg.norm(F(x)-rhs)/np.linalg.norm(rhs))
    # formula (8.2)
    n=4; inf=lambda M:M[0,0]/M[1,0]
    Z=sum(np.sign(M[1,0])**th*abs(M[1,0])**(-2*s)*np.vdot(B(-M[1,1]/M[1,0]),T.conj().T@H(inf(M))) for u,M,T in words(n))
    tot=0
    pw=[H]
    for k in range(n): pw.append(Lstep(pw[-1],s,th))
    for m in range(1,n+1):
        for u,M,T in words(m):
            vinv=-M[1,1]/M[1,0]
            if m==1: beta=B(vinv)
            else:
                Mm=np.linalg.inv(g[u[0]])@M; beta=B(vinv)-B(-Mm[1,1]/Mm[1,0])
            tot+=np.sign(M[1,0])**th*abs(M[1,0])**(-2*s)*np.vdot(beta,T.conj().T@pw[n-m](inf(M)))
    err2=max(err2,abs(Z-tot)/abs(Z))
print("max relative error (3.1), n<=4, both parities:",err," (8.2), n=4:",err2)
