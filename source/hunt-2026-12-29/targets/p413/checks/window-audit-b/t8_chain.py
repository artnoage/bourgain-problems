# Lemma 27.5 and Lemma 27.7(3): build u_y from the cocycle as in the text, apply the chain operator, look at the residual.
import numpy as np
from mpmath import mp, mpf, matrix, cos, sin, pi, sqrt
mp.dps=60
rng=np.random.default_rng(5)
def test(fm,f0,fp,s,etap,om,t,K,y):
    v=lambda x: (cos(2*pi*x)+mpf('0.2')*sin(6*pi*x))/mpf('1.2'); dv=lambda x: (-2*pi*sin(2*pi*x)+mpf('0.2')*6*pi*cos(6*pi*x))/mpf('1.2')
    q=fp+fm-2*f0; x=lambda n: t+n*om
    dp=lambda n: v(x(n)+om)-v(x(n))+fp-f0; dm=lambda n: v(x(n))-v(x(n)+om)+fm-f0; p=lambda n: dp(n)*dm(n)/q; sl=lambda n: s+etap*dv(x(n))
    A=lambda n: matrix([[1+sl(n)*p(n),p(n)],[sl(n),1]]); Ai=lambda n: matrix([[1,-p(n)],[-sl(n),1+sl(n)*p(n)]])
    F={('d',0):0,('p',0):0,('q',0):0}; F[(y,0)]=1; Fd=lambda n: F.get(('d',n),0); Fp=lambda n: F.get(('p',n),0); Fq=lambda n: F.get(('q',n),0)
    F1=lambda n: (-1)**n*Fd(n); F2=lambda n: -(-1)**n*(dm(n)*Fp(n)+dp(n)*Fq(n))/q
    Z=matrix([p(0)*F1(0)+F2(0),F1(0)])
    P=mp.eye(2)
    for n in range(1,K+1): P=A(n)*P
    Rm=mp.eye(2)
    for n in range(-K+1,1): Rm=A(n)*Rm
    U,S,V=mp.svd_r(P); ep=matrix([V[1,0],V[1,1]])            # |P e+| = 1/|P|
    U2,S2,V2=mp.svd_r(Rm); em=matrix([U2[0,0],U2[1,0]])      # R e/|R|
    M=matrix([[ep[0],-em[0]],[ep[1],-em[1]]]); al=mp.lu_solve(M,Z)
    X={}; X[1]=al[0]*ep
    for n in range(1,K+1): X[n+1]=A(n)*X[n]
    X[0]=Ai(0)*(al[1]*em)
    for n in range(-1,-K,-1): X[n]=Ai(n)*X[n+1]
    a={n:X[n][0] for n in X}; J={n-1:X[n][1] for n in X}
    ga=lambda n: a.get(n,mpf(0)); gJ=lambda n: J.get(n,mpf(0))
    u={}
    for n in range(-K-3,K+5):
        u[('d',n)]=(-1)**n*ga(n); u[('p',n)]=((-1)**n*dm(n)*gJ(n)+Fp(n)-Fq(n))/q; u[('q',n)]=((-1)**n*dp(n)*gJ(n)-Fp(n)+Fq(n))/q
    res={}
    for n in range(-K-2,K+4):
        res[('d',n)]=-sl(n)*u[('d',n)]+u[('p',n)]+u[('q',n)]+u[('p',n-1)]+u[('q',n-1)]-Fd(n)
        res[('p',n)]=dp(n)*u[('p',n)]+u[('d',n)]+u[('d',n+1)]-Fp(n)
        res[('q',n)]=dm(n)*u[('q',n)]+u[('d',n)]+u[('d',n+1)]-Fq(n)
    supp=sorted(k[1] for k in res if abs(res[k])>mpf(10)**(-45)); usup=sorted(k[1] for k in u if abs(u[k])>mpf(10)**(-45))
    l1=sum(abs(r) for r in res.values()); L=(mp.log(S[0])+mp.log(S2[0]))/2/K
    sinth=abs(ep[0]*em[1]-ep[1]*em[0]); nP=mp.norm(P*Rm,2) if False else mp.svd_r(P*Rm)[1][0]
    print("y=%s K=%d s=%.2f eta'=%.2f: log|A_K|/K ~ %.3f, residual l1 %.2e = exp(-%.3f K), residual indices {%d..%d} (n0-K=%d, n0+K+1=%d), supp u in [%d,%d], (27.18): |sin|=%.2e >= %.2e %s"%(y,K,s,etap,L,l1,-mp.log(l1)/K,supp[0],supp[-1],-K,K+1,usup[0],usup[-1],sinth,nP/(2*S[0]*S2[0]),bool(sinth>=nP/(2*S[0]*S2[0]))), sorted(set(supp)))
om=(sqrt(5)-1)/2
for y in 'dpq':
    test(mpf('0.4'),mpf('0.9'),mpf('-0.3'),mpf('3.0'),mpf('0'),om,mpf('0.2371'),30,y)     # d_+- have zeros here: |f1-f0|=1.2<2 sin(pi om)
    test(mpf('0.4'),mpf('0.9'),mpf('0.8'),mpf('-2.0'),mpf('1.5'),om,mpf('0.7113'),40,y)
