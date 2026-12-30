# Thouless-type test of Proposition 8: rational approximants p/q of the golden mean, phi=1/2 (k=0),
# operator restricted to the strip |n1-n2|<=W, periodic along the diagonal (n1,n2)->(n1+q,n2+q) with Bloch phase kap.
# Total width of the bands in windows on both sides of f(0), as q grows.
import numpy as np, scipy.linalg as sl, sys
def fib(n):
    a,b=1,1
    out=[(1,1)]
    for _ in range(n):
        a,b=b,a+b
        out.append((a,b))
    return out
def Hbloch(p,q,lam,f,W,th1,kap,phi=0.5):
    js=np.arange(-W,W+1); m=len(js); N=q*m
    idx=lambda n,j:(n%q)*m+(j+W)      # site (n1,n2)=(n, n-j)
    H=np.zeros((N,N),complex)
    om=p/q
    for n in range(q):
        for j in js:
            i=idx(n,j); n1=n; n2=n-j
            H[i,i]+=lam*np.cos(2*np.pi*(th1+n1*om))+lam*np.cos(2*np.pi*(th1+phi+n2*om))+f.get(int(j),0.0)
            # hop n1->n1+1: (n+1, j+1)
            if j+1<=W:
                k=idx(n+1,j+1); ph=np.exp(1j*kap) if n+1>=q else 1.0
                H[k,i]+=np.conj(ph) if False else ph; H[i,k]+=np.conj(ph)
            # hop n2->n2+1: (n, j-1)
            if j-1>=-W:
                k=idx(n,j-1); H[k,i]+=1; H[i,k]+=1
    return H
def bands(p,q,lam,f,W,th1,u,win):
    e0=sl.eigvalsh(Hbloch(p,q,lam,f,W,th1,0.0)); e1=sl.eigvalsh(Hbloch(p,q,lam,f,W,th1,np.pi))
    lo=np.minimum(e0,e1); hi=np.maximum(e0,e1); w=hi-lo
    res=[]
    for (a,b) in win:
        sel=(lo>=u+a)&(hi<=u+b); sel2=(hi>u+a)&(lo<u+b)
        tot=np.sum(np.minimum(hi[sel2],u+b)-np.maximum(lo[sel2],u+a))
        res.append((tot,sel2.sum()))
    return res
F=fib(12)
cases={
 'lam=1,u=7,f(1)=.5,f(-1)=-2,f(2)=.9 (i)':(1.0,{0:7.0,1:.5,-1:-2.,2:.9},7,[(0,.05),(0,.4),(-.05,0),(-.4,0)]),
 'lam=1,u=-7,f(1)=-.5,f(-1)=2,f(2)=-.9 (ii)':(1.0,{0:-7.0,1:-.5,-1:2.,2:-.9},7,[(0,.05),(0,.4),(-.05,0),(-.4,0)]),
 'lam=20,u=50,f(1)=5,f(-1)=-30,f(2)=-12 (i)':(20.0,{0:50.0,1:5.,-1:-30.,2:-12.},4,[(0,.05),(0,.1),(0.1,.4),(-.05,0),(-.4,-.05)]),
}
if __name__=="__main__":
  for name,(lam,f,W,win) in cases.items():
      print(name,'W=',W,'windows',win)
      for (p,q) in F[5:11]:
          if q*(2*W+1)>1500: continue
          print('  p/q=%d/%d'%(p,q),' '.join('%.3e(%d)'%r for r in bands(p,q,lam,f,W,0.1234/1.0,f[0],win)))
