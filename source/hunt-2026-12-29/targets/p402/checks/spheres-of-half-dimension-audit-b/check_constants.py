"""Exact rational check of all numerical relations between exponents that are used in Sections 3, 4, 5 of NOTE-SPHERES-OF-HALF-DIMENSION.md
(and in [E, SS2-5], [U, S5]) after eta has been replaced by beta.

Relations which are homogeneous of degree one in beta (or in kappa, eps, omega) are checked by comparing coefficients;
relations with several parameters are checked at the end points of the allowed ranges (they are monotone or linear there)
and, in addition, on a grid of rational values.  Everything is exact (fractions.Fraction)."""
from fractions import Fraction as F

ok = True
def chk(name, cond):
    global ok
    ok = ok and bool(cond)
    print(("ok   " if cond else "FAIL ") + name)

half = F(1, 2)

# ---------------------------------------------------------------- Proposition 4 (growth)
for p in range(1, 40):
    for eps in (F(1, 2), F(1, 3), F(1, 7), F(1, 100)):
        c6 = eps / (8 * p); e0 = c6
        assert p * (c6 + e0) == eps / 4
        assert 0 < c6 < 1
        # Step 5: -(p+eps/8) + p - eps/4 = -3eps/8 ; 3eps/8 < eps
        assert -(p + eps / 8) + p - eps / 4 == -3 * eps / 8
        assert 3 * eps / 8 < eps
chk("Prop 4: p(c6+eps0)=eps/4; Step 5 exponent -3eps/8; 3eps/8<eps", True)
chk("Prop 4: c6*beta - eps5 >= c6*beta/2 if eps5<=c6*beta/2", F(1) - half >= half)

# second derivation of the growth step: exponent p - p(c6+eps0) = p - eps/4
chk("second derivation: p-p(c6+eps0)=p-eps/4", all(p - p * (2 * F(1, 8 * p)) == p - F(1, 4) for p in range(1, 40)))

# ---------------------------------------------------------------- Proposition 5 (odd d)
for p in range(1, 60):
    d = 2 * p - 1
    rho0 = F(1, 4 * d)
    e = -F(d, 2) * (1 + rho0) + p - F(1, 8)
    assert e == F(1, 4), (p, e)
    # kappa/(4d) - eps5 >= kappa/(8d) for eps5 <= kappa/(8d)
    assert rho0 - F(1, 8 * d) == F(1, 8 * d)
    # the main error exponent kappa/(8d) is the smaller one: kappa/(8d) <= 1/4
    assert F(1, 8 * d) <= F(1, 4)
chk("Prop 5: -(d/2)(1+1/(4d))+p-1/8 = 1/4 for d=2p-1; kappa/(4d)-kappa/(8d)=kappa/(8d)<=1/4", True)
for k1 in range(1, 12):
    for d in (1, 3, 5, 7):
        # J <= (C rho^{kappa/(8d)})^{(1/2) 2^{-j-j'}}, j+j'<=2k1  -> exponent kappa/(16 d) 2^{-2k1}; claimed eps6 = 2^{-2k1-5} kappa/d
        assert F(1, 2 ** (2 * k1 + 5) * d) < F(1, 16 * d) * F(1, 2 ** (2 * k1))
        assert (2 * k1 + 1) - 2 * k1 == 1
chk("Prop 5: eps6=2^{-2k1-5}kappa/d is (half of) the exponent obtained; at least one factor is left", True)

# ---------------------------------------------------------------- [U, S5] and [E, 5.1]: scales
for k in range(1, 60):
    den = 6 * k + F(3, 4)
    tau = -1 / den; s = -F(2, 3); M = -tau / 4          # exponents of T
    assert 1 + s + 2 * k * tau == M
    assert s == (4 * k + half) * tau
    assert M == 1 / (24 * k + F(3))
    rho = -M / 16
    assert tau == 64 * rho
    assert s + 2 * k * tau == (384 * k + 32) * rho       # r = rho^{384k+32}
    assert 384 * k + 32 >= 3
    assert M <= F(1, 27) and half >= M                    # T^{-1/2} <= M^{-1}
    assert -tau == 4 * M                                  # tau = M^{-4} ; tau*M = tau^{3/4}
    assert s <= tau
