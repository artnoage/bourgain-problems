# Lemma 5 / (P1): exact sublevel measure by root finding in high precision (uniform law and Cantor law through the Cantor function)
# worst case choices: c_j such that sum c_j/(tau_j-v)^2 vanishes to order q-1 at a point of the support
from mpmath import mp, mpf, matrix, lu_solve, polyroots, log, floor
import random, math
mp.dps=120
def cantor_F(x,depth=200):
    # distribution function of the uniform measure on the Cantor set in [0,1]
    if x<=0: return mpf(0)
    if x>=1: return mpf(1)
    r=mpf(0); w=mpf(1)/2
    for _ in range(depth):
        x*=3; d=int(floor(x)); x-=d
        if d==1: return r+w
        if d==2: r+=w
        w/=2
    return r
def polymul(a,b):
    r=[mpf(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def level(q,tau,v0,s,law,B):
    # c with vanishing derivatives of order 0..q-2 at v0, max|c|=1
    A=matrix(q,q); b=matrix(q,1); b[q-1]=1
    for k in range(q-1):
        for j in range(q): A[k,j]=(k+1)/(tau[j]-v0)**(k+2)
    for j in range(q): A[q-1,j]=1 if j==0 else 0
    c=lu_solve(A,b); mx=max(abs(x) for x in c); c=[x/mx for x in c]
    # P(v)-+ s*prod(tau-v)^2 = 0
    full=[mpf(1)]
    for t in tau: full=polymul(full,polymul([mpf(-1),t],[mpf(-1),t]))
    P=[mpf(0)]*(2*q-1)
    for j in range(q):
        p=[c[j]]
        for i in range(q):
            if i!=j: p=polymul(p,polymul([mpf(-1),tau[i]],[mpf(-1),tau[i]]))
        P=[a+b for a,b in zip(P,p)]
    P=[mpf(0),mpf(0)]+P; pts=[-mpf(B),mpf(B)]
    for sg in (1,-1):
        co=[a-sg*s*b for a,b in zip(P,full)]
        for z in polyroots(co,maxsteps=2000,extraprec=2000):
            if abs(z.imag)<mpf(10)**(-60) and abs(z.real)<B: pts.append(z.real)
    pts.sort(); meas=mpf(0); F=(lambda x:(x+B)/(2*B)) if law=='uniform' else (lambda x:cantor_F((x+B)/(2*B)))
    f=lambda v:sum(c[j]/(tau[j]-v)**2 for j in range(q))
    for a,b in zip(pts,pts[1:]):
        if b-a>mpf(10)**(-100) and abs(f((a+b)/2))<=s: meas+=F(b)-F(a)
    return meas,c
random.seed(3); B=2
for law in ('uniform','cantor'):
    al=mpf(1) if law=='uniform' else log(2)/log(3); C1=mpf(1)/(2*B) if law=='uniform' else 2/mpf(2*B)**al
    for q in (2,3,4,5):
        tau=sorted([mpf(random.uniform(-2*B,2*B)) for _ in range(q)])
        while min(b-a for a,b in zip(tau,tau[1:]))<0.3: tau=sorted([mpf(random.uniform(-2*B,2*B)) for _ in range(q)])
        sig=min(b-a for a,b in zip(tau,tau[1:])); v0=mpf(-B) if law=='cantor' else mpf(random.uniform(-1.5,1.5))
        while min(abs(v0-t) for t in tau)<0.1: v0=(mpf(-B) if law=='cantor' else mpf(random.uniform(-1.5,1.5))); tau=[t+mpf('0.05') for t in tau]
        K=2*B+1+B; row=[]
        for e in (10,20,40):
            s=mpf(10)**(-e); m_,c=level(q,tau,v0,s,law,B)
            bd=(2*q-2)*C1*(12*K)**al*(s*(2*K)**(2*q)/sig**(2*q-2))**(al/(2*q-2)); row.append((float(m_),float(bd)))
        sl=-math.log10(row[2][0]/row[1][0])/20
        print('%-7s q=%d  s=1e-10,1e-20,1e-40: measure %s | bound %s | observed exponent %.3f, alpha/(q-1)=%.3f, exponent in the lemma alpha/(2q-2)=%.3f  %s'%(law,q,' '.join('%.1e'%a for a,b in row),' '.join('%.1e'%b for a,b in row),sl,float(al)/(q-1),float(al)/(2*q-2),'ok' if all(a<=b for a,b in row) else 'VIOLATED'))
