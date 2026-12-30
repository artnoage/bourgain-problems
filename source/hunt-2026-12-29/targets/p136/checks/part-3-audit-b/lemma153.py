#!/usr/bin/env python3
"""Audit B: Lemma 15.3.
 Part 1: the numerical constants in the proof, checked with interval arithmetic (mpmath.iv) on a grid of boxes.
 Part 2: exact support function for quadratic H (ball) and for random non quadratic H with Hessian in [1-h,1+h]:
         smallest admissible c_3 / C_3 found by random search.
 Part 3: elementary inequalities of 15.8: 1-cos t >= 0.4 t^2 on |t|<=1, 1-|sin t|/t >= 0.15 min(1,t^2), (15.38)."""
import numpy as np
from mpmath import iv, mpf
iv.dps=30
def boxes(a,b,n):
    a=mpf(a); b=mpf(b)
    for i in range(n): yield iv.mpf([a+(b-a)*i/n, a+(b-a)*(i+1)/n])
ok=True
# Part 1 ------------------------------------------------------------
# (i)  M/20*q - 0.0051 q >= 0.019 q for M>=0.499
ok&= (iv.mpf('0.499')/20-iv.mpf('0.0051')).a>=mpf('0.019')
# (ii) (M+0.102)<=0.61, M-0.102>=0.39 for M in [0.499,0.501]
ok&= (iv.mpf('0.501')+iv.mpf('0.102')).b<=mpf('0.61') and (iv.mpf('0.499')-iv.mpf('0.102')).a>=mpf('0.39')
# (iii) 1<=q<=2: 0.05 q-(0.002+0.032 q)(q-1) >= 0.01 q ;  (0.001+0.019q)/0.61 <= 0.002+0.032q
for q in boxes(1,2,2000):
    ok&= (iv.mpf('0.05')*q-(iv.mpf('0.002')+iv.mpf('0.032')*q)*(q-1)-iv.mpf('0.01')*q).a>=0
    ok&= (iv.mpf('0.002')+iv.mpf('0.032')*q-(iv.mpf('0.001')+iv.mpf('0.019')*q)/iv.mpf('0.61')).a>=0
print("Lemma 15.3(a): constants verified with intervals:",ok)
# (iv) (b): cos(phi)/M*0.48 >= 0.4 for cos>=1/2, M<=0.501
print("Lemma 15.3(b): 0.5*0.48/0.501 =",0.5*0.48/0.501,">= 0.4")
# Part 3 ------------------------------------------------------------
ok2=True
for t in boxes('0.5','1',4000): ok2&=(1-iv.cos(t)-iv.mpf('0.4')*t**2).a>=0
ok2&=(iv.mpf('0.5')-iv.mpf('0.25')/24).a>=mpf('0.4')           # t<=1/2: (1-cos t)/t^2>=1/2-t^2/24
# near 0: 1-cos t >= t^2/2-t^4/24 >= 0.4 t^2 for t^2<=2.4
for t in boxes('0.5','1',4000): ok2&=(1-iv.sin(t)/t-iv.mpf('0.15')*t**2).a>=0
ok2&=(iv.mpf(1)/6-iv.mpf('0.25')/120).a>=mpf('0.15')         # t<=1/2: (1-sin t/t)/t^2>=1/6-t^2/120
for t in boxes(1,mpf('3.2'),4000): ok2&=(1-iv.sin(t)/t-iv.mpf('0.15')).a>=0          # t>3.2: 1-1/3.2>0.15
print("elementary inequalities (1-cos t>=0.4t^2, 1-|sin t|/t>=0.15 min(1,t^2)):",ok2)
# (15.38) scaled: (1/L)int_0^L(1-cos(b+s b'))ds with u=b'L ; closed form 1-(sin(b+u)-sin b)/u
mn=9
for b in np.linspace(1e-3,0.25,200):
    u=np.concatenate([np.linspace(-3*b,3*b,2001),np.linspace(-40,40,8001)]); u=u[np.abs(u)>1e-9]
    f=1-(np.sin(b+u)-np.sin(b))/u
    mn=min(mn,(f/b**2).min())
print("(15.38): min of mean/b^2 over |b|<=1/4 and all speeds =",mn,"(claimed >= 0.009)")
# Part 2 ------------------------------------------------------------
rng=np.random.default_rng(5)
def Lsupport(H,dH,phat,v,E,it=60):
    """max p.v on {H<=E}: Newton-like iteration for convex H close to |p|^2/2 (projected fixed point)."""
    # maximize p.v s.t. H(p)=E : grad H = t v.  Solve by fixed point p = t v - (grad H(p)-p)
    p=phat.copy(); t=1.0
    for _ in range(it):
        c=dH(p)-p            # small
        # p=t v-c, with H(p)=E: scalar equation in t
        lo,hi=0.0,2.0
        for _ in range(70):
            mid=.5*(lo+hi)
            if H(mid*v-c)<E: lo=mid
            else: hi=mid
        pn=lo*v-c
        if np.abs(pn-p).max()<1e-15: p=pn; break
        p=pn
    return p@v,p
worst_a=1e9; worst_b=0; worst_bias=0
for trial in range(3000):
    d=6; h=10**rng.uniform(-6,-3)                 # Hessian perturbation
    A=rng.normal(size=(d,d)); A=(A+A.T)/2; A/=np.abs(np.linalg.eigvalsh(A)).max()
    kk=rng.normal(size=d); kk/=np.linalg.norm(kk); ph0=rng.uniform(0,6.28)
    vi=rng.normal(size=d); vi/=np.linalg.norm(vi)
    M=0.5; e=10**rng.uniform(-9,-4); r=rng.normal(size=d); r*=np.sqrt(e)*rng.uniform(0,1)/np.linalg.norm(r)
    G=rng.choice([-1,1])*10**rng.uniform(-9,-3)
    phat=M*vi+r*0
    # H(p)=E-G+(M vi+r).(p-phat)+|p-phat|^2/2+h*[quadratic+ cos term with zero value/gradient at phat]
    E=.125
    def H(p):
        q=p-phat; s=kk@q
        return E-G+(M*vi+r)@q+.5*q@q+h*(.25*q@A@q+.5*(np.cos(ph0+s)-np.cos(ph0)+np.sin(ph0)*s))
    def dH(p):
        q=p-phat; s=kk@q
        return M*vi+r+q+h*(.5*A@q+.5*(-np.sin(ph0+s)+np.sin(ph0))*kk)
    # direction with prescribed angle
    phi=rng.choice([rng.uniform(0,np.pi),10**rng.uniform(-5,0),10**rng.uniform(-5,0)]); n2=rng.normal(size=d); n2-=n2@vi*vi; n2/=np.linalg.norm(n2)
    v=np.cos(phi)*vi+np.sin(phi)*n2
    L,p=Lsupport(H,dH,phat,v,E)
    exc=L-phat@v; Gp=max(G,0); Gm=max(-G,0)
    # (a) with c3=0.2, C3 to be found: need exc>=c3[(1-cos)+G+]-C3[G- + e]
    q=2*np.sin(phi/2)**2
    if Gm+e>0: worst_bias=max(worst_bias,(0.2*(q+Gp)-exc)/(Gm+e))
    if np.cos(phi)>=.5: worst_b=max(worst_b,exc/(np.sin(phi)**2+Gp+e))
print("Lemma 15.3(a): with c_3=0.2 the needed C_3 is <= %.3f (3000 random cases)"%worst_bias)
print("Lemma 15.3(b): needed C_3 <= %.3f"%worst_b)
