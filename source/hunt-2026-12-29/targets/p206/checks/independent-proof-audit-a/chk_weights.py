"""Constructive finite test of Corollary 5.4: for given e with |e|<=1 and avg(e sin 2Psi)=0 find Omega with E[Omega]=e (up to a small
error) and report r = max |Omega|/w.  Omega = w * (sum_x E(x;l)y(x))/(sum_x E(x;l))^2 with A y = e (least-norm solution), and
sum_x E(x;l) >= K for every type, so |Omega|/w <= |(B y)/(B 1)|/K."""
import numpy as np, scipy.sparse.linalg as sla, time
from chk_orbit2 import build
from chk_orbit3 import scaled
from chk_orbit4 import psi
TP=2*np.pi
def test(label,B,n,K,Psi,rng):
    D=scaled([B],n); S=1/np.sqrt(D); BT=B.T.tocsr()
    A=lambda x: (BT@(B@(np.asarray(x).ravel()*S)))*n*S
    lm=5.; Op=sla.LinearOperator((n,n),matvec=lambda x: lm*np.asarray(x).ravel()-A(x),dtype=np.float64)
    mu,V=sla.eigsh(Op,k=1,which='LA',tol=1e-8,ncv=40); v=V[:,0]
    one=np.asarray(B.sum(1)).ravel()
    s=np.sin(2*Psi); proj=lambda e: e-(e@s)/(s@s)*s
    N=round(n**(1/6)) if False else None
    cand={'random signs':rng.choice([-1.,1.],n),'cos 2Psi':np.cos(2*Psi),'sin Psi':np.sin(Psi),'sin 6Psi':np.sin(6*Psi),
          'single point (median D)':(np.arange(n)==np.argsort(D)[n//2]).astype(float),'single point (min D)':(np.arange(n)==np.argmin(D)).astype(float),
          'sign of sin 4Psi':np.sign(np.sin(4*Psi)),'t-slice':(np.arange(n)<n//K).astype(float)}
    out=[]
    for name,e in cand.items():
        e=proj(e); e=e/np.abs(e).max()
        g=e*S; g=g-(g@v)*v
        z,info=sla.cg(sla.LinearOperator((n,n),matvec=lambda x:(lambda u:A(u)-(A(u)@v)*v)(np.asarray(x).ravel()-(np.asarray(x).ravel()@v)*v)+(np.asarray(x).ravel()@v)*v,dtype=np.float64),g,rtol=1e-7,maxiter=2000)
        y=z*S; r=np.abs((B@y)/one).max()/K
        res=np.abs((BT@(B@y))*n-e).max()
        out.append('%s: r=%.3g, sup error %.2g'%(name,r,res))
    print(label,'mu=%.3g, min D %.3g, median D %.3g;'%(lm-mu[0],D.min(),np.median(D)),'; '.join(out),flush=True)
if __name__=='__main__':
    rng=np.random.default_rng(3)
    for N,M,h in ((5,4,.1),(5,5,.1),(5,5,.03),(7,4,.1),(7,4,.03)):
        n=N**(M+1); P=rng.random(n)*TP; B=build(N,M,P,N,h,30.,1/(N+1)); test('independent phases N=%d M=%d h=%.2f:'%(N,M,h),B,n,N,P,rng)
    for N,ms,a,h in ((5,(3,2),(.2,),.1),(5,(3,2),(.2,),.03),(7,(3,1),(.2,),.03)):
        P=psi(N,ms,a,rng); n=len(P); B=build(N,sum(ms),P,N,h,30.,1/(N+1)); test('blocks %s a=%s N=%d h=%.2f:'%(ms,a,N,h),B,n,N,P,rng)
