"""Order of the choices and all exponent inequalities of 10.4-10.10 as inequalities between powers of kappa (kappa->0).
Every bound is written as kappa^x with x linear; constants C, C_B, powers of m are beaten by strict inequality.
Input: r, B and the exact data K=max|k|_1, |Y_1|_1, |Y_2|_1 and the exponent DG of the smallest Gram eigenvalue
(values found by lin_alg_exact.py, rounded up).  Output: admissible D_*, beta, D_1, M_1, M and the check of all conditions."""
import sys
from fractions import Fraction as Fr
def run(r, B, K, y1, y2, DG, show=True):
    G = 2*max(y1, y2); jb = [G-2*y1, G-2*y2]
    e_lo, e_hi = Fr(1, 80), Fr(1, 40)          # eps = kappa^e
    j_lo, j_hi = Fr(0), Fr(1, 1000)            # j = kappa^x
    mu_lo, mu_hi = 14*e_lo+j_lo, 14*e_hi+j_hi  # mu = kappa^x, so kappa^mu_hi <= mu <= kappa^mu_lo
    CA = 2*max(y1, y2)*(2*r+1)                 # A_b, |d A_b|, |d^2 A_b| <= C_B kappa^-CA
    a2 = 4*r                                   # a_** >= kappa^4r
    Dw = j_hi+(4*K-2)*e_hi+2*K*(2*r+1)         # w_k >= kappa^Dw
    # --- choice 1: D_*
    Ds = max((Dw+DG)/2, Fr(CA+a2), mu_hi/2)+1
    # --- choice 2: beta (upper bound for vs is kappa^beta, lower bound kappa^(beta+2G e_hi))
    beta = max(Fr(CA)+j_hi*max(jb), 2*CA+a2-mu_lo, 10+2*Ds-mu_lo/2, 3*(2*r+1)+Ds-mu_lo/2)+1
    vs_lo, vs_hi = beta+2*G*e_lo, beta+2*G*e_hi
    rho2_lo, rho2_hi = vs_lo+mu_lo/2-Ds, vs_hi+mu_hi/2-Ds   # rho_Q^2 between kappa^hi and kappa^lo
    gain_hi = a2+vs_hi+mu_hi/2                              # a_** vs sqrt mu >= kappa^gain_hi
    k1 = 2*r                                                # kappa_1 >= c kappa^2r
    D1 = 2*Ds+1
    M1 = max(3*D1, k1+2*D1, k1+2*r-1, 3*(D1+1+rho2_hi), 3*(D1+1+gain_hi), k1+2*(D1+gain_hi), 2*k1+gain_hi)+1
    N0 = k1+gain_hi                                         # N_0 <= C kappa^-N0
    M = 80*(N0+M1)+2
    cond = {
     '(W1) vs*sum A_b<=1/2': vs_lo > CA,
     'beta_b<=1': beta > CA+j_hi*max(jb),
     '(W2) sum w_k <= kappa^(1/20) mu': 22*e_lo-14*e_lo > Fr(1, 20),
     '(W4) (10.14)': 2*Ds > Dw+DG,
     'c_*^2<=mu': 2*Ds > mu_hi,
     'variation of A_b over c_*': Ds-CA > a2,
     '(10.17) vs mu kappa^-C<=a_**': vs_lo+mu_lo-2*CA > a2,
     'rho_Q^2<=kappa^10 c_*': rho2_lo > 10+Ds,
     'rho_Q^(2/3)<=kappa^(2r+1)/2': rho2_lo/3 > 2*r+1,
     'vs sqrt mu<=rho_Q^2': Ds > 0,
     'Lemma 10.6: rho_Q^2 << sqrt mu': rho2_lo > mu_hi/2,
     'Step 2: rho_Q/mu small': rho2_lo/2 > mu_hi,
     'Lemma 10.7(a): delta_1<=1/2, excess': D1-2*Ds > 0,
     'Lemma 10.8 upper bound at g0: kappa_1^2 rho^2 << a_*': 2*k1-1 > 4*r-2,
     'Lemma 10.8: mu/kappa -> infinity': 1 > mu_hi,
     'Lemma 10.8: sqrt mu * kappa^(-1/2) -> infinity': Fr(1, 2) > mu_hi/2,
     '(i)': M1 >= 3*D1, '(ii)a': M1-k1 > 2*D1, '(ii)b': M1-k1 > 2*r-1, '(iii)': M1/3-D1-1 > rho2_hi,
     '(iv)a': M1/3-D1-1 > gain_hi, '(iv)b': (M1-k1)/2-D1 > gain_hi, '(iv)c': M1-2*k1 > gain_hi,
     'data at the nodes (10.28): alpha_0 B^-(m-1) <= C_B kappa^2r': (2*r-1)+1 >= 2*r,
    }
    ok = all(cond.values())
    if show:
        print(f"r={r} B={B}: D_*={float(Ds):.0f} beta={float(beta):.0f} D_1={float(D1):.0f} M_1={float(M1):.0f} M={float(M):.3e}; per B: D_*/B={float(Ds)/B:.3g} beta/B={float(beta)/B:.3g} M_1/B={float(M1)/B:.3g} M/B={float(M)/B:.3g};  all conditions: {ok}")
        for k, v in cond.items():
            if not v: print("   FAILS:", k)
    return ok
if __name__ == '__main__':
    # K = max |k|_1 is taken from lin_alg_exact.py (upper roundings), DG=3 (observed <=2.45)
    import subprocess, re, os
    here = os.path.dirname(os.path.abspath(__file__))
    for r, B, m in ((1, 4, 5), (1, 7, 8), (2, 4, 5), (2, 9, 6), (3, 4, 7), (4, 5, 6)):
        out = subprocess.run([sys.executable, os.path.join(here, 'lin_alg_exact.py'), str(r), str(B), str(m)], capture_output=True, text=True).stdout
        if (r, B, m) == (1, 4, 5): print(out)
        K = int(re.search(r'max\|k\|_1=(\d+)', out).group(1)) if re.search(r'max\|k\|_1=(\d+)', out) else None
        y = re.search(r'\|Y1\|_1=(\d+)', out); y_ = re.search(r'\|Y2\|_1=(\d+)', out)
        run(r, B, K, int(y.group(1)), int(y_.group(1)), 3)