chk("scales: T s tau^{2k}=M, s=tau^{4k+1/2}, M=T^{1/(24k+3)}<=T^{1/27}, tau=rho^64, r=rho^{384k+32}, T^{-1/2}<=1/M", True)
# eps_2 + eps_b kappa <= eps5/2 with eps_b=eps_2=eps5/4, kappa<1
chk("Section 4: eps_2+eps_b*kappa <= eps5/2", F(1, 4) + F(1, 4) * 1 <= half)

# ---------------------------------------------------------------- [E, Prop 2]
for p in range(1, 40):
    for eps in (half, F(1, 5), F(1, 64)):
        rho0 = eps / (64 * p)
        e = -p - p * rho0 + (p + eps / 8) / 2 + (p - eps / 16) / 2
        assert e == eps / 64
        # kappa rho0 - eps5 >= kappa eps/(128p)
        assert rho0 - eps / (128 * p) == eps / (128 * p)
        assert eps / (128 * p) <= eps / 64
chk("[E,Prop 2]: exponent eps/64; kappa eps/(64p)-kappa eps/(128p)=kappa eps/(128p)", True)

# ---------------------------------------------------------------- [E, Prop 3]
for p in range(1, 40):
    w = 1 - F(1, 64 * p)
    e = -2 * p + p * w + half - half * F(1, 8) + (p - F(1, 4))
    assert e == F(11, 64)
chk("[E,Prop 3]: exponent 11/64", True)
om0 = F(1, 2000)   # kappa=1 ; omega_0 <= kappa/2000, eps5<=omega_0
chk("[E,Prop 3]: 2 omega < 11/64 for omega<=1/100", 2 * F(1, 100) < F(11, 64))
chk("[E,Prop 3]: kappa/96 - kappa/2000 > 8 omega_0 = kappa/250", F(1, 96) - om0 > 8 * om0 and 8 * om0 == F(1, 250))
chk("[E,Prop 3]: 1/8-2/96 = 5/48 > 1/12", F(1, 8) - F(2, 96) == F(5, 48) and F(5, 48) > F(1, 12))

# ---------------------------------------------------------------- [E, Prop 4]: constants with beta instead of eta
for p in range(1, 12):
    for k1 in range(1, 9):
        a = F(1, 64 * p * (k1 + 3))
        w = lambda j: 1 - (j + 1) * a
        th = lambda j: 1 - (j + half) * a
        for beta in (F(1), F(1, 9), F(1, 1000)):
            for e51 in (F(1, 2), F(1, 10 ** 4)):
                epp = e51 / 4
                e2 = min(epp, a * beta) / 8
                for e52 in (F(1, 3), F(1, 10 ** 6)):
                    for om in (F(1, 2000), F(1, 10 ** 7)):
                        ep = min(om, a, e51 / 4, e52 / 4, a * beta / 8)
                        for e53 in (F(1, 3), F(1, 10 ** 8)):
                            e7 = min(e53, ep) / 4
                            e5 = F(1, 4) * min(e51, e52, e53, F(1, 2000), a * beta / 2)
                            # Step 0
                            assert e5 + e7 <= e53
                            assert ep - e7 >= ep / 2
                            assert 1 - ep / 2 >= 1 - a / 2          # E^{(rho^{1-ep/2})} in E^{(rho^{1-a/2})}
                            assert ep <= om and 1 - a / 2 >= half   # V_i in V(nu_0)
                            assert w(0) < 1 - a / 2                 # 2 rho^{1-a/2} <= w_0
                            # children
                            for j in range(0, k1):
                                assert th(j + 1) > w(j + 1) and w(j) > w(j + 1)
                                assert w(j) - th(j + 1) == a / 2
                                assert 1 - e2 >= w(j)
                            # level k1
                            assert epp + e5 <= e51 / 2 and ep + e5 <= e51 / 2
                            # branch *
                            assert a * beta / 2 - (ep + e5) >= a * beta / 4
                            assert w(k1) >= a / 2
                            assert e2 < epp / 2 and e2 < a * beta / 4
                            assert ep + e5 <= e52 / 2
                            # leaves: Prop 3 with w=rho^{1-1/(64p)}
                            assert w(k1) >= 1 - F(1, 64 * p)
                            assert th(k1) > F(1, 13)
