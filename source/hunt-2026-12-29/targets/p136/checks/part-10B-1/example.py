# Two degrees of freedom, h=|I|^2/2, perturbation F_eps with |F_eps|<=eps, |grad F_eps|<=C:
# the curve I*(s)=e(phi0+eps s), theta*'=I* is a solution. Check: periodicity/overlap, gradient bounds, ODE.
import numpy as np
phi0=np.pi/6; ell=np.pi/6
def bump(x):
    return np.where(x>0,np.exp(-1/np.where(x>0,x,1)),0.)
def dbump(x):
    return np.where(x>0,np.exp(-1/np.where(x>0,x,1))/np.where(x>0,x,1)**2,0.)
def step(x):   # 1 for x<=0, 0 for x>=1
    a=bump(1-x); b=bump(x); return a/(a+b)
def dstep(x):
    a=bump(1-x); b=bump(x); da=-dbump(1-x); db=dbump(x); return (da*b-a*db)/(a+b)**2
chi=lambda q: step((q-0.25)/0.75)
dchi=lambda q: dstep((q-0.25)/0.75)/0.75
e=lambda p: np.stack([np.cos(p),np.sin(p)],-1)
nu=lambda p: np.stack([-np.sin(p),np.cos(p)],-1)
class Ex:
    def __init__(s,eps):
        s.eps=eps; s.S=ell/eps; s.c=nu(phi0)/eps
    def thstar(s,t): return s.c-nu(phi0+s.eps*t)/s.eps
    def zeta(s,t): return step(-t)*step(t-s.S)
    def dzeta(s,t): return -dstep(-t)*step(t-s.S)+step(-t)*dstep(t-s.S)
    def term(s,P,I):
        """value and gradients of f_eps at the point P of the plane"""
        eps=s.eps; d=s.c-P; r=np.hypot(d[...,0],d[...,1])
        n=d/r[...,None]                                   # = nu(phi)
        phi=np.arctan2(-n[...,0],n[...,1])
        t=(phi-phi0)/eps; y=1/eps-r
        ph=phi0+eps*t; Is=e(ph); dI=I-Is; q=(dI**2).sum(-1)/eps**2; w=y*y/eps**2
        c1=chi(w); c2=chi(q); z=s.zeta(t)
        ok=(np.abs(y)<1)
        val=-y*c1*c2*z
        fy=-(c1+2*w*dchi(w))*c2*z
        fs=-y*c1*(dchi(q)*(-2*(dI*eps*nu(ph)).sum(-1)/eps**2)*z+c2*s.dzeta(t))
        fI=(-y*c1*dchi(q)*z*2/eps**2)[...,None]*dI
        fth=nu(ph)*fy[...,None]+(e(ph)*(fs/(1-eps*y))[...,None])
        o=ok[...,None]
        return np.where(ok,val,0.),np.where(o,fth,0.),np.where(o,fI,0.)
    def F(s,th,I,wide=1):
        t0=np.clip((np.arctan2(I[...,1],I[...,0])-phi0)/s.eps,-1.5,s.S+1.5)
        k0=np.round((s.thstar(t0)-th)/(2*np.pi))
        v=0.;gt=0.;gi=0.;cnt=0
        for a in range(-wide,wide+1):
            for b in range(-wide,wide+1):
                x,y,z=s.term(th+2*np.pi*(k0+np.array([a,b])),I)
                v=v+x;gt=gt+y;gi=gi+z;cnt=cnt+(x!=0)
        return v,gt,gi,cnt
def rhs(E,th,I,eps):
    v,gt,gi,c=E.F(th,I); return I+eps*gi,-eps*gt
def rk4(E,th,I,eps,T,dt):
    n=int(np.ceil(T/dt)); h=T/n; mx=np.zeros(th.shape[:-1]); I0=I.copy()
    for _ in range(n):
        a,b=rhs(E,th,I,eps); a2,b2=rhs(E,th+h/2*a,I+h/2*b,eps); a3,b3=rhs(E,th+h/2*a2,I+h/2*b2,eps); a4,b4=rhs(E,th+h*a3,I+h*b3,eps)
        th=th+h/6*(a+2*a2+2*a3+a4); I=I+h/6*(b+2*b2+2*b3+b4)
        mx=np.maximum(mx,np.abs(I-I0).sum(-1))
    return th,I,mx
if __name__=="__main__":
    rng=np.random.default_rng(1)
    for eps in (0.1,0.05,0.02,0.01):
        E=Ex(eps)
        # sample near the curve, reduced mod 2 pi, to test overlap and gradient
        t=rng.uniform(-1,E.S+1,400000); y=eps*rng.uniform(-1,1,t.size); J=e(phi0+eps*t)+eps*rng.uniform(-1,1,(t.size,2))
        P=np.mod(E.thstar(t)+y[:,None]*nu(phi0+eps*t),2*np.pi)
        v,gt,gi,c=E.F(P,J,2)
        # finite difference check of the gradient
        hh=1e-6*eps; m=2000; err=0
        for a in range(2):
            d=np.zeros(2); d[a]=hh
            err=max(err,np.abs((E.F(P[:m]+d,J[:m])[0]-E.F(P[:m]-d,J[:m])[0])/(2*hh)-gt[:m,a]).max(),np.abs((E.F(P[:m],J[:m]+d)[0]-E.F(P[:m],J[:m]-d)[0])/(2*hh)-gi[:m,a]).max())
        th,I,mx=rk4(E,np.zeros((1,2)),e(np.array([phi0])),eps,E.S,min(0.02,eps/2))
        print(f"eps={eps}: max|F|/eps={np.abs(v).max()/eps:.3f} max|F_theta|={np.abs(gt).max():.2f} max|F_I|={np.abs(gi).max():.2f} max number of terms={c.max()} fd-err={err:.1e}; ODE: I(S)={I[0]}, expected {e(phi0+ell)}, |theta-theta*|={np.abs(th[0]-E.thstar(E.S)).max():.1e}",flush=True)
