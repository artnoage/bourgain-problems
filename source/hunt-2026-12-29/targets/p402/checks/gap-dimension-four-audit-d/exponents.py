#!/usr/bin/env python3
"""Exact (rational) check of all inequalities between exponents and lengths that are used in Section 6 and in 5.5, 5.7-5.11.

All small numbers are written as powers.  An inequality  C*x^p <= x^q  (x small, C any constant <= h^{-1}) holds for large T
iff p>q; if constants C or powers of h occur, they are moved into the exponent (h = w^{e_h}).  Everything is a Fraction."""
from fractions import Fraction as F

A = F(5, 4) ** 25
b1 = F(1, 10**5)
b0 = b1 / A
beta = F(1)                      # beta=eta/3 is a free scale here: every exponent below is homogeneous in (omega_1,beta)
bad = 0
rows = []


def row(place, text, lhs, rhs, strict=True):
    global bad
    ok = lhs > rhs if strict else lhs >= rhs
    if not ok:
        bad += 1
    rows.append((place, text, lhs, rhs, "ok" if ok else "FALSE"))


for eta in (F(1), F(1, 1000)):
    beta = eta / 3
    om1 = beta / 10**6
    om = b0 * om1 / 10**5
    # exponents with respect to rho=rho_*:  w = rho^{bw}
    for scale, bw_list in (("K", [b1]), ("K_S", [b1, b1 * F(5, 4)])):
        for bw in bw_list:
            h = 10 * om                       # h = rho^h
            tag = f"[{scale}, eta={eta}, w=rho^{float(bw):.3g}]"
            W = lambda e: e * bw              # exponent of w^e in terms of rho
            # (3.1)
            row("3.1", "w^{om1} <= h^{10^4} " + tag, W(om1), 10**4 * h, False)
            row("3.1", "r^{K8}=rho^{1/1000} <= w^{80}", F(1, 1000), W(80), False)
            row("3.1", "rho^{1/20} <= w^{4000}", F(1, 20), W(4000), False)
            row("3.1", "h^{-20/eta} <= w^{-10^{-4}}", W(F(1, 10**4)), 20 / eta * h, False)
            # measures: everything must be < h^{22}
            row("6.2", "w^{om1/100} <= h^{22}", W(om1 / 100), 22 * h)
            row("5.4", "refined failing paths: (h/2) h^{18} h >= h^{21}", 21 * h, 20 * h)
            row("5.8", "5N0 h^{50}+w^{beta/6}+C w^{om1} <= h^{45}", min(50 * h, W(beta / 6), W(om1)), 45 * h)
            row("6.3(A)", "h^{45}+w^{om1/2} <= h^{44} < h^{21}", min(45 * h, W(om1 / 2)), 44 * h)
            row("4.2", "h^{-2500} w^{2om1/5} <= w^{om1/7}", W(2 * om1 / 5) - 2500 * h, W(om1 / 7))
            row("4.3", "h^{-2500} w^{-om1+beta/2} <= w^{beta/5}", W(beta / 2 - om1) - 2500 * h, W(beta / 5))
            row("5.7(a)", "h^{-4000} #S w^{3beta} <= w^{beta/6}", W(3 * beta) - 4001 * h, W(beta / 6))
            row("5.9", "C h^{-2500} w^{om1} <= w^{om1/2}", W(om1) - 2501 * h, W(om1 / 2))
            row("5.10", "C h^{-2000} w^{om1} <= w^{om1/2}", W(om1) - 2001 * h, W(om1 / 2))
            row("5.11", "h^{-100} fits into the 2500 of Lemma 4.3; B in S(p): r^{-12K8} rho^{1/23} <= rho^{1/40}", F(1, 23) - F(12, 1000), F(1, 40))
            row("5.11", "rho^{1/40} <= w", F(1, 40), W(1))
            row("5.5", "w^{30}+w^{80} <= w^{25}", W(30), W(25))
            row("5.5", "rho^{1/10}+C w^{80} <= w^{60}", min(F(1, 10), W(80)), W(60))
            row("5.7(a)", "C r^{-2} w^{7/2} <= w^{10/3}", W(F(7, 2)) - 1 * h, W(F(10, 3)))
            row("5.9", "w^3 w^{-6/5-1/50} <= w^{3/2} <= w", 3 - F(6, 5) - F(1, 50), F(3, 2))
            row("5.9", "rho^{1/10} w^{-6/5-1/50} <= w^{3/2}", F(1, 10) - W(F(6, 5) + F(1, 50)), W(F(3, 2)))
            row("5.10", "chord term rho^{1/2}w^{-1/100} <= w^{7/2} <= w^{6/5}", F(1, 2) - W(F(1, 100)), W(F(7, 2)))
            row("5.9/5.10", "long chord: c h^{2/eta} >= w^{1/100}", W(F(1, 100)), 2 / eta * h)
            row("5.9", "w^{eta/100} < w^{om1}", W(eta / 100), W(om1))
    # level w_0 (scale K only), exponents with respect to w=w_1: w_0 = w^{1/A}
    h = 10 * om / b1
    w0 = 1 / A
    row("3.1", "w0^{om1} <= h^{10^4}", w0 * om1, 10**4 * h, False)
    row("6.2", "w0^{om1/100} <= h^{22}", w0 * om1 / 100, 22 * h)
    row("6.2", "C w0^{3om1/4} <= w0^{om1/9}", w0 * 3 * om1 / 4, w0 * om1 / 9)
    row("(6.2)", "w0^{om1/8}+w0^{beta/21} <= w0^{om1/9}", min(w0 * om1 / 8, w0 * beta / 21), w0 * om1 / 9)
    row("6.3(B2)", "4h^{-1}w0^{om1/7}+w^{beta/60} <= w0^{om1/8}", min(w0 * om1 / 7 - 2 * h, beta / 60), w0 * om1 / 8)
    row("6.3(B2)", "2w0^{om1/7} < h^{22}", w0 * om1 / 7, 22 * h)
    row("6.3(b)", "w^{om1/2} <= w0^{om1/8} (hats in (6.2))", om1 / 2, w0 * om1 / 8)
    row("6.5(6.4)", "w^{om1/4} <= w0^{om1/8}", om1 / 4, w0 * om1 / 8)
    row("6.5 Case 2", "C w1^{3om1/4} <= w0^{om1/9}", 3 * om1 / 4, w0 * om1 / 9)

