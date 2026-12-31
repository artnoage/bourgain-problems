"""Direct test of condition (3.10) in 6.4 (and in Lemma 6.6), without taking the mean value by hand.

Joint linear programme in the variables  t, kappa_m (m != l), x_m(r_a), x_m(r_b), c(r_a), M_ml(r_a):
   maximise   t + 2 q_0 - w sum_{m != l}(x_m^b - x_m^a) - c^a          (must be <= 0; this is (3.10) in exponents)
   subject to t <= p_m + q_m for every m != l     (j(t,x,B) = index with the smallest p_m+q_m)
              kappa_m <= 2 n eta                   (Lemma 3.2(b); no lower bound)
              the inequalities of Section 4 at r_a: Lemma 4.3(b), (c), G_l(r_a) >= c_3/(9n), x >= -eta, sizes O(c_3).
All exponents are divided by c_3 (the constraints are homogeneous except for the constants, which cancel up to eta).
"""
import numpy as np
from scipy.optimize import linprog

def lp64(n, J, Cbar, eta):
    q0 = (n-1)/(n-2); qp = q0-eta**4; w = (1-eta)/(n-2)
    d1 = 1/(Cbar*J); c3 = 1e-2; kc = 4*n*c3/J; om = 8*n*d1*c3
    l, i = 0, 1; ms = [m for m in range(n) if m != l]
    # variables: t | kappa_m (n-1) | xa (n) | xb (n) | ca | M_ml (n-1)
    nt = 0; K = {m: 1+k for k, m in enumerate(ms)}; XA = [n+m for m in range(n)]; XB = [2*n+m for m in range(n)]; CA = 3*n
    M = {m: 3*n+1+k for k, m in enumerate(ms)}; N = 3*n+1+(n-1)
    A = []; b = []
    def le(co, rhs):
        r = np.zeros(N)
        for k, v in co: r[k] += v
        A.append(r); b.append(rhs)
    for m in ms:
        gam = 2. if m == i else qp
        # x_m^b used in the flow: x_m(r_b), and x_i(r_b)-om for m = i
        # p_m = -w sum kappa + gam kappa_m - gam (2 - x_m^b)
        co = [(nt, 1.)] + [(K[j], w) for j in ms] + [(K[m], -gam), (XB[m], -gam)]
        const = -2*gam - (gam*om if m == i else 0)
        if m == i:   # q_i = -M_il + kc + 2 om + (2-q')(2-x_i(r_b))
            co += [(M[m], 1.), (XB[m], 2-qp)]; const += kc + 2*om + (2-qp)*2
        else:
            co += [(M[m], qp-1)]
        le(co, const)
        le([(K[m], 1.)], 2*n*eta)
    # Section 4 at r_a:  d >= -eta,  M_ml >= G_l - eta, G_l >= c3/(9n)
    le([(XA[m], 1.) for m in range(n)] + [(CA, -(n-1.))], eta)
    G = [(XA[m], 1.) for m in ms] + [(CA, -(n-2.))]
    for m in ms: le(G + [(M[m], -1.)], eta)
    le([(k, -v) for k, v in G], -c3/(9*n))
    bd = [(None, None)]*n + [(-eta, 10*n*c3)]*(2*n) + [(-eta, 5*c3)] + [(0, 10*n*c3)]*(n-1)
    obj = np.zeros(N); obj[nt] = 1.
    for m in ms: obj[XB[m]] -= w; obj[XA[m]] += w
    obj[CA] -= 1.
    # - w(-om) - w(-(n d1 c3)) from x_i^b = x^b - om, x_i^a = x^a + n d1 c3
    const = 2*q0 + w*(om + n*d1*c3)
    r = linprog(-obj, A_ub=np.array(A), b_ub=np.array(b), bounds=bd, method='highs')
    assert r.status == 0, r.message
    val = -r.fun + const
    mean = kc/(n-1) + (om+n*d1*c3)/(n-2) - (2-q0)/(n-1)*c3/(9*n)
    return val/c3, mean/c3

print("6.4: maximal defect of (3.10) divided by c_3, from the joint LP, and the value of the mean-value computation")
for n in (4, 5, 6, 7):
    for J in (n*n*4, n*n*16, n*n*64, n*n*256):
        v, m = lp64(n, J, 200*n*n, 1e-9)
        print(f"n={n} J={J:6d}: joint LP {v:+.6f}   mean value {m:+.6f}")

def lp66(n, eta, surplus):
    """Lemma 6.6: gamma_m = q' for all m != l, x_m^b = y_m arbitrary in [-eta, 9], closing condition with surplus delta_1 c_3 = surplus."""
    q0 = (n-1)/(n-2); qp = q0-eta**4; w = (1-eta)/(n-2); ms = list(range(1, n))
    K = {m: m for m in ms}; XA = {m: n-1+m for m in ms}; Y = {m: 2*(n-1)+m for m in ms}; CA = 3*(n-1)+1; M = {m: CA+m for m in ms}; N = CA+n
    A = []; b = []
    def le(co, rhs):
        r = np.zeros(N)
        for k, v in co: r[k] += v
        A.append(r); b.append(rhs)
    for m in ms:
        le([(0, 1.)] + [(K[j], w) for j in ms] + [(K[m], -qp), (Y[m], -qp), (M[m], qp-1)], -2*qp)
        le([(K[m], 1.)], 2*n*eta)
    # sum M_ml >= (n-1) G_l + surplus
    le([(XA[m], n-1.) for m in ms] + [(CA, -(n-1.)*(n-2))] + [(M[m], -1.) for m in ms], -surplus)
    obj = np.zeros(N); obj[0] = 1.
    for m in ms: obj[Y[m]] -= w; obj[XA[m]] += w
    obj[CA] -= 1.
    bd = [(None, None)]*n + [(-eta, 1)]*(n-1) + [(-eta, 9)]*(n-1) + [(-eta, 1)] + [(0, 10*n*n+1)]*(n-1)
    r = linprog(-obj, A_ub=np.array(A), b_ub=np.array(b), bounds=bd, method='highs')
    assert r.status == 0, r.message
    return -r.fun + 2*q0

print("Lemma 6.6: maximal defect of (3.10) against -surplus/((n-1)(n-2))")
for n in (4, 5, 6, 7):
    for sp in (1e-3, 1e-2):
        print(f"n={n} surplus={sp}: joint LP {lp66(n, 1e-9, sp):+.8f}   predicted {-sp/((n-1)*(n-2)):+.8f}")
