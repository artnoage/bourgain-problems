"""B(s) = int over the arc (s_b,s_c) of an N-phase of the anti-invariant period per_v, along an analytic path C(s) crossing a coin where a non-real pair of critical
levels lies on |w|=1 inside the N-phase. A flat class has a real-analytic period. Test for a kink |s-s0|; compare the slope jump with the period of the class E."""
import numpy as np, sys
from scipy.integrate import quad
from scipy.optimize import brentq
from lib import *
from cross import state
def g23n(A,C,th):
    w=np.exp(1j*th); z=np.exp(.5j*th); Q=quarticX(A,w)      # in X=z x: coefficients Q_j z^j ; normalise by z^4 det C, x^2
    q=np.array([Q[j]*z**j for j in range(5)])/(w**2*w**1*np.linalg.det(C)) # XY p = q => p = q/(X Y); disc_Y(q)/(X^2 ... ) see below
    return q
def period_v(A,C,th):
    """positive real period of dX/sqrt(4X^3-g2X-g3) for quartic normalised to be real on |x|=1; = |per_v| of dk1/sqrt(D)"""
    w=np.exp(1j*th); z=np.exp(.5j*th); Q=quarticX(A,w); d=np.linalg.det(C)
    # q=XY p; p/(z^2 sqrt d) =: F real. F = q/(XY z^2 sqrt d); as quadratic in y=Y/z: F = (al Y^2+be Y+ga)/(X Y w sqrtd) ; coefficients of y^1,y^0,y^-1: al z/(X w sd), be/(X w sd), ga/(X z w sd)
    # D = (be^2-4 al ga)/(X^2 w^2 d) = sum Q_j X^(j-2)/(w^2 d) = sum Q_j z^(j-2)/(w^2 d) x^(j-2)
    q=np.array([Q[j]*z**(j-2) for j in range(5)])/(w*w*d)
    e,dd,c,b,a=q; I=(12*a*e-3*b*dd+c*c).real; J=(72*a*c*e+9*b*c*dd-27*a*dd*dd-27*e*b*b-2*c**3).real
    g2=I/12; g3=-J/432; r=np.roots([4,0,-g2,-g3]); re=[x.real for x in r if abs(x.imag)<1e-9*max(1,abs(x))]; e1=max(re) if len(re)==3 or len(re)==1 else max(re)
    o=[x for x in r]; i=int(np.argmin([abs(x-e1) for x in o])); o.pop(i); p=np.sqrt(e1-o[0]+0j); qv=np.sqrt(e1-o[1]+0j)
    x,y=p,qv
    for _ in range(40): 
        x,y=(x+y)/2,np.sqrt(x*y)
        if (x*np.conj(y)).real<0: y=-y
    return abs(np.pi/x)
def B(C,k,pts=None):
    st=state(C); A=st['A']; a,b=st['N'][k]; ps=[]
    for w in st['no']:
        for t in (np.angle(w)%(2*np.pi),np.angle(w)%(2*np.pi)+2*np.pi):
            if a<t<b: ps.append(t)
    v,err=quad(lambda t:period_v(A,C,t),a,b,points=sorted(set(np.round(ps,12))) if ps else None,limit=2000,epsabs=1e-12,epsrel=1e-12); return v,err,(a,b)
if __name__=="__main__":
    ev=np.load(sys.argv[1]); k0=int(sys.argv[2])
    for e in range(k0,min(k0+int(sys.argv[3]),len(ev))):
        C0,C1=ev[e]; 
        import scipy.linalg as sl
        K=sl.logm(C0.conj().T@C1); H=K/1j; H=(H+H.conj().T)/2
        path=lambda s: C0@expi(H,s)
        s0=state(path(0.)); s1=state(path(1.))
        # track the inner nonreal level that crosses: signed log|w| of the level nearest to the circle, followed continuously
        def f(s,guess):
            st=state(path(s)); w=min(st['no'],key=lambda x:abs(x-guess)); return w
        # follow the closest pair by node position X (which distinguishes the two partners)
        N=200; S=np.linspace(0,1,N+1); st=s0; w=min(st['no'],key=lambda x:abs(np.log(abs(x)))); X=node(st['A'],w)[0]; L=[np.log(abs(w))]; Wt=[w]
        for s in S[1:]:
            st=state(path(s)); w=min(st['no'],key=lambda x:abs(node(st['A'],x)[0]-X)+abs(x-w)); X=node(st['A'],w)[0]; L.append(np.log(abs(w))); Wt.append(w)
        L=np.array(L); i=np.where(L[:-1]*L[1:]<0)[0]
        if len(i)==0: print(e,"no transversal crossing"); continue
        i=i[0]; sc=S[i]+(S[i+1]-S[i])*L[i]/(L[i]-L[i+1]); th=np.angle(Wt[i])%(2*np.pi)
        st=state(path(sc)); k=[j for j,(a,b) in enumerate(st['N']) if a<th<b or a<th+2*np.pi<b]
        if not k: print(e,"not in N"); continue
        k=k[0]; h=0.02
        vals={m:B(path(sc+m*h),k)[0] for m in (-4,-3,-2,-1,1,2,3,4)}
        # one-sided cubic extrapolations to sc: value and slope
        def fit(sg):
            x=np.array([sg*m*h for m in (1,2,3,4)]); y=np.array([vals[sg*m] for m in (1,2,3,4)]); c=np.polyfit(x,y,3); return c[-1],c[-2]
        vm,dm=fit(-1); vp,dp=fit(1)
        # predicted jump: period of E: 2*int_1^{|w|} per_r d log|w| -> derivative; per_r at w0 on the circle, dlog|w|/ds
        dl=(L[i+1]-L[i])/(S[i+1]-S[i])
        print(e,"r",st['n'],"crossing at s=%.4f theta=%.4f"%(sc,th),"B left %.7f right %.7f"%(vm,vp),"slopes %.6f %.6f"%(dm,dp),"jump %.6f"%(dp-dm),"dlog|w|/ds=%.5f"%dl,"jump/dlog=%.6f"%((dp-dm)/dl),flush=True)
