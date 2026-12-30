# L(e,y), slopes, l(e), a'(e): checks of (9.1), 9.2 (derivative of G_0), 9.3 ((9.2),(9.3), main term), Remark (ii) in 1.2
import numpy as np
om=(np.sqrt(5)-1)/2
def V(c,s,z):
    # v(z)=sum c_k cos 2pi k z + s_k sin 2 pi k z
    return sum(ck*np.cos(2*np.pi*k*z) for k,ck in c.items())+sum(sk*np.sin(2*np.pi*k*z) for k,sk in s.items())
def m_fun(c,s,e,y,om=om,n=400,G=256):
    x=np.arange(G)/G
    m=np.full(G,5.0+0j)
    for j in range(n,-1,-1):
        T=e-V(c,s,x-j*om+1j*y)
        m=T-1/m
    return x,m
def L_hyp(c,s,e,y,**kw):
    x,m=m_fun(c,s,e,y,**kw); return np.mean(np.log(np.abs(m)))
def L_gen(c,s,e,y,om=om,n=2000,G=200):
    # generic Lyapunov exponent via products (slow convergence if not UH)
    x=(np.arange(G)+0.37)/G
    v0=np.ones(G,complex); v1=np.zeros(G,complex); S=np.zeros(G)
    burn=200
    for j in range(n+burn):
        T=e-V(c,s,x+j*om+1j*y)
        v0,v1=T*v0-v1,v0
        r=np.sqrt(abs(v0)**2+abs(v1)**2)
        if j>=burn: S+=np.log(r)
        v0/=r; v1/=r
    return S.mean()/n
def slope(c,s,e,y,d=1e-3):
    return (L_hyp(c,s,e,y+d)-L_hyp(c,s,e,y-d))/(2*d)/(2*np.pi)
# class (i): v0 with at most two zeros: v0=cos 2 pi x + eps sin 4 pi x (eps small); check count of zeros
def count_crit(c,s,G=200000):
    x=np.arange(G)/G
    f=V(c,s,x); d=np.diff(np.concatenate([f,f[:1]]))
    return np.sum(np.sign(d)*np.sign(np.roll(d,1))<0)
eps=0.1
c0={1:1.0}; s0={2:eps}

def xpm(s):
    # solutions of v0(x)=s
    from scipy.optimize import brentq
    G=20000; x=np.arange(G+1)/G; f=V(c0,s0,x)-s
    r=[brentq(lambda t: V(c0,s0,t)-s,x[i],x[i+1],xtol=1e-14) for i in range(G) if f[i]*f[i+1]<0]
    return sorted(r)
def dpsum(s):
    # (x_+ + x_-)'(s)=1/v0'(x+)+1/v0'(x-)
    def dv(x): return sum(-2*np.pi*k*ck*np.sin(2*np.pi*k*x) for k,ck in c0.items())+sum(2*np.pi*k*sk*np.cos(2*np.pi*k*x) for k,sk in s0.items())
    r=xpm(s); assert len(r)==2
    return sum(1/dv(t) for t in r)
if __name__=="__main__":
  for lam in (5,20,100,400):
      c={k:lam*v for k,v in c0.items()}; s={k:lam*v for k,v in s0.items()}
      y=0.25
      for sp in (0.0,0.5,-0.7):
          e=lam*sp
          h=1e-3*lam
          # derivative w.r.t. e2 of l(e)=L(e,y)-2 pi y (y fixed)
          dl=(L_hyp(c,s,e+1j*h,y)-L_hyp(c,s,e-1j*h,y))/(2*h)
          x,m=m_fun(c,s,e,y)
          # G=(m-sigma(.+om))^-1 ; W'(e)=int m'/m = int G
          h2=1e-5*lam
          mp=(m_fun(c,s,e+h2,y)[1]-m_fun(c,s,e-h2,y)[1])/(2*h2)
          Wp=np.mean(mp/m)
          print(f'lam={lam:4d} s={sp:5.2f} slope={slope(c,s,e,y):.6f}  lam*dl/de2={lam*dl:.6f}  -lam*Im W\'={-lam*Wp.imag:.6f}  -pi(x+ + x-)\'={-np.pi*dpsum(sp):.6f}')
  # reflection symmetric: a' = 0
  c={1:3.0,2:0.4}; s={}
  print('even potential: dl/de2=',(L_hyp(c,s,0.7+1e-2j,0.2)-L_hyp(c,s,0.7-1e-2j,0.2))/2e-2)
  c={1:3.0}; s={2:0.3}
  for e in (0.7,-1.5,2.0): print('non-symmetric lam=1.5 : e=',e,' slope',round(slope(c,s,e,0.25),6),' dl/de2=',(L_hyp(c,s,e+1e-2j,0.25)-L_hyp(c,s,e-1e-2j,0.25))/2e-2)
