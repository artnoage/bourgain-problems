"""critical levels: all roots w=z^2 of the discriminant of the quartic; Newton for single critical points"""
import mpmath as mp, itertools, numpy as np
from nf import *
E1=[1,-1,0,0]; E2=[0,0,1,-1]
def terms(C):
    out=[]
    for r in range(5):
        for S in itertools.combinations(range(4),r):
            m=mp.mpf(1) if r==0 else mp.det(mp.matrix([[C[i,j] for j in S] for i in S]))
            out.append(((-1)**r*m,sum(E1[i] for i in S),sum(E2[i] for i in S),r))
    return out
def P(tm,k1,k2,s,d=(0,0,0)):
    return mp.fsum(c*(1j*a)**d[0]*(1j*b)**d[1]*(1j*r)**d[2]*mp.expj(a*k1+b*k2+r*s) for c,a,b,r in tm)
def newton(tm,x,it=60,tol=None):
    x=mp.matrix(x); tol=tol or mp.mpf(10)**(-mp.mp.dps+8)
    I=[(0,0,0),(1,0,0),(0,1,0)]
    for _ in range(it):
        F=mp.matrix([P(tm,x[0],x[1],x[2],d) for d in I])
        J=mp.matrix(3,3)
        for i,d in enumerate(I):
            for j in range(3):
                e=list(d); e[j]+=1; J[i,j]=P(tm,x[0],x[1],x[2],tuple(e))
        dx=mp.lu_solve(J,-F); x+=dx
        if mp.norm(dx)<tol: return x
    return None
def alllevels(C):
    """roots w of disc (numpy, double precision via mp interpolation)"""
    tm=terms(C)
    def quart(z):
        # p = alpha Y + beta + gamma/Y, X^2(beta^2-4 alpha gamma)
        al={};be={};ga={}
        for c,a,b,r in tm:
            D=al if b==1 else ga if b==-1 else be; D[a]=D.get(a,0)+c*z**r
        q=[mp.mpc(0)]*5
        for a,u in be.items():
            for b,v in be.items(): q[a+b+2]+=u*v
        for a,u in al.items():
            for b,v in ga.items(): q[a+b+2]-=4*u*v
        return q
    def disc(z):
        e,d,c,b,a=quart(z)
        I=12*a*e-3*b*d+c*c; J=72*a*c*e+9*b*c*d-27*a*d*d-27*e*b*b-2*c**3
        return (4*I**3-J*J)/27
    n=64; zs=[mp.expjpi(mp.mpf(2*l)/n)*1 for l in range(n)]; v=[disc(z) for z in zs]
    co=[mp.fsum(v[l]*mp.expjpi(-mp.mpf(2*l*j)/n) for l in range(n))/n for j in range(n)]
    c=[co[2*j] for j in range(25)]        # in w ; disc has degree 24 in w
    while abs(c[-1])<1e-25: c.pop()
    lo=0
    while abs(c[lo])<1e-25: lo+=1
    return mp.polyroots(c[lo:][::-1],maxsteps=500,extraprec=400), lo, len(c)-1
if __name__=="__main__":
    mp.mp.dps=50
    import random
    random.seed(11)
    best=[]
    for tr in range(60):
        a=mp.mpf(round(random.uniform(.35,.93),2)); v1=mp.mpf(round(random.uniform(.5,1.6),2)); v2=mp.mpf(round(random.uniform(.5,1.6),2)); tau=mp.mpf(round(random.uniform(.5,1.8),2)); T0=-mp.mpf(round(random.uniform(.3,2),2))
        C=coin(a,Tmat(v1*v1,v1*v2,tau,v2*v2,(0,0),(0,0),T0))
        w,lo,hi=alllevels(C); lv=sorted([(abs(mp.log(x)/(2j)),x) for x in w],key=lambda q:q[0])
        best.append((lv[3][0],a,v1,v2,tau,T0,lo,hi,len(w)))
    best.sort(key=lambda q:-q[0])
    for b in best[:6]: print([mp.nstr(x,6) for x in b])
