"""T3. Exact arithmetic for all exponent inequalities, written from my own derivation (not from check3).
Extreme and random parameter values. eps0 stands for 'lambda large' losses (positive slack is required where a factor C or log lambda is absorbed)."""
from fractions import Fraction as Fr
import random, itertools, math
random.seed(77)
def ceil(fr): return -((-fr.numerator)//fr.denominator)
bad={}; minslack={}
def chk(name, slack, strict=True):
    ok = slack>0 if strict else slack>=0
    if not ok: bad[name]=bad.get(name,0)+1
    minslack[name]=min(minslack.get(name,Fr(10**9)),slack)
def run(M,Ms,d,L,r0,r1,r2):
    c12=Fr(1,2*M); c11=c12/(4*L); c10=c11/(4*L); c9=c10/(4*L)
    J=ceil(10*M/c9); d3=d*(J+1); m=4*d3+3; MR=2*M*M*m
    c0=min(Fr(1,20*M),Fr(1,16*M),min(Fr(1,2),Fr(1,8*M),c9/(100*M*d3))/(20*M*M),
           Fr(999,1000)*Fr(1,64*M*M*r0), c9/(80*M*M*r1), c9/(40*M*r2))
    c2=20*M*M*c0
    # --- 7.3 with the new constants
    chk('7.3 circle: 4c0>3c0', c0)
    chk('7.3 |x-x0|+b|y-y0|<lam^-2c0: 3c0>2c0,5Mc0>2c0', min(c0,5*M*c0-2*c0))
    chk('7.3 lam^{-4Mc0} beats lam^{-5Mc0}', M*c0)
    chk('7.3 5Mc0<=1/4', Fr(1,4)-5*M*c0, False)
    chk('7.3 |I0|: 5Mc0+c0<7Mc0', 7*M*c0-(5*M*c0+c0))
    chk('7.3 M_R/n>=m (n<=2M^2)', Fr(MR,2*M*M)-m, False)
    # --- 7.4
    chk('7.4 |X|: c2/M>7Mc0', c2/M-7*M*c0)
    chk('7.4 (3C_R/lam)^{1/M} << lam^{-c2/M}', 1-c2)
    # --- 7.5
    chk('7.5 Neumann: 1-c2>0', 1-c2)
    chk('(7.5): 2-c2>1', 1-c2)
    chk('7.5 replace X by zeta: 1/M-2c2 >= 1/(2M) (needs c2<=1/(4M))', Fr(1,2*M)-2*c2, False)
    chk('7.5 1/M>c2', Fr(1,M)-c2)
    chk('(7.7): |I0|/(4M^2) >= lam^{-8Mc0}', M*c0)
    # --- Step 1 (7.6 with new J,d3,m)
    chk('S1 Taylor remainder <= lam^{-1}', Fr(J+1,M)-2-1, False)
    chk('S1 dim count', Fr((d3+1)**2-(d*(d3*(1+J)+1))))
    chk('S1 identity: m-1-2d3 >= 1', Fr(m-1-2*d3-1), True)
    chk('S1 replacement: c2 d3 <= 1/(4M)', Fr(1,4*M)-c2*d3, False)
    chk('S1 end: 8Mc0 < 1/(4Mr0)', Fr(1,4*M*r0)-8*M*c0)
    # --- Step 2
    chk('S2 W: 2-2c2>0', 2-2*c2)
    chk('S2 1/2 lam^{-c2}>lam^{-2+c2}', 2-2*c2)
    chk('S2 error 2-5c2>0', 2-5*c2)
    chk('S2 (F.12)', M*c0)
    # --- Step 3
    chk('S3 distance: (c9-4c2)/Ms > c9/(2M)', (c9-4*c2)/Ms-c9/(2*M))
    chk('S3 (F.14)', M*c0)
    chk('S3 W: c9/(2M) > 4c2', c9/(2*M)-4*c2)
    chk('S3 (F.15) error -2+5c2 <= 8c2-c9/(2M)', 8*c2-c9/(2*M)+2-5*c2, False)
    chk('S3 remainder: (J+1)c9/(2M)-4>=1', (J+1)*c9/(2*M)-4-1, False)
    chk('S3 remainder<= main error', 1+8*c2-c9/(2*M), False)
    chk('S3 identity: m-4d3-1>=2', Fr(m-4*d3-1-2), False)
    chk('S3 replacement: (4d3+8)c2 <= c9/(4M)', c9/(4*M)-(4*d3+8)*c2, False)
    chk('S3 2 >= c9/(4M)', 2-c9/(4*M))
    chk('S3 end: 10Mc0 < c9/(4Mr1)', c9/(4*M*r1)-10*M*c0)
    # --- Step 4
    if Ms>=2:
        chk('S4 (F.16)', (2-c9)/(Ms-1)-Fr(1,M))
        chk('S4 (F.17) 4c2<2c9, c9<2c9', min(2*c9-4*c2,c9))
        chk('S4 (F.18) error A lam^{c9}', Fr(1,M)-c9-c12, False)
        chk('S4 (F.18) error A lam^{4c2}', Fr(1,M)-4*c2-c12, False)
        chk('S4 (F.18) error lam^{-2+5c2}', 2-5*c2-c12, False)
        chk('S4 (F.19)', Fr(m-(2*d+1)-1))
        chk('S4 delta>=lam^{-1}', 1-c12, False)
        chk('S4 case1: c12-L(c11+2c9)>=c12/2', c12/2-L*(c11+2*c9), False)
        chk('S4 case1: rho1: c10<=c11', c11-c10, False)
        chk('S4 case2: c11-L(c10+2c9)>=c11/2', c11/2-L*(c10+2*c9), False)
        chk('S4 case2: c11<=c12', c12-c11, False)
        chk('S4 case3: c10-2Lc9>=c10/2', c10/2-2*L*c9, False)
        chk('S4 case3: c10<=c12', c12-c10, False)
        chk('S4 case4: c9<=c10', c10-c9, False)
        chk('S4 end: 9Mc0 < c9/(2r2)', c9/(2*r2)-9*M*c0)
n=0
for M in (1,2,3,5,9):
    for Ms in range(1,M+1):
        for d in (4,16,4*100**2):
            for L in (1,2,37):
                for r in itertools.product((1,3,1000),repeat=3):
                    run(M,Ms,d,L,*r); n+=1
for _ in range(20000):
    M=random.randint(1,12); run(M,random.randint(1,M),4*random.randint(1,200)**2,random.randint(1,60),*(random.randint(1,500) for _ in range(3))); n+=1
print(n,'parameter sets; violated:',bad or 'none')
for k,v in minslack.items(): print('   %-62s min slack %.3e'%(k,float(v)))
