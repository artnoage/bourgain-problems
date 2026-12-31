"""Exact (rational / rigorous comparison) checks of every inequality between exponents in Part B.
All quantities are powers of r=T^{-1/N0}: X = r^{x}; X<=Y  <=>  x>=y (for large T if strict)."""
from fractions import Fraction as F
from math import log
A = F(5,4)**25
assert 264 < A < 265
def chk(name, ok, extra=""):
    print(("ok   " if ok else "FAIL ")+name, extra); assert ok
b1 = F(1,10**5); b0 = b1/A
for eta in [F(1), F(1,10), F(1,10**6)]:
  beta = eta/3; om1 = beta/10**6; om = b0*om1/10**5
  for k in [1,2,3,10,1000,10**9]:
    # N0=10^14 k^2 j, K=1000 j, K_S=10^7 k K ; K>=100/omega
    j = int(F(1,10)/om)+1
    K = 1000*j; KS = 10**7*k*K; N0 = 10**4*k*KS
    assert K >= 100/om
    K3 = 100*k*K; K4 = 100*K3
    assert KS == 1000*K4
    for scale,Ks in (("K",K),("KS",KS)):
        if scale=="K":
            levels = {"w1":K*b1, "w0":K*b0}
            assert levels["w1"] == A*levels["w0"]
        else:
            q=0; e=K*b1
            while e < KS*b1: e*=F(5,4); q+=1
            assert e/F(5,4) < KS*b1 <= e            # q minimal
            assert KS*b1 <= e < F(5,4)*KS*b1
            levels = {"wS":e}
        h = 10*om*Ks; K8 = F(Ks,1000)
        for nm,w in levels.items():
            full = (nm!="w0")
            ok = [om1*w >= 10**4*h]                       # w^{om1} <= h^{10^4}
            ok += [1000 <= h]                             # r^{-1000} <= h^{-1}
            if full:
                ok += [K8 >= 80*w, F(Ks,20) >= 4000*w, 20*h/eta <= w/10**4]
            assert all(ok), (nm, ok)
            # consequences used in sections 4 (any level, incl. w0)
            c = []
            c += [2 <= w/100]                              # r^{-2} <= w^{-1/100}
            c += [Ks >= 3*w]                               # rho_* <= w^3
            c += [F(3,4)*w-2 > F(7,10)*w]                  # r^{-2} w^{3/4} <= w^{7/10}
            c += [w-2 > F(2,3)*w]                          # C r^{-2} w <= w^{2/3}
            c += [-4 - om1*w + F(7,10)*beta*w > om1*w]     # r^{-4} w^{-om1+7beta/10} <= w^{om1}
            c += [om1 < eta, om1*w > F(4,5)*om1*w]         # Lemma 4.2, last line
            c += [-2500*h + F(2,5)*om1*w >= F(3,20)*om1*w > om1*w/7]     # finitely many indices
            c += [-2500*h - om1*w + beta*w/2 > beta*w/5]   # Lemma 4.3
            c += [beta*w/10 > beta*w/20 > beta*w/21]       # Lemma 4.1
            assert all(c), (nm,c)
            if nm!="w0":
                c = [F(Ks,23) - 12*K8 >= F(Ks,40) >= w]       # after Lemma 4.3: |i-j|<=4K8, eps=rho^{1/23}
                assert F(1,23)-F(12,1000) >= F(1,40)
                c += [F(7,2)*w - 3 >= w]                      # eps=w^{7/2}, |i-j|<=1
                assert all(c), c
        # Prop 3.3: M = r^{-K'}, K_*<=K'<=3K_*
        for Kp in (Ks, 2*Ks, 3*Ks):
            assert 3*om*Kp <= 9*om*Ks < h                    # M^{-3w} >= rho^{9w} >= C h
            assert F(3,4)*Kp > F(1,2)*Ks and 6*Kp > F(1,2)*Ks
            # room for a splitting: v-u=N0-K' >= 6K'(2k+1)
            assert N0-Kp >= 6*Kp*(2*k+1)
            assert N0-Kp >= F(N0,2)
    # lambda_m + T lambda_m^2 <= C T^{-1+6K_S/N0} <= C r :  2(N0-3KS) - N0 >= 1
    assert 2*(N0-3*KS)-N0 >= 1 and N0-3*KS >= 1
    # but with only v-u>=N0/2 : exponent of T lambda^2 is 2*N0/2-N0=0 -> not enough
    assert 2*F(N0,2)-N0 == 0
    assert A/22 > 12
    # Theorem A: eps = min(e*,1/N0)/20 : 9 eps - 20 eps < -eps
print("all exponent inequalities of (3.1), 3.4, Lemmas 4.1-4.3, 7.3 hold for eta in {1,1e-1,1e-6}, k in {1,...,1e9}")
print("A/22 =", float(A/22), "; 1/23-12/1000 =", float(F(1,23)-F(12,1000)))
