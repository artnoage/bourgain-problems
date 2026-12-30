"""T2. Exact resonances X of a finite block near an exceptional point, all M_* of them, by Newton from the Taylor polynomial.
Exact equation (Lemma 3 with V={k}):  lam^2 (v(X)-e) = cf(X,Y,e,mu)   (continued fractions, no approximation).
(i)  error of (F.11) times lam^4 divided by the predicted leading term  1/(p1^2 p2^2 p3) + 1/(q1^2 q2^2 q3)  -> 1
(ii) (F.13): lhs-rhs, times lam^4*A
(iii)(F.18): error/(A*(1+|tau|+|l|)+lam^-2)   must stay bounded, l = left side of (F.13)
energies nu = -mu c_* + s*lam^(-a), many a; blocks with iota=(1,1),(1,0),(0,1)."""
from pots import *
import random, sys
import mpmath as m
mp.dps = 90
random.seed(5)
def taylor_v(P, n):
    # Taylor coefficients of v at x_* by FFT-like contour sums on a circle radius r
    N=128; r=mpf(1)/50
    pts=[r*m.expjpi(mpf(2*i)/N) for i in range(N)]
    vals=[P['v'](P['xs']+z) for z in pts]
    return [ (sum(vals[i]*m.expjpi(-mpf(2*i*j)/N) for i in range(N))/N/r**j).real for j in range(n)]
def roots_near(P, Ms, Y, nu, mu, nl, nr, tc):
    e=P['es']+nu
    Phi=lambda xi: P['v'](P['xs']+xi)-e-mu*cf(P, P['xs']+xi, Y, e, mu, nl, nr)
    # local polynomial of degree Ms+? : v_*(xi)-nu-mu*(cf(0)+cf'(0) xi)
    h=mpf(10)**-25
    c0=cf(P,P['xs'],Y,e,mu,nl,nr); c1=(cf(P,P['xs']+h,Y,e,mu,nl,nr)-cf(P,P['xs']-h,Y,e,mu,nl,nr))/(2*h)
    deg=Ms+6
    co=[tc[j] for j in range(deg+1)]; co[0]=-nu-mu*c0; co[1]=co[1]-mu*c1
    rts=m.polyroots(co[::-1],maxsteps=2000,extraprec=600)
    rts=sorted(rts,key=abs)[:Ms]
    out=[]
    for z in rts:
        try:
            x=z
            for _ in range(60):
                hh=mpf(10)**-40*max(abs(x),mpf(10)**-30)
                d=(Phi(x+hh)-Phi(x-hh))/(2*hh)
                if d==0: break
                dx=Phi(x)/d; x=x-dx
                if abs(dx)<mpf(10)**-60*max(abs(x),mpf(10)**-40): break
            out.append(x)
        except ZeroDivisionError: pass
    return out
if __name__=='__main__':
    names=list(POT)
    for nm in names:
        P,Ms=POT[nm]; tc=taylor_v(P,Ms+8); a_=tc[Ms]; cs=P['cs']; tc[0]=mpf(0)
        for nl,nr,io in [(4,5,(1,1)),(1,5,(1,0)),(4,1,(0,1))]:
            res={}
            for trial in range(6):
                while True:
                    Y=mpf(random.random())
                    ds=[abs(P['v'](site(P,P['xs'],Y,j))-P['es']) for j in list(range(-nl,0))+list(range(1,nr+1))]
                    if min(ds)>0.02: break
                for ex in (0.6,1,1.5,2,2.5,3):
                    sg=random.choice([-1,1])*mpf(random.uniform(0.5,2))
                    for lam in (mpf(10)**3,mpf(10)**5,mpf(10)**7):
                        mu=lam**-2; nu=-mu*cs+sg*lam**(-mpf(ex)); e=P['es']+nu
                        Psi=PsiF2(P,io,Y)
                        for xi in roots_near(P,Ms,Y,nu,mu,nl,nr,tc):
                            X=P['xs']+xi
                            lhs=lam**2*(P['v'](X)-e); ex_=cf(P,X,Y,e,mu,nl,nr)
                            assert abs(lhs-ex_)<mpf(10)**-20*(1+abs(ex_)), (nm,lhs,ex_)
                            R=Riota(P,xi,nu,mu,Y,io)
                            err=(lhs-R)*lam**4
                            p=[P['v'](site(P,X,Y,j))-e for j in (1,2,3)] if io[0] else None
                            q=[P['v'](site(P,X,Y,-j))-e for j in (1,2,3)] if io[1] else None
                            pred=(1/(p[0]**2*p[1]**2*p[2]) if p else 0)+(1/(q[0]**2*q[1]**2*q[2]) if q else 0)
                            A=max(abs(xi),abs(nu),mu)
                            W,N=WN(P,xi,nu,mu,Y,io)
                            l=(lhs-cs)/A
                            f13=abs(l-(N-cs*W)/(A*W))*A*lam**4
                            th=(xi/A,nu/A,mu/A)
                            tau=lam**2*a_*A**(Ms-1); t0=-(lam**2*nu+cs)/A
                            f18=abs(Psi[0]*(tau*th[0]**Ms+t0)-th[0]*Psi[1]-th[1]*Psi[2]-th[2]*Psi[3])/(A*(1+abs(tau)+abs(l))+lam**-2)
                            k=(int(m.log10(lam)+0.5))
                            o=res.setdefault(k,[mpf(0),mpf(0),mpf(0),0])
                            o[0]=max(o[0],abs(err/pred-1)); o[1]=max(o[1],f13); o[2]=max(o[2],f18); o[3]+=1
            print(nm,io,' | '.join('lam=1e%d: |ratio(F.11)-1| %s, (F.13) %s, (F.18) %s, n=%d'%(k,m.nstr(o[0],3),m.nstr(o[1],4),m.nstr(o[2],4),o[3]) for k,o in sorted(res.items())))
            sys.stdout.flush()
