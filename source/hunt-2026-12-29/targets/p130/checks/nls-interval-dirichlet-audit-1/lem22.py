# Lemma 2.2 and invariance of the odd points, numerically: modes |n|<=N, f(y)=f1*y+f2*y^2; RK4 with small steps, double precision.
import re, numpy as np
src=open('test_lemma21L.py',encoding='utf8').read()
src=src.replace("return ok, len(Pred), big, vals4, len(deg4k0), [(k[2], v) for k, v in deg0.items()]","return P, Pred")
src=src[:src.index("for p, Ns in [")]
ns={}; exec(src,ns); run=ns['run']
def comp(P):                                   # arrays of exponents and coefficients
    ks=list(P); return np.array([k[0] for k in ks]),np.array([k[1] for k in ks]),np.array([k[2] for k in ks]),np.array([float(P[k]) for k in ks])
def grad(C,u,m):                               # d/d conj u_n and d/dm
    a,b,mu,c=C; ub=u.conj(); K=len(u)
    base=c*np.prod(u**a,axis=1); g=np.zeros(K,complex)
    pm=m**mu
    for n in range(K):
        bb=b.copy(); f=bb[:,n].astype(float); bb[:,n]=np.maximum(bb[:,n]-1,0)
        g[n]=np.sum(base*pm*f*np.prod(ub**bb,axis=1))
    dm=np.sum(base*np.prod(ub**b,axis=1)*mu*np.where(mu>0,m**np.maximum(mu-1,0),0))
    return g,dm.real
N=2; f=[0.7,-0.9]; Ps=[run(N,1),run(N,2)]; H=[comp(p[0]) for p in Ps]; R=[comp(p[1]) for p in Ps]; n=np.arange(-N,N+1)
w=[f[0]/2,f[1]/3]
def XH(u): return -1j*(n*n*u+sum(wi*grad(C,u,1.0)[0] for wi,C in zip(w,H)))
def XK(z,m):
    u=z[:-1]; G=[grad(C,u,m) for C in R]
    return np.append(-1j*(n*n*u+sum(wi*g[0] for wi,g in zip(w,G))),sum(wi*g[1] for wi,g in zip(w,G)))
def rk(F,y,T,k):
    h=T/k
    for _ in range(k):
        a=F(y);b=F(y+h/2*a);c=F(y+h/2*b);d=F(y+h*c); y=y+h/6*(a+2*b+2*c+d)
    return y
rng=np.random.default_rng(1)
for name in ('odd','general'):
    u=rng.normal(size=2*N+1)+1j*rng.normal(size=2*N+1); u*=0.35
    if name=='odd': u=(u-u[::-1])/2
    m=np.sum(abs(u)**2)
    for k in (500,1000,2000):
        y=rk(XH,u,1.0,k); z=rk(lambda x:XK(x,m),np.append(u,0),1.0,k); ww,th=z[:-1],z[-1].real
        print('%-8s steps %5d |u(t)-e^{-i th}w(t)|=%.2e  theta_*(1)=%.6f  |m(w)-m|=%.1e  oddness defect H: %.1e K: %.1e'%(name,k,np.max(abs(y-np.exp(-1j*th)*ww)),th,abs(np.sum(abs(ww)**2)-m),np.max(abs(y+y[::-1])),np.max(abs(ww+ww[::-1]))))
