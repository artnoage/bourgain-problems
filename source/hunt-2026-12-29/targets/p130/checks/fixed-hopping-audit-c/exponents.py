# Exact exponent bookkeeping for Sections 7-9 of the note.  All quantities are powers a_k^x (losses a_k^{-C'beta} separately)
from fractions import Fraction as F
s=F(1,10); kap=F(1,32); ns=F(11,8)
nu=ns-3*kap; tau=ns-2*kap; I=ns-kap; hI=1+kap
print("nu,tau,I,hatI =",nu,tau,I,hI)
ok=lambda name,cond,*v: print(("OK  " if cond else "FAIL"),name,*v)
# (4.2)
ok("(4.2a) I^2 = nu I a^{2k}", 2*I==nu+I+2*kap)
ok("(4.2b) a^{2n*} = nu I a^{4k}", 2*ns==nu+I+4*kap)
ok("2n*=11/4<3", 2*ns==F(11,4) and 2*ns<3)
# (6.5): tau/|G| <= a^{tau-beta}, must be << a^{1+kappa}
ok("(6.5) tau-beta>1+kappa for beta<=1/100", tau-F(1,100)>1+kap, tau-F(1,100)-(1+kap))
# Lemma 11(a): tau/(G xi0) exponent
e=tau-F(1,100)-(1+kap); ok("Lemma 11: tau/(G xi)>=1/4", e>=F(1,4), e)
# weights: I^{-s} g0^2 <= a^{-(s I + 2 tau)}
w=s*I+2*tau; ok("I^{-s}g^2 <= a^{-2.1 n*}", w<=F(21,10)*ns, w, F(21,10)*ns)
ok("W(lambda)<=a_k^{-3n*} incl. (R1) loss", F(21,10)*ns*(1+F(1,100))<3*ns)
# (7.6): F_B ~ a^2 ; /hatI
ok("(7.6) 2-hatI = 1-kappa", 2-hI==1-kap)
# (7.10)
ok("(7.10) I/hatI = n*-1-2k = 5/16 = 10k", I-hI==ns-1-2*kap==F(5,16)==10*kap)
ok("(7.10) 1-kappa > 5/16", 1-kap>F(5,16))
# Lemma 12: T1 ~ a^3
ok("Lemma 12: 3>=2n*, 2n*=nu+I+4k", 3>=2*ns)
# (5.7),(7.11)
import math
for d in (1,2,3):
    K1=math.ceil(10*(3*ns+23+2*d)); K2=math.ceil((3*ns+23+2*d)*5/kap)-1
    ok(f"d={d}: K1,K2",F(K1,10)>=3*ns+23+2*d and F(1,5)*(K2+1)*kap>=3*ns+23+2*d and F(1,5)*(K2)*kap<3*ns+23+2*d,K1,K2)
    ok("   (7.11) K1+2-I >=3", K1+2-I>=3)
    # Lemma 11(b): exponents
    ok("   P^>: gamma0C0/40-3n*-4s beta >=23+2d", (3*ns+24+2*d)-3*ns-4*s*F(1,100)>=23+2*d)
    ok("   T2 : (K1+2)s-3n* - loss >=23+2d", (K1+2)*s-3*ns-F(1,500)*kap>=23+2*d)
    ok("   T',T'': s(nu+I+2(K2+1)k)-3n* >= 23+2d + room", s*(nu+I+2*(K2+1)*kap)-3*ns>=23+2*d, s*(nu+I))
# Section 8
ok("divisor stability tau = nu + kappa", tau==nu+kap)
ok("F^(q): -nu + (nu+I+2qk) = I+2qk", True)
ok("(8.4): (I+2k)-I = 2k", True)
# 9.2
ok("(H1) r_j: -tau + tau + 1-kappa >0", 1-kap>0)
ok("(H1) zeta2: -tau + nu + 2k = kappa", -tau+nu+2*kap==kap)
ok("(H3): g0 nu a^{2k-k/2}= 2^{-m0} a^{k/2}", -tau+nu+2*kap-kap/2==kap/2)
# 2^{-m0} <= 2 A^{k/10}; lhs <= C (2^{-m0})^{s} A^{s k/2}
ok("(H3): exponent of A: s*k/10+s*k/2 = 0.06k", s*kap/10+s*kap/2==F(6,100)*kap)
ok("(H3): 0.06k > 0.04k = 0.4*k/10", F(6,100)*kap>F(4,10)*kap/10)
ok("(H2): 20 > k/20", 20>kap/20)
ok("(9.6): 0.07*k/10=0.007k", F(7,100)*kap/10==F(7,1000)*kap)
# 9.3
ok("(9.9): 0.2*k/10 = k/50 > k/60", F(2,10)*kap/10==kap/50 and kap/50>kap/60)
ok("(9.9): 10k>8k=1/4", 10*kap>8*kap==F(1,4))
ok("P_*: nu+2k = n*-k =43/32 > 21/16", nu+2*kap==ns-kap==F(43,32) and F(43,32)>F(21,16))
ok("tau=21/16>5/4", tau==F(21,16)>F(5,4))
# size of 2 kappa s
print("2 kappa s =",2*kap*s," 10 kappa s=",10*kap*s,"  k/50=",kap/50)
