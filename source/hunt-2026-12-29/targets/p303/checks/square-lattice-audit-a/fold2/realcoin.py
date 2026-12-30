"""END-TO-END TEST with real coins near a symmetric A3^- point.
 (i)  b_0,b_1 of (4.1) (A_2 form P=(s-s_mid)+d y-y^3) from vanishing-cycle integrals of the k1-integrand, J_j from own series, a:=M-b_0J_0-b_1J_1 for Im s>0;
      test: a and b_j are holomorphic (polynomial fits predict other points);
 (ii) Y = F^+ + F^- = coefficient of |s-s_mid|^{-1} in N^*N (both sides) by averaging over the six-fold circle;
 (iii) comparison with the prediction (4.4) of the text."""
from flint import acb, arb, acb_mat, acb_poly, ctx
import mpmath as mp, sys, itertools, pickle
ctx.prec=330; mp.mp.dps=95
import coinM; ctx.prec=330
from coinM import pieces, quartic, roots, frommp, M as Mof
from nf import *
from crit import terms, newton
from family import fam, nearlevels, D, crits
def S(x): return mp.nstr(x,90)
def ac(x):
    x=mp.mpc(x); return acb(arb(S(x.real)),arb(S(x.imag))).mid()
def mc(x): return mp.mpc(mp.mpf(x.real.mid().str(95,radius=False)),mp.mpf(x.imag.mid().str(95,radius=False)))
def mat(A): return mp.matrix([[mc(A[i,j]) for j in range(4)] for i in range(4)])
def polish(co,rt,it=8):
    p=acb_poly(co); dp=p.derivative(); out=[]
    for x in rt:
        x=acb(x).mid()
        for _ in range(it): x=(x-p(x)/dp(x)).mid()
        out.append(x)
    return out
def critical(h,g):
    """conj of the family coin; returns C, s-values of the fold pair (0 and s1) and of the third point, with their k"""
    C=fam(mp.mpf(h),mp.mpf(g)); C=C.conjugate(); tm=terms(C)
    a=D['a']; b=mp.sqrt(1-a*a); dirn=mp.matrix([2*b*D['v2'],-2*a*D['v1'],0])
    sols=[]
    q=mp.mpf(h)/mp.mpf(g)
    tries=[dirn*(q*f) for f in (-2,-1,-.5,.5,1,2)]
    tries+=[dirn*(mp.mpf(g)*f) for f in (-3,-3.5,-4,-4.5,-2.6,3,3.5,4,4.5,2.6)]
    for x0 in tries:
        try: x=newton(tm,x0,it=60,tol=mp.mpf(10)**(-74))
        except ZeroDivisionError: continue
        if x is None or mp.norm(x)<1e-60 or mp.norm(x)>14*abs(g): continue
        if all(mp.norm(x-y)>mp.mpf(10)**(-50) for y in sols): sols.append(x)
    sols.sort(key=lambda x:mp.norm(x)); return C,sols
