"""Independent numerical evaluation of M(s;C) (double precision): kappa_1-integral by residues, kappa_2-integral by adaptive Gauss-Legendre."""
import numpy as np
xg,wg=np.polynomial.legendre.leggauss(20)
def coinK(K,a=1.,b=1.):
    n=np.sqrt(2*(a*a+b*b)); u=np.array([a,a,b,b])/n; r2=np.sqrt(2)
    F=np.stack([np.array([1,-1,0,0])/r2,np.array([0,0,1,-1])/r2,np.array([b,b,-a,-a])/n],1).astype(complex)
    C2=(K-1j*np.eye(3))@np.linalg.inv(K+1j*np.eye(3)); return np.outer(u,u)+F@C2@F.conj().T,F
def adj4(A):
    n=A.shape[0]; R=np.zeros_like(A)
    for i in range(4):
        for j in range(4):
            r=[q for q in range(4) if q!=j]; c=[q for q in range(4) if q!=i]
            R[:,i,j]=(-1)**(i+j)*np.linalg.det(A[:,r][:,:,c])
    return R
def Psi(C,s,k2):
    n=len(k2); e=np.exp(1j*s); G0=np.zeros((n,4,4),complex); G1=np.zeros((n,4,4),complex)
    G0[:,0,0]=1; G1[:,0,:]=-e*C[0]; G1[:,1,1]=1; G0[:,1,:]=-e*C[1]
    y=np.exp(1j*k2); G0[:,2,:]=-e*y[:,None]*C[2]; G0[:,2,2]+=1; G0[:,3,:]=-e/y[:,None]*C[3]; G0[:,3,3]+=1
    p0=np.linalg.det(G0); dp=np.linalg.det(G0+G1); dm=np.linalg.det(G0-G1); p1=(dp-dm)/2; p2=(dp+dm)/2-p0
    d=np.sqrt(p1*p1-4*p0*p2); d=np.where((p1.conjugate()*d).real>=0,d,-d); q=-(p1+d)/2; w1=q/p2; w2=p0/q
    w=np.where(abs(w1)<abs(w2),w1,w2)
    A=adj4(G0+w[:,None,None]*G1); R=A/(p1+2*p2*w)[:,None,None]; R[:,:,1]*=w[:,None]; R/=w[:,None,None]
    B=np.linalg.inv(G0); B[:,:,1]=0; return B+R
def Mnum(C,s,tol=1e-14,brk=(),n0=16):
    pts=np.unique(np.concatenate([np.linspace(-np.pi,np.pi,n0+1),[((x+np.pi)%(2*np.pi))-np.pi for x in brk]])); I=[(a,b) for a,b in zip(pts[:-1],pts[1:]) if b-a>1e-12]
    def q(I):
        a=np.array([i[0] for i in I]); b=np.array([i[1] for i in I]); k=((a+b)/2)[:,None]+((b-a)/2)[:,None]*xg
        V=Psi(C,s,k.ravel()).reshape(len(I),len(xg),4,4); return np.einsum('g,ngij->nij',wg,V)*((b-a)/2)[:,None,None]
    tot=np.zeros((4,4),complex); Q=q(I); lev=0
    while I:
        J=[]; 
        for (a,b) in I: J+=[(a,(a+b)/2),((a+b)/2,b)]
        P=q(J); nI=[]; nQ=[]
        for i,(a,b) in enumerate(I):
            S=P[2*i]+P[2*i+1]
            if abs(S-Q[i]).max()<max(tol,tol*abs(Psi(C,s,np.array([(a+b)/2]))).max()*1.0,4e-13*abs(S).max()) or lev>40: tot+=S
            else: nI+=[J[2*i],J[2*i+1]]; nQ+=[P[2*i],P[2*i+1]]
        I=nI; Q=nQ; lev+=1
    return tot/(2*np.pi)
def brute(C,s,N=400):
    k=2*np.pi*np.arange(N)/N; y=np.exp(1j*k); tot=np.zeros((4,4),complex)
    for k1 in k:
        D=np.zeros((N,4),complex); D[:,0]=np.exp(1j*k1); D[:,1]=np.exp(-1j*k1); D[:,2]=y; D[:,3]=1/y
        tot+=np.linalg.inv(np.eye(4)-np.exp(1j*s)*D[:,:,None]*C).sum(0)
    return tot/N/N
if __name__=='__main__':
    from scipy.stats import unitary_group
    C=unitary_group.rvs(4,random_state=5); s=.7+.3j
    print(abs(Mnum(C,s)-brute(C,s)).max())
