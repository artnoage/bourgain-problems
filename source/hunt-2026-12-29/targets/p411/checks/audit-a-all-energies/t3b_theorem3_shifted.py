"""Same as t3 but the box is symmetric in the commutator coordinates (a,b)=(n1,n2+k),
so that the conservation law (9.2) is exact in the finite box."""
import numpy as np, sys
sys.argv=['x']
exec(open('t3_theorem3.py').read().split("print(\"bounded solution")[0])
def run(lam,th1,k,L,w,eps,T,dt):
    n1=np.arange(-L,L+1); n2=n1-k
    th2=th1+0.5+k*om
    V=2*lam*np.cos(2*np.pi*(th1+n1*om))[:,None]+2*lam*np.cos(2*np.pi*(th2+n2*om))[None,:]+eps*w(n1[:,None]-n2[None,:])
    R=4+4*lam+abs(eps)+0.01
    f=np.zeros((2*L+1,2*L+1),complex); f[L,L]=1
    X=np.maximum(abs(n1)[:,None],abs(n2)[None,:]); sg=(-1.0)**n2
    e=eps*float(w(np.array(k))); acc=0; rec=[]; dev=0; nxt=10
    for s in range(1,int(T/dt)+1):
        f=evolve(V,f,dt,R); p=abs(f)**2; acc+=((1.0+X)**2*p).sum()
        dev=max(dev,abs((np.diag(f)*sg).sum()*sg[L]-np.exp(-1j*e*s*dt)))
        if s*dt>=nxt: rec.append((s*dt,acc/s,dev)); nxt*=2
    return rec
for name,k,w in (('1_{-1,0,1}',2,w3),('(-1)^d',1,alt),('contact at 0, k=3 (theorem does not apply)',3,contact(0))):
    for eps in (0.3,1.5):
        print(name,"k",k,"eps",eps)
        for r in run(1.5,0.1234,k,40,w,eps,1300,0.5): print("   T=%7.1f avg q=2 moment %9.4f   max|trace-e^{-iEt}| %.1e"%r)
