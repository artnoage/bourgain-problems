# Lemma D.1 (a)-(d): high precision test for several functions L (evidence only)
from mpmath import mp, mpf, log, exp, floor, ceil, findroot, power, inf
mp.dps=420
M0=mpf(10)**15; q=mpf(10)**8; mu=mpf(1)/1000; gam=mpf(1)/25
L2=log(2)
class Lin:
    def __init__(s,M): s.M=mpf(M); s.C=s.M; s.al=mpf(0); s.name=f'Mt, M={mp.nstr(s.M,4)}'
    def L(s,t): return s.M*t
    def inv(s,y): return y/s.M
class Pow:
    def __init__(s,al,c=1): s.al=mpf(al); s.C=c*M0; s.c=mpf(c); s.name=f'L\'={c}M0(1+t)^{al}'
    def L(s,t): return s.C*((1+t)**(1+s.al)-1)/(1+s.al)
    def inv(s,y): return ((1+s.al)*y/s.C+1)**(1/(1+s.al))-1
class Jump:   # slope M0 up to t0, afterwards slope = C*(1+t0)^al, constant until t1, then C(1+t)^al
    def __init__(s,al,c,t0,t1):
        s.al=mpf(al); s.C=c*M0; s.t0=mpf(t0); s.t1=mpf(t1); s.name=f'jump at t0={mp.nstr(s.t0,3)}, const to {mp.nstr(s.t1,3)}, then {c}M0(1+t)^{al}'
        s.s1=s.C*(1+s.t0)**s.al; s.L0=M0*s.t0; s.L1=s.L0+s.s1*(s.t1-s.t0)
    def L(s,t):
        if t<=s.t0: return M0*t
        if t<=s.t1: return s.L0+s.s1*(t-s.t0)
        return s.L1+s.C*((1+t)**(1+s.al)-(1+s.t1)**(1+s.al))/(1+s.al)
    def inv(s,y):
        if y<=s.L0: return y/M0
        if y<=s.L1: return s.t0+(y-s.L0)/s.s1
        return ((y-s.L1)*(1+s.al)/s.C+(1+s.t1)**(1+s.al))**(1/(1+s.al))-1
def test(F,m0,frac=mpf('0.5'),nmax=4000):
    # A between 2^{-.99m0-3} and 2^{-.99m0-2}
    m0=mpf(floor(m0)); lA=-(mpf(99)/100*m0+3)+frac      # log2 A
    G=lambda x: F.inv(x*L2)/L2
    m=m0; res=dict(a1=inf,a2=inf,a3=inf,b1=inf,b2=inf,c=inf,d=inf); ncase=0
    for n in range(nmax):
        m1=ceil((1+mu)*m)
        lK=G(m1)/2
        # log2 w_n : smallest j with abar_j<2^{-0.99m}:  abar_j>=2^{-y}A iff j<=2^{Gamma(y)}, y=0.99m+log2A
        y=mpf(99)/100*m+lA
        def lw(y):
            if y<0: return mpf(0)
            g=G(y)
            # j = floor(2^g)+1
            if g<400: return log(floor(mpf(2)**g)+1)/L2
            return g
        w=lw(y); wp=lw(y+mpf(5)/1000*m)
        res['a1']=min(res['a1'], m/(2*M0)-G(m)/2 + mpf(10)**(-300))
        res['a2']=min(res['a2'], lK-(log(m1)/L2+n+7))
        Mn=F.C*(1+3*m/q*L2)**F.al
        res['a3']=min(res['a3'], (mpf(10)**(-6)*m-Mn*(log(Mn)/L2+n+7))/m)
        res['b1']=min(res['b1'], (m0+4)/M0-(lK-w))
        res['b2']=min(res['b2'], -(gam/2)*lA-(lK-w))   # A^gam K/w<=A^{gam/2}
        if w<5+lK: res['c']=min(res['c'], -(gam/2)*lA-lK); ncase+=1
        if y>=0: res['d']=min(res['d'], wp-w-2)
        m=m1
    print(f"{F.name:62s} m0=1e{int(mp.log10(m0))} (c)-cases {ncase:4d}:", {k:mp.nstr(v,4) for k,v in res.items()})
for fr in ('0','1'):
    test(Lin(M0),mpf(10)**31,mpf(fr)); test(Lin(M0*10**5),mpf(10)**42,mpf(fr))
    test(Pow('0.5'),mpf(10)**60,mpf(fr)); test(Pow('0.9'),mpf(10)**220,mpf(fr))
    test(Pow('0.9',100),mpf(10)**240,mpf(fr))
    m0=mpf(10)**240
    for t0f in ('0.0001','0.5','0.9','1.0','1.5','3'):
        t0=mpf(t0f)*mpf('0.01')*m0/M0      # jumps inside the relevant range of t
        test(Jump('0.9',1,t0,t0*2),m0,mpf(fr))
    for t0f in ('1e-40','1e-20','1e-10'):
        t0=mpf(t0f)*m0/M0
        test(Jump('0.9',1,t0,t0*50),m0,mpf(fr))