class Coin:
    def __init__(s,h,g,rho=mp.mpf('0.3'),n=80,info=True):
        s.C,sol=critical(h,g); s.sol=sol; assert len(sol)>=2,len(sol)
        s1=mp.re(sol[0][2]); s3=mp.re(sol[1][2]); s.s1=s1; s.s3=s3; s.mid=s1/2; s.d=3*(abs(s1)/4)**(mp.mpf(2)/3)
        # lambda, eps from the ratio of levels
        Tt=abs(s1/2)/abs(s3-s.mid); f=lambda e:(lambda c:abs(c[1]-c[2])/2/abs(c[0]-(c[1]+c[2])/2)-Tt)(crits(e))
        e0=12*(27*Tt/8)**(mp.mpf(2)/3); s.eps=mp.findroot(f,(e0,e0*mp.mpf('1.01')),tol=1e-60,maxsteps=100); c=crits(s.eps)
        s.lam=(abs(s3-s.mid)/abs(c[0]-(c[1]+c[2])/2))**(mp.mpf(1)/4); s.lam=abs(s.lam)
        s.rs=rho*s.lam**4; s.Cf=frommp(s.C); s.n=n
        if info: print("h,g",h,g,"levels: s1",mp.nstr(s1,8),"s3",mp.nstr(s3,8)," lambda",mp.nstr(s.lam,10)," eps",mp.nstr(s.eps,10)," d",mp.nstr(s.d,8),flush=True)
    def M(s,sig):
        z=(acb(0,1)*(ac(s.mid)+sig)).exp().mid(); return Mof(s.Cf,z,n=s.n,ratio=0.5)
    def periods(s,sig,N=140):
        """b_0,b_1 at s=mid+sig (sig acb)"""
        z=(acb(0,1)*(ac(s.mid)+sig)).exp().mid(); rt=polish(quartic(s.Cf,z),roots(s.Cf,z)); ks=[(x.log()/acb(0,1)).mid() for x in rt]
        ks.sort(key=lambda x: float(abs(x).mid())); ks=ks[:3]
        ys=polish([sig,ac(s.d),acb(0),acb(-1)],[x.mid() for x in acb_poly([sig,ac(s.d),0,-1]).roots()])
        # best affine matching with real factor
        best=None
        for pm in itertools.permutations(range(3)):
            u=[complex(ks[pm[i]]) for i in range(3)]; w=[complex(y) for y in ys]; um=sum(u)/3; wm=sum(w)/3
            c=sum((x-um)*(y-wm).conjugate() for x,y in zip(u,w))/sum(abs(y-wm)**2 for y in w); err=sum(abs(x-um-c*(y-wm))**2 for x,y in zip(u,w))/sum(abs(x-um)**2 for x in u)
            err+=1e3*(abs(c.imag/abs(c))>0.3)
            if best is None or err<best[0]: best=(err,pm,c)
        ks=[ks[i] for i in best[1]]; s.cfac=best[2]
        def cyc_y(a,b):
            m=(a+b)/2; r=(b-a)/2; o=(ys[0]+ys[1]+ys[2])-a-b; I0=acb(0);I1=acb(0)
            for l in range(N):
                th=(arb(2*l+1)/(2*N)); c=arb.cos_pi(th); y=m+r*c
                # P=-(y-a)(y-b)(y-o) = -(r^2)(c^2-1)(y-o) = r^2 sin^2 (y-o);  sqrt = r sin * sqrt(y-o)
                w=sq(y-o,m-o); I0+=1/w; I1+=y/w
            return (I0*arb.pi()/N).mid(),(I1*arb.pi()/N).mid()
        def sq(x,ref):
            """square root of x continuous from ref (|x/ref-1|<1 region or cut-free)"""
            return ref.sqrt()*(x/ref).sqrt()
        def cyc_k(a,b):
            m=(a+b)/2; r=(b-a)/2; I=acb_mat(4,4); o=(ks[0]+ks[1]+ks[2])-a-b
            for l in range(N):
                th=(arb(2*l+1)/(2*N)); c=arb.cos_pi(th); sn=arb.sin_pi(th); k=m+r*c; X=(acb(0,1)*k).exp().mid()
                (gg,be,al),(nm,n0,n1)=pieces(s.Cf,z,X); R2=(be*be-4*al*gg)
                q=(R2/(sn*sn)).mid()      # = analytic, nonvanishing on the segment
                if l==0: root=q.sqrt(); 
                else:
                    root2=q.sqrt()
                    if float(abs(root2-root).mid())>float(abs(root2+root).mid()): root2=-root2
                    root=root2
                Kk=nm*al+n1*gg; I+=(2*n0-Kk*(be/(al*gg)))*(r/root)
            # int g dk/(2 pi), g = f_+ - f_-
            return (I*(acb(1)/(2*N))).mid(), None
        prs=((0,1),(1,2)); eq=[]
        for (i,j) in prs:
            y0,y1=cyc_y(ys[i],ys[j]); G,_=cyc_k(ks[i],ks[j]); eq.append((2*y0,2*y1,G))
        return eq
    def solve_b(s,eq,sg):
        (a0,a1,G),(c0,c1,H)=eq; H=H*acb(sg); dt=a0*c1-a1*c0; return ((G*c1-H*a1)*(1/dt)).mid(),((H*a0-G*c0)*(1/dt)).mid()
if __name__=="__main__":
    K=Coin(mp.mpf('1e-6'),mp.mpf('0.1'))
    print([mp.nstr(x,8) for x in K.sol[0]],[mp.nstr(x,8) for x in K.sol[1]])
    import time
    t=time.time(); sig=ac(K.rs*mp.expj(1)); X=K.M(sig); print("M time",time.time()-t); t=time.time(); eq=K.periods(sig); print("period time",time.time()-t,"cfac",K.cfac)
    eq2=K.periods(sig,N=180); print("convergence of cycles",max(abs(complex((eq[0][2]-eq2[0][2])[i,j])) for i in range(4) for j in range(4)))