E = lambda place, text, l, r: row(place, text, F(l), F(r))
E("6.1", "2w^4+C rho <= w^{7/2}", 4, F(7, 2))
E("4.2", "5N0*C w^{2/5} <= w^{1/3}", F(2, 5), F(1, 3))
E("6.3(A) a wrong", "2w^{1/4}+2w^{3/2}+w^{1/3}+.. <= w^{1/9}", F(1, 4), F(1, 9))
E("6.3(A) a true", "w^{1/9}+w^{1/3}+.. <= w^{1/10}", F(1, 9), F(1, 10))
E("6.3(B1)", "w^{1/5}+2w^{1/3}+.. <= w^{1/7}", F(1, 5), F(1, 7))
E("6.3(B2)", "w^{1/7}+2w^{1/4}+rho^{1/6} <= 2w^{1/7}", F(1, 4), F(1, 7))
E("6.3(B2)", "C w^{1/7-1/16} <= w^{1/22}", F(1, 7) - F(1, 16), F(1, 22))
E("6.3(B2)", "C w^{2/5-1/16} <= w^{1/22}  (t_g as a function of the left data)", F(2, 5) - F(1, 16), F(1, 22))
E("6.3(B2)", "w^{1/22} <= w0^{12}: A/22 >= 12", A / 22, 12)
E("6.3(B3)", "w^{1/16}+w^{3/2}+w^{1/3}+.. <= w^{1/18}", F(1, 16), F(1, 18))
E("6.3(B3)", "2w^{1/5}+w^{3/2} <= w^{1/18}", F(1, 5), F(1, 18))
E("6.5 Case 2", "2*2w^{3/2}+C w^2+C rho <= w", F(3, 2), 1)
E("6.5 (6.3)", "w^{1/7}+C w^{2/5} <= 2w^{1/7}", F(2, 5), F(1, 7))
E("6.5 (6.3)", "w^{1/18}+C(w^{2/5}+w^2) <= 2w^{1/18}", F(2, 5), F(1, 18))
E("6.5 (6.4)", "2w^{1/18}+2w^{1/4}+w^{1/3} <= w^{1/19}", F(1, 18), F(1, 19))
E("6.5 3.1", "C w^{1/16} <= w0^6: A/16 > 6", A / 16, 6)
E("6.5 3.2", "C w^{1/19} <= w0^6: A/19 > 6", A / 19, 6)
E("6.5 3.2.1(x2)", "rho^{1/23} <= w^{1/19}", F(1, 23) * 10**5 * F(4, 5), F(1, 19))
E("6.5 3.1/3.2", "C w^{2/5} <= w^{1/16}, w^{1/19}", F(2, 5), F(1, 16))

