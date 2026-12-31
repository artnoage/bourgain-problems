"""Exact arithmetic for the two second derivations in AUDIT-PAPER-ALL-TIMES-2.md.
Units: exponents of a_j as fractions. kappa = 1/32, n_* = 11/8, s = 1/10.
"""
from fractions import Fraction as Fr
k = Fr(1, 32); n = Fr(11, 8); s = Fr(1, 10)
nu, tau, I, Ihat = n-3*k, n-2*k, n-k, 1+k
t = 1+2*k; w = 1+k; xi_min = 1+k
ok = True
def chk(name, lhs, rhs, strict=True):
    """size a^lhs is smaller than a^rhs, i.e. lhs > rhs (margin = lhs - rhs)"""
    global ok
    m = lhs-rhs
    good = m > 0 if strict else m >= 0
    ok &= good
    print(f"{'ok ' if good else 'BAD'} {name:86s} {str(lhs):>8s} vs {str(rhs):>8s}  margin {str(m):>7s} = {float(m/k):6.2f} kappa")

print("A. effective potential, centre xi (no recentring), exclusion with frequencies affine in v")
chk("correction of the frequency by first normal form  a^2  vs divisor nu", Fr(2), nu)
chk("Delta-terms a^10 a^{-beta}  vs 1 (slope of l.varpi in v_j)", Fr(10), Fr(0))
chk("move of xi_j: t  vs xi_min", t, xi_min)
chk("move of h_x: t  vs a^{1+3k/2} (thickness of U^+)", t, 1+3*k/2)
chk("move of |q_x|^2: a^{1/2} t xi_min^{-1/2}  vs a^{1+k}", Fr(1, 2)+t-xi_min/2, 1+k)
chk("volume of U^+ (h): a^{1+3k/2}/w  vs 1; needs M_0 * k/2 > d", 1+3*k/2-w, Fr(0))
chk("probability nu/t  vs a^{1/8}", nu-t, Fr(1, 8))
chk("box B in U: tau (q-part tau a^{1/2} xi^{-1/2} = tau a^{-k/2})/w  vs a^{1/4} after the loss k/2", tau-k/2-w, Fr(1, 4))
print("   given point after the first normal form, centre xi:")
b_hat = 1-k                         # exponent of the shift of \hat y, (7.6)
y1 = b_hat+Ihat-I
print("   y^1 ~ a^", y1, "= a^(2-43/32):", y1 == 2-I)
chk("y^1  vs a^{2k} (all that is needed in (9.3))", y1, 2*k)
chk("rescaling I/\\hat I <= 1", I-Ihat, Fr(0))
chk("(H1): Delta-part a^10  vs 1;  Z-part tau^{-1} nu a^{2k} = a^k  vs 1", nu+2*k-tau, Fr(0))

print("B. second normal form by successive steps")
for d in (1, 2, 3, 4):
    K2 = 0
    while Fr(K2+1)*k/5 < 3*n+23+2*d:
        K2 += 1
    # sizes in units: R_q ~ nu + I + 2 q k ; F_q ~ I + 2 q k ; Z ~ nu + I + 2k
    for q in range(1, K2+1):
        Rq = nu+I+2*q*k; Fq = Rq-nu; Z = nu+I+2*k
        target = nu+I+2*(q+1)*k
        assert Z+Fq-I >= target                      # {Z_q,F_q}
        assert Rq+Fq-I >= target                     # {R_q,F_q} and ad^2 N_0
        assert Fq > I                                # flow is close to the identity
        # Taylor remainder with K_2+1 brackets, starting with N_0 (first bracket gives -R_q) or with Z_q
        assert Rq+K2*(Fq-I) >= nu+I+2*(K2+1)*k
        assert Z+(K2+1)*(Fq-I) >= nu+I+2*(K2+1)*k
    final = s*(nu+I+2*(K2+1)*k)-3*n
    print(f"   d={d}: K_2={K2}; all steps ok; exponent of a_k in [T]_W: {float(final):.3f} >= 23+2d = {23+2*d}:", final >= 23+2*d,
          "; exponent without (nu I)^s:", float(s*2*(K2+1)*k-3*n))
    ok &= final >= 23+2*d

print("C. window for the exponent n_* = x with kappa fixed: 1+5k < x (nu << t), x < 3/2 + k (a^3 << nu I a^{2k}):",
      1+5*k, "<", n, "<", Fr(3, 2)+k, ":", 1+5*k < n < Fr(3, 2)+k)
print("ALL OK" if ok else "PROBLEM")
