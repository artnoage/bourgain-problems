"""Lemma 7.3 for theta = z*B_N, xi = 1, c_l = d0_l(1): is dist(U(1,.),E) really bounded as N -> infinity?
E = { Q(conj z)/(1-conj(z)^N/2) : Q has frequencies 1..N+1 }.
(1) explicit approximant: L_s = sum_{n<N} (1-n/N) z^n/n,  Q = b*(conj(L_s) - (1/2) conj(z)^N L_s),  b = (1-r)N/log 2.
    Then e = b Re L_s - i b Im L_s (1+w/2)/(1-w/2), w = conj(z)^N.
(2) best approximation from a subspace of E of dimension ~ 4 log2 N (upper bound for the distance)."""
import numpy as np, cvxpy as cp, sys, time
from test_lemma73 import Phi
def data(k):
    N=2**k; r=0.5**(1/N); a=(1-r)*N; b=a/np.log(2)
    G=16*N
    idx=set(range(0,min(64*16,G//2)+1))
    m=64*16
    while m<G//2:
        m=int(m*1.12); base=(m//16)*16
        idx.update(i for i in range(base,base+17) if i<=G//2)
    idx=np.array(sorted(idx)); z=np.exp(2j*np.pi*idx/G)
    p=Phi(0,z)+a*sum(Phi(l,z) for l in range(k+1))
    w=np.conj(z)**N
    def ev(c):                      # sum_{n>=1} c_n z^n at the chosen points
        x=np.zeros(G,complex); x[:len(c)]=c
        return (np.fft.ifft(x)*G)[idx]
    return N,a,b,z,w,p,ev
def explicit(k):
    N,a,b,z,w,p,ev=data(k)
    n=np.arange(1,N); c=np.concatenate([[0],(1-n/N)/n]); L=ev(c)
    e=b*(np.conj(L)-0.5*w*L)/(1-0.5*w)
    return abs(p-e).max(), abs(p).max()
def reduced(k):
    N,a,b,z,w,p,ev=data(k)
    n=np.arange(1,N); cols=[]
    prev=np.zeros(N-1)
    for j in range(0,2*k+1):
        S=2**(j/2)
        cur=np.maximum(1-n/S,0) if j<2*k else 1-n/N
        d=(cur-prev)/n; prev=cur
        if not d.any(): continue
        L=ev(np.concatenate([[0],d]))
        cols.append(np.conj(L)/(1-0.5*w)); cols.append(w*L/(1-0.5*w))
    cols.append(np.conj(z)/(1-0.5*w)); cols.append(w/(1-0.5*w)); cols.append(w*np.conj(z)/(1-0.5*w))
    A=np.array(cols).T
    x=cp.Variable(A.shape[1]); t=cp.Variable()
    prob=cp.Problem(cp.Minimize(t),[cp.norm(cp.vstack([A.real@x-p.real,A.imag@x-p.imag]),axis=0)<=t])
    prob.solve(solver=cp.CLARABEL)
    return t.value,A.shape[1]
if __name__=="__main__":
    for k in (3,4,5,6,7,8,10,12,14,16,18):
        t0=time.time()
        ex,pm=explicit(k); rd,dim=reduced(k)
        print('N=2^%-2d  U(1,1)=%.3f   ||U(1,.)-e|| explicit e: %.4f    best from a %d-dim. subspace of E: %.4f   (%.0fs)'%(k,pm,ex,dim,rd,time.time()-t0)); sys.stdout.flush()
    print('3*pi/2 =',1.5*np.pi)