chk("[E,Prop 4]: Step 0, children, level k1, branch *, leaves (grid of exact values)", True)
chk("[E,Prop 4]: 1/12>1/13; Prop 3 needs omega<=omega_0, eps5<=omega_0", F(1, 12) > F(1, 13))
# induction (3.10): 1+sqrt(n-1)<=n  <=> n-1 <= (n-1)^2
chk("[E,(3.10)]: 1+sqrt(n-1)<=n", all((n - 1) <= (n - 1) ** 2 or n == 1 for n in range(1, 100)))

# ---------------------------------------------------------------- [E, S4]: coefficients of beta
c2 = F(1, 20000); c3 = F(1, 50); c4 = F(1, 25); c5 = F(1, 72); a1 = F(1, 800)
chk("4.2(a): delta/4 >= beta/4 > c2", F(1, 4) > c2)
chk("Lemma 5(i): 6c2 < (c4-c3)/8 = 1/400", (c4 - c3) / 8 == F(1, 400) and 6 * c2 < F(1, 400))
chk("Lemma 5(ii): c5 delta >= beta/72 > 2c2", c5 > 2 * c2)
chk("Lemma 5(ii) Case 1: (1/6-c5)/8 = 11/576 > 2c2", (F(1, 6) - c5) / 8 == F(11, 576) and F(11, 576) > 2 * c2)
chk("Lemma 5(ii) Case 2: 1/9-c5 = 7/72 > c4 and > c3", F(1, 9) - c5 == F(7, 72) and F(7, 72) > c4 and F(7, 72) > c3)
chk("Lemma 5(ii): 3c2 > 2c2 (rich)", 3 * c2 > 2 * c2)
chk("Lemma 6: 7c2 < (7/400-1/100)/8 ; c3-2a1=7/400", c3 - 2 * a1 == F(7, 400) and 7 * c2 < (F(7, 400) - F(1, 100)) / 8)
chk("Lemma 6: 1/100-2a1 = 3/400 > 0 ; 7/400>=3/400", F(1, 100) - 2 * a1 == F(3, 400))
chk("Lemma 7: 4c2 < (1/50-1/100)/8", 4 * c2 < (F(1, 50) - F(1, 100)) / 8)
chk("(4.2): conditions 1/100<b'<=1 for b'=7/400, 1/50", F(1, 100) < F(7, 400) <= 1 and F(1, 100) < c3 <= 1)
chk("dimensions: 3<=p+1 and p+2<=2p for p>=2", all(3 <= p + 1 and p + 2 <= 2 * p for p in range(2, 100)))

# ---------------------------------------------------------------- [E, S5]
om = c2 / 1000     # upper bound for omega (coefficient of beta)
chk("(5.5)->(5.2): 1/32-4omega/c2 = 1/32-1/250 > 1/64", F(1, 32) - 4 * om / c2 > F(1, 64) and 4 * om / c2 == F(1, 250))
chk("(5.6): 4 omega < beta/192 (and < beta/24)", 4 * om < F(1, 192) and F(1, 3) - F(7, 24) == F(1, 24) and F(1, 24) / 8 == F(1, 192))
chk("(5.8): 7/24>1/4 ; 1/2>1/3 ; rho^4=M^{-1/4}", F(7, 24) > F(1, 4) and half > F(1, 3) and 4 * F(1, 16) == F(1, 4))
chk("(5.8): omega+eps_g < 2 omega if eps_g<=omega/(k+2)", all(1 + F(1, k + 2) < 2 for k in range(1, 100)))
chk("5.4: 1/13>1/16 ; tau=M^{-4}", F(1, 13) > F(1, 16))
chk("5.4: 1/16-5omega/c2 = 1/16-1/200 > 1/32 ; (k+1)eps_g<=omega", F(1, 16) - 5 * om / c2 > F(1, 32) and all(F(k + 1, k + 2) <= 1 for k in range(1, 100)))
print("ALL OK" if ok else "SOME FAILED")
