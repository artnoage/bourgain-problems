# Smallest Lyapunov exponent (per unit of n1+n2 = 2) along the diagonal strip |n1-n2| <= K
# for H = Delta + lam*(cos 2pi(th1+n1 w)+cos 2pi(th1+phi+n2 w)) + u*1_{n1=n2}; numerical observation only.
import numpy as np, sys
def expo(lam,u,phi,E,K,L,w,th1):
    js=np.arange(-K,K+1); d=len(js); ev=(js%2==0)
    A0=np.zeros((d,d)); T=np.zeros((d,d))
    for a in range(d-1):
        A0[a,a+1]=A0[a+1,a]=1.0          # same layer: even j (s=2N) with odd j (s=2N+1)
        # odd j in layer N-1 (s=2N-1) with even j in layer N (s=2N)
        if ev[a]: T[a+1,a]=1.0
        else: T[a,a+1]=1.0
    # T[i(layer N-1), k(layer N)]
    G=None; acc=0.0; M=None
    for N in range(L):
        s=np.where(ev,2*N,2*N+1); n1=(s+js)//2; n2=(s-js)//2
        V=lam*(np.cos(2*np.pi*(th1+n1*w))+np.cos(2*np.pi*(th1+phi+n2*w)))+u*(js==0)
        X=E*np.eye(d)-A0-np.diag(V)
        if G is not None: X=X-T.T@G@T
        G=np.linalg.inv(X)
        M=G if M is None else M@T@G
        nm=np.linalg.norm(M); acc+=np.log(nm); M=M/nm
    return -acc/L
if __name__=="__main__":
    w=(np.sqrt(5)-1)/2
    lam=20.0
    for u in [3.0,8.0,-5.0]:
        for phi in [0.5,0.45]:
            for K in [3,6]:
                row=[]
                for dE in [-0.2,-0.1,-0.05,-0.02,-0.01,-0.003,0.003,0.01,0.02,0.05,0.1,0.2]:
                    row.append(expo(lam,u,phi,u+dE,K,6000,w,0.1234))
                print(u,phi,K,' '.join('%.4f'%r for r in row),flush=True)
