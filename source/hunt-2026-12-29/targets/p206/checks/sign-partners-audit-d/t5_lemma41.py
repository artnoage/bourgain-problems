# Lemma 4.1 numerically (own code): walls with Legendre symbols
import numpy as np
def isprime(n): return n>1 and all(n%p for p in range(2,int(n**.5)+1))
def bump(z,a,b): # 1 for |z|<=a, 0 for |z|>=b, smooth
    x=np.clip((np.abs(z)-a)/(b-a),0,1); f=lambda s: np.where(s>0,np.exp(-1/np.maximum(s,1e-300)),0)
    return f(1-x)/(f(1-x)+f(x))
def test(q,walls,mfac):
    # grid of q*mfac points; walls = list of (center,halfwidth in units 1/q)
    n=q*mfac; y=np.arange(n)/n
    leg=np.array([1]+[1 if pow(r,(q-1)//2,q)==1 else -1 for r in range(1,q)])
    zeta=1-np.prod([1-bump(((y-c+.5)%1-.5)*q,h/2,h) for c,h in walls],axis=0)
    supp=zeta>0; cnt=supp.reshape(q,mfac).sum(axis=0).max()   # q-fibre: index i + mfac*j
    kap=np.array([sum(0 for _ in ())]) 
    r=np.arange(q); kappa=np.real(np.fft.ifft(leg))  # q^-1 sum_r leg(r) e(rj/q)
    assert abs(kappa[0]-1/q)<1e-12 and np.abs(kappa[1:]).max()<=2/np.sqrt(q)
    # solve fibrewise
    b=np.zeros(n); bp=np.zeros(n); Z=zeta.reshape(q,mfac)
    K=np.array([[kappa[(k-j)%q] if k!=j else 0 for k in range(q)] for j in range(q)]) if q<1200 else None
    B=np.zeros_like(Z);Bp=np.zeros_like(Z)
    for i in range(mfac):
        z=Z[:,i]; J=np.nonzero(z)[0]
        if len(J)==0: continue
        KJ=np.array([[kappa[(k-j)%q] if k!=j else 0 for k in J] for j in J])
        al=1/(1+1/q); be=1/(1-1/q); D=np.diag(z[J])
        B[J,i]=np.linalg.solve(np.eye(len(J))+al*D@KJ,al*z[J]); Bp[J,i]=np.linalg.solve(np.eye(len(J))-be*D@KJ,be*z[J])
    b=B.reshape(-1);bp=Bp.reshape(-1)
    m=np.fft.fftfreq(n,1/n).astype(int); S=leg[m%q]
    Sb=np.real(np.fft.ifft(S*np.fft.fft(b)));Sbp=np.real(np.fft.ifft(S*np.fft.fft(bp)))
    c=(1-(b+Sb))/(1-2*b.mean()); cp=1-(bp-Sbp)
    ch=np.fft.fft(c)/n; cph=np.fft.fft(cp)/n; nz=m!=0
    one=1-zeta
    pos=one>1e-13
    print("q",q,"max pts/fibre",cnt,"sqrt(q)/16=%.2f"%(q**.5/16),"mean c,c':",c.mean(),cp.mean(),
      "ratio c/(1-z) in [%.3f,%.3f], c'/(1-z) in [%.3f,%.3f]"%((c/one)[pos].min(),(c/one)[pos].max(),(cp/one)[pos].min(),(cp/one)[pos].max()),
      "c on {zeta=1}:",np.abs(c[~pos]).max(),np.abs(cp[~pos]).max(),
      "forbidden coeffs c, c':",np.abs(ch[nz&(S==-1)]).max(),np.abs(cph[nz&(S==1)]).max())
assert isprime(1009) and isprime(4129) and 4129%4==1
test(1009,[(0.3,0.24)],120)
test(4129,[(0.3,0.24),(0.31,0.2),(0.7,0.24),(0.01,0.1)],64)
q=16253
while not(isprime(q) and q%4==1): q+=1
test(q,[(k/7.0+0.013*k*k,0.2) for k in range(7)],24)
