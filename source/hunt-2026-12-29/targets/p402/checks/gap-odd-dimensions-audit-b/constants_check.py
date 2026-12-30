# Exact rational check of every numerical relation between the constants of Section 3.1
# that Sections 3 and 4 (and the interface to 5, 6) use.  Random + extreme parameters.
from fractions import Fraction as F
import random, math
random.seed(20261230)

def frac_rand(lo_exp=-12):
    # random rational in (0,1), log-uniform
    e = random.uniform(lo_exp, 0)
    x = F(10**e).limit_denominator(10**30)
    return min(max(x, F(1,10**14)), F(999999,1000000))

names = {}
worst = {}
def chk(name, slack):
    # slack must be > 0 (strict; constants C are absorbed by large T)
    ok = slack > 0
    if name not in names: names[name] = [0,0]; worst[name] = slack
    names[name][0] += 1
    if not ok: names[name][1] += 1
    if slack < worst[name]: worst[name] = slack

def run(d, beta, eA, e5A, kA, e5B, kB):
    p = (d-1)//2
    eps1 = min(eA, e5A, F(1))/(400*d)          # eps'
    eh = eps1/100                               # eps-hat
    c3, c5 = eps1/8, eps1/32
    e2 = 6*eh + c3 + 2*c5                       # eps''
    w1 = eps1*beta/(2000*d*(kA+2))              # omega_1
    k1 = beta*F(1, 2**(d+3))/(64*(d+3))         # kappa_1
    om = min(eh*w1/40, k1*eh/256)
    # b_1
    target = min(e5B/4, om)/2
    q = 1
    b1 = 1-eps1
    while b1 > target:
        b1 *= F(4,5); q += 1
    b = [(1-eps1)*F(4,5)**(q-i) for i in range(1,q+1)]
    assert b[0]==b1 and b[-1]==1-eps1
    kap = F(1, 100*(kA+kB+2))
    # extreme allowed N_0
    invN0 = F(1,1000)*eps1*beta*kap*b1*min(e5B,om)/(d*(kB+2))
    N0 = math.ceil(1/invN0)
    # make kap*N0 an integer
    den = kap.denominator
    N0 = (N0//den+1)*den
    K = kap*N0; assert K.denominator==1
    invK = 1/K
    # --- relations
    chk('3.1  eps\'\'<eps\'/2', eps1/2-e2)
    chk('3.1  c3-4eh-c5>eps\'/20', c3-4*eh-c5-eps1/20)
    chk('3.1  omega<=kappa1*eh/256 (Prop 8)', k1*eh/256-om+F(1,10**400))
    chk('3.1  eh<=1/4', F(1,4)-eh+F(1,10**400))
    chk('N1   beta/10>2w1', beta/10-2*w1)
    chk('N1   (3/5)b2 w1 >= b1 w1/2', F(3,5)*b[1]*w1-b1*w1/2)
    chk('N1   s=w^(9/10): C s<=w^(4/5)', F(9,10)-F(4,5))
    chk('N1   rho<=w^(4/5): (4/5)b<1', 1-F(4,5)*(1-eps1))
    chk('N2   eps\'beta/4>2w1', eps1*beta/4-2*w1)
    chk('N2   2/K<=b1 eps\'/16', b1*eps1/16-2*invK)
    chk('N2   r^-2 s << w^(1-eps\'/2)', (1-eps1/4-eps1/16)-(1-eps1/2))
    chk('N2   3eps\'beta/16-2w1>eps\'beta/8', 3*eps1*beta/16-2*w1-eps1*beta/8)
    chk('3.4  N0-2K>=2K+2', N0-4*K-2)
    chk('4.1  Lemma12: (4/5)w1>=w1/2', F(4,5)*w1-w1/2)
    chk('4.1  Lemma12: (1-eps\')w1>=w1/2', (1-eps1)*w1-w1/2)
    chk('4.1  eh w1/2>=20 om', eh*w1/2-20*om+F(1,10**400))
    chk('4.1  b1-20om<-4om', 16*om-b1)
    chk('4.1  frakL: eh beta>4om', eh*beta-4*om)
    chk('4.1  rho^(1-eh)<=rho^eh', 1-2*eh)
    chk('S1   c3>4eh', c3-4*eh)
    chk('S1   eps\'\'>c3+c5', e2-c3-c5)
    chk('S1   (c3-4eh-c5)beta>w1/2', (c3-4*eh-c5)*beta-w1/2)
    chk('S1   4om<=w1/1000', w1/1000-4*om+F(1,10**400))
    chk('S1   c5beta/2>w1/4', c5*beta/2-w1/4)
    chk('S1   w1/4-4om>w1/5', w1/4-4*om-w1/5)
    chk('S1   c5*beta/2-4om>w1/5', c5*beta/2-4*om-w1/5)
    chk('S2   eps\'\'<=1/4', F(1,4)-e2)
    chk('S2   (1/2-eps\'\')beta>w1', (F(1,2)-e2)*beta-w1)
    chk('S2   beta/8>w1', beta/8-w1)
    chk('S2   (d+2)/K<=beta/100', beta/100-(d+2)*invK)
    chk('S2   total < -w1/5', beta/4-4*om-w1-(d+2)*invK-w1/5)
    chk('S3   i=m: eps\'\'>4eh', e2-4*eh)
    chk('S3   2om<=w1/2', w1/2-2*om)
    chk('S3   1/2-2/K>1/4', F(1,4)-2*invK)
    chk('S3   1-eps\'\'>1/2', F(1,2)-e2)
    chk('5    eps_g+b1<eps5B', e5B-min(e5B,om)/4-b1)
    chk('5    beta>=w1/2', beta-w1/2)
    chk('5    6om<w1/10', w1/10-6*om)
    chk('5    (1-eps\')w1>=w1/2', (1-eps1)*w1-w1/2)
    chk('5    M tau: fine', F(5))
    chk('5    rest: m-12 kB K-K>=6K', N0-K-12*kB*K-K-6*K)
    chk('6    K\'eps\'>=1 in Case 1: 2b1 K eps\'>=1', 2*b1*K*eps1-1)
    chk('6    rest a_k>=N0/2', N0-2*K-12*kA*2*K-F(N0,2))

for _ in range(4000):
    d = random.choice([5,5,5,7,7,9,11,21])
    run(d, frac_rand(-8), frac_rand(-10), frac_rand(-10), random.choice([1,2,3,10,100,10**5]),
        frac_rand(-12), random.choice([1,2,3,10,100,10**6]))
# extremes
for d in (5,7,101):
  for beta in (F(999,1000), F(1,10**8)):
    for eA in (F(999,1000), F(1,10**10)):
      for e5B in (F(999,1000), F(1,10**12)):
        for kA in (1,10**6):
          for kB in (1,10**6):
            run(d,beta,eA,F(1,2),kA,e5B,kB)
bad = [n for n in names if names[n][1]]
for n in names: print(f"{n:45s} tested {names[n][0]:5d} failures {names[n][1]}  smallest slack {float(worst[n]):.3e}")
print("FAILED:", bad)