for k in range(1, 200):
    K8 = 1
    K = 1000 * K8
    K3, K4 = 100 * k * K, 10**4 * k * K
    KS = 1000 * K4
    N0 = 10**4 * k * KS
    G = lambda place, text, l, r: row(place, text + f" [k={k}]", F(l, K), F(r, K), False)
    G("6.3", "K'<=2K+4K8<=3K", 3 * K, 2 * K + 4 * K8)
    G("6.3", "(2k-1)18K<=60kK", 60 * k * K, (2 * k - 1) * 18 * K)
    G("6.3", "60kK<=K3-40K", K3 - 40 * K, 60 * k * K)
    G("6.3", "K8+18K<=20K", 20 * K, K8 + 18 * K)
    G("6.3", "K8<=K/4 (I contains the free times of J)", K // 4, K8)
    G("6.3", "v-6K'>=alpha+K3: N0-2K-3K8-18K>=K3", N0 - 2 * K - 3 * K8 - 18 * K, K3)
    G("6.3", "v-u>=N0/2", N0 - 3 * K, (N0 + 1) // 2)
    G("6.3", "range of b on the left of the next zone: 1+K<=19K", 19 * K, 1 + K)
    G("6.4", "20K-K8>=18K (right end z^- of the window)", 20 * K - K8, 18 * K)
    G("6.4", "alpha<=omega_g-K3<=z-K8", K3, K8)
    G("6.5 3.1", "i_c+1<=z'+4K8: 3K8+1<=4K8", 4 * K8, 3 * K8 + 1)
    G("6.5 3.1", "J^- lies to the left of j or in it: z'-N0+2K<=t-K3+20K", N0 - 2 * K - 3 * K8, K3 - 20 * K)
    G("6.5 3.2", "i_c-2K8>=t+K8", 3 * K8, 2 * K8 + K8)
    G("6.5 3.2.2", "z#+2K3<=z+2K+3K3<z+K4", K4 - 1, 2 * K + 3 * K3)
    G("6.5 3.2.2", "i_c<=v-K/4<=omega_c-K8", K // 4, K8)
    G("6.5 3.2.2", "omega_c<v+K3<=3N0+K3<=4N0", N0, K3)
    G("6.5 Case 2", "2K_S+3K4<=3K_S", 3 * KS, 2 * KS + 3 * K4)
    G("6.5 Case 2", "2K_S+K4<=3K_S<=6K'", 3 * KS, 2 * KS + K4)
    G("6.5 Case 2", "K_S/2>=K4 (=K8 at the scale K_S)", KS // 2, K4)
    G("6.5 Case 2", "(2k-1)18K_S+40K_S<=N0-3K_S", N0 - 3 * KS, (2 * k - 1) * 18 * KS + 40 * KS)
    G("6.5 Case 1", "(2k-1)12K+24K<=N0-2K", N0 - 2 * K, (2 * k - 1) * 12 * K + 24 * K)

seen = set()
print("A =", float(A), " A/16 =", float(A / 16), " A/19 =", float(A / 19), " A/22 =", float(A / 22))
print("%-16s %-92s %14s %14s" % ("place", "inequality (left exponent/length must be larger)", "left", "right"))
for p, t, l, r, o in rows:
    key = (p, t.split(" [")[0])
    if key in seen and o == "ok":
        continue
    seen.add(key)
    print("%-16s %-92s %14.6g %14.6g %s" % (p, t[:92], float(l), float(r), o))
print("checked:", len(rows), " false:", bad)
