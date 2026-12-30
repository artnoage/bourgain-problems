# Lemma 2.3 (Claim on Z/N1): min eigenvalue of theta on {v : vhat(s)=0 if s mod P in R and |s|>L}; uniform in N1?
import numpy as np, sys
def theta_fn(arcs):
    # smooth-ish theta in [0,1] with zero set = union of arcs (closed), continuous
    def th(t):
        t=np.mod(t,1.0); d=np.full_like(t,1.0)
        for a,b in arcs:
            c=(a+b)/2; hw=(b-a)/2; x=np.abs((t-c+0.5)%1-0.5); d=np.minimum(d,np.maximum(0,x-hw))
        return np.minimum(1,(d/0.03)**1)
    return th
def nu(th,P,res=4000):
    ts=(np.arange(res)/res)/P; m=0
    for t0 in ts:
        m=max(m,int((th(t0+np.arange(P)/P)<=1e-14).sum()))
    return m
def mineig(th,P,R,L,N1,t0):
    s=np.arange(N1); sm=np.minimum(s,N1-s); allowed=~(np.isin(s%P,R)&(sm>L))
    S=s[allowed]; T=th(t0+s/N1)
    # matrix <th e_s, e_s'> = That(s'-s)
    That=np.fft.fft(T)/N1
    M=That[(S[:,None]-S[None,:])%N1]
    return np.linalg.eigvalsh(M)[0]
P=27
rng=np.random.default_rng(0)
for arcs in ([(0.1,0.1+2.5/27)],[(0.1,0.1+1.2/27),(0.5,0.5+0.7/27)],[(0.0,3.9/27)]):
    th=theta_fn(arcs); v=nu(th,P)
    for d in (1,2,5):
        for mult in (1,2,3):
            R=np.array([(3+i*d)%P for i in range(min(P,mult*v))])
            out=[]
            for N1 in (81,243,729,2187 if mult==2 and d==1 else 486):
                e=min(mineig(th,P,R,5,N1,t0) for t0 in np.linspace(0,1.0/N1,4)[:3])
                out.append((N1,float('%.3e'%e)))
            print("arcs",[tuple(round(z,3) for z in a) for a in arcs],"nu",v,"|R|",len(R),"d",d,"L=5:",out)
