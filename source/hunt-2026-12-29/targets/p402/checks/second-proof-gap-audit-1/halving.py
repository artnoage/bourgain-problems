# Check of the bookkeeping in my Lemma 4.2+ : one halving step on exact data.
# Take b=b'b'' ; suppose  <c_b>+<M1'(q_b)>+<M2'(p_b)>=beta  and q_{b''}, p_{b'} on a circle M^{-1}(R), and
#   beta0 := <c_b'>+<M1'(q_b')>+<M'(p_b')> .  Then  <c_b''>+<M'(q_b'')>+<M2'(p_b'')> = beta-beta0  up to O(sqrt T).
from mpmath import mp, mpf, mpc, arg, pi, exp, sqrt
import random
mp.dps=30; random.seed(2)
def d0(a):
    a=a%pi; return min(a,pi-a)
def cis(x): return exp(1j*x)
for T in [mpf(10)**(-k) for k in (4,8,12)]:
    w=0
    for t in range(300):
        s=sqrt(T)
        # M = Moebius map to the real line: M(w)=A-B/(w-P); circle = M^{-1}(R)
        P=mpc(random.uniform(-1,1),random.uniform(-1,1)); B=random.uniform(.5,2)*cis(random.uniform(0,6.28)); A=mpc(random.uniform(-1,1),random.uniform(-1,1))
        Minv=lambda x: P+B/(A-x)      # M(w)=x
        pb1=Minv(random.uniform(-3,3)); qb2=Minv(random.uniform(-3,3))
        if abs(pb1-qb2)<.2 or abs(pb1-P)<.1 or abs(qb2-P)<.1: continue
        dM=lambda w_: B/(w_-P)**2
        qb1=mpc(random.uniform(-1,1),random.uniform(-1,1)); pb2=mpc(random.uniform(-1,1),random.uniform(-1,1))
        c1=s*random.uniform(.5,2)*cis(random.uniform(0,6.28)); c2=s*random.uniform(.5,2)*cis(random.uniform(0,6.28))
        # arbitrary tame maps M1, M2
        P1=qb1+random.uniform(.5,1)*cis(random.uniform(0,6.28)); B1=cis(random.uniform(0,6.28)); dM1=lambda w_: B1/(w_-P1)**2
        P2=pb2+random.uniform(.5,1)*cis(random.uniform(0,6.28)); B2=cis(random.uniform(0,6.28)); dM2=lambda w_: B2/(w_-P2)**2
        qb=qb1-c1/(qb2-pb1); pb=pb2-c2/(pb1-qb2); cb=c1*c2/(qb2-pb1)**2
        beta=arg(cb)+arg(dM1(qb))+arg(dM2(pb))
        beta0=arg(c1)+arg(dM1(qb1))+arg(dM(pb1))
        other=arg(c2)+arg(dM(qb2))+arg(dM2(pb2))
        w=max(w,d0(other-(beta-beta0))/s)
    print('T=',mp.nstr(T,2),' max | angle(b\'\') - (beta-beta0) | / sqrt T =',mp.nstr(w,5))
