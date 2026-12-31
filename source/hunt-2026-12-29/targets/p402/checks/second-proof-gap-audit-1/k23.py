# numerical check (mpmath) of the identity behind my second derivation of Lemma 4.2:
#   <c_b>+<M1'(q_b)>+<M2'(p_b)> = -< (q1-q2)(p1-p2)/((q2-p1)(p2-q1)) > + O(sqrt tau)
# whenever M1'(q_{b1'})(y1-y2) and M2'(p_{b1''})(w1-w2) are real up to O(sqrt tau)
from mpmath import mp, mpf, mpc, arg, pi, conj, exp
import random
mp.dps=40
random.seed(5)
def rc(R=2): return mpc(random.uniform(-R,R),random.uniform(-R,R))
def ang(w):
    a=arg(w)% pi
    return a
def dist0(a):
    a=a%pi
    return min(a,pi-a)
for tau in [mpf(10)**(-k) for k in (4,8,12,16)]:
    worst=mpf(0); worst2=mpf(0)
    for t in range(200):
        s=mp.sqrt(tau)
        p1,p2,q1,q2=[rc() for _ in range(4)]
        if min(abs(p1-p2),abs(q1-q2),abs(p1-q1),abs(p1-q2),abs(p2-q1),abs(p2-q2))<0.3: continue
        # letters: b1' (p=p1), b2' (p=p2) ; b1'' (q=q1), b2'' (q=q2)
        Q1p,Q2p=rc(),rc(); P1pp,P2pp=rc(),rc()
        c1p,c2p,c1s,c2s=[s*exp(1j*random.uniform(0,6.28)) for _ in range(4)]
        # y_j=b1'(q_j)
        y=lambda qj: Q1p-c1p/(qj-p1)
        # w_i=b1''^{-1}(p_i)
        w=lambda pi_: P1pp-c1s/(pi_-q1)
        y1,y2=y(q1),y(q2); w1,w2=w(p1),w(p2)
        # directions of M1' at q_b, M2' at p_b : choose them such that M1'(y1-y2), M2'(w1-w2) real
        th1=-ang(y1-y2); th2=-ang(w1-w2)
        cb=c1p*c1s/(q1-p1)**2
        beta=ang(cb)+th1+th2
        CR=(q1-q2)*(p1-p2)/((q2-p1)*(p2-q1))
        worst=max(worst,dist0(beta+ang(CR)))
    print('tau=',mp.nstr(tau,3),' max | beta + <CR> | =',mp.nstr(worst,5),' sqrt tau=',mp.nstr(mp.sqrt(tau),3))
