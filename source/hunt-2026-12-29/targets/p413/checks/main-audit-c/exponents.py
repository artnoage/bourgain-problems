# Exact check of every inequality between exponents that Sections 15-19 (and 22.5 item 4) use.
# "A >> B" means: the exponent of M on the left is strictly larger, so that the inequality
# holds for M >= C (all constants C are allowed to depend on v, R, m, c0 only).
from fractions import Fraction as F

b = F(95, 100); varpi = F(1, 960)
sigma1 = F(5, 1000); zeta = F(4, 10); beta = F(6, 10); zetap = F(65, 100)
eta = F(1, 1000); sigma0 = F(4, 1000); sigma3 = F(1, 1000); sigma = F(1, 100000)
eps2 = sigma1/100
half = F(1, 2)

checks = [
    # 22.5 item 4
    ("zeta < beta", zeta, beta),
    ("beta < zeta'", beta, zetap),
    ("zeta' < 0.675 (18.1(a), 19.3(o): L^0.9, L>=N^0.75)", zetap, F(75, 100)*F(9, 10)),
    ("2 sigma0+12 eta+beta/2 < zeta (17.6, case 1)", 2*sigma0+12*eta+beta/2, zeta),
    ("eta < sigma0/2 (good points: M~^sigma0 >> m)", eta, sigma0/2),
    ("2 sigma3 < sigma0 (19.2)", 2*sigma3, sigma0),
    # Section 15
    ("0.9 < b (15.2(f))", F(9, 10), b),
    ("15.2(b): 0.81*0.9 < 0.8", F(81, 100)*F(9, 10), F(8, 10)),
    ("15.2(f): 0.03 varpi < varpi", F(3, 100)*varpi, varpi),
    ("15.2(f): 0.03 varpi < 0.19", F(3, 100)*varpi, F(19, 100)),
    ("15.4: M~ exponent 2 eps2/sigma1 = 0.02 <= 0.6", 2*eps2/sigma1, F(6, 10)),
    ("15.4: 0.01+6 eps2+2 eps2/sigma1 < 0.6", F(1, 100)+6*eps2+2*eps2/sigma1, F(6, 10)),
    ("15.4: 0.6 < 0.75*0.9", F(6, 10), F(75, 100)*F(9, 10)),
    ("15.4: sigma1 < 0.01", sigma1, F(1, 100)),
    ("15.4: 6 eps2 < 0.01 (D1)", 6*eps2, F(1, 100)),
    ("15.4: eps2 <= 0.03", eps2, F(3, 100)),
    ("15.4: initial scales: sigma1 < 1/2", sigma1, half),
    # Section 16
    ("16: w exponent 1-7eta > 0.99", F(99, 100), 1-7*eta),
    ("16: w~ exponent 1/2-7eta > 0.49", F(49, 100), half-7*eta),
    ("16: M~^zeta' = M^0.325 << w~", zetap/2, half-7*eta),
    ("16.1: m^b << m", b*eta, eta),
    ("16.2: m^b+log L << w~", b*eta, half-7*eta),
    ("16.2: M~ << w", half, 1-7*eta),
    ("16.2: number of blocks: l1 = M~/(100 m^6) >= w~+m+2, i.e. m^6 < m^7", 6*eta, 7*eta),
    # Section 17
    ("17.2: M^zeta << M^0.8 , zeta' < 0.8", zetap, F(8, 10)),
    ("17.2: 0.8 < 0.9 (2/lambda)", F(8, 10), F(9, 10)),
    ("17.2: sigma0 < zeta (measures)", sigma0, zeta),
    ("17.2 (S): zeta/4 < zeta'/2...: zeta < zeta'", zeta, zetap),
    ("17.3: 10 m << M~^zeta", eta, zeta/2),
    ("17.3: 10 m << M~^beta", eta, beta/2),
    ("17.3: 7m << 2M~^zeta (gap to the outside of the disc)", eta, zeta/2),
    ("17.4(ii): M~^zeta << M~^beta (z/delta1 small)", zeta/2, beta/2),
    ("17.4(ii): 2 sigma0+12 eta+zeta/2 < zeta", 2*sigma0+12*eta+zeta/2, zeta),
    ("17.4(ii): m << K = M^(2 sigma0)", eta, 2*sigma0),
    ("17.4(ii): sigma0 < 2 sigma0", sigma0, 2*sigma0),
    ("17.4: z0 = exp(-M~^beta/2) << r0 = exp(-9m)/100", eta, beta/2),
    ("17.5: d^2 <= m^12 << M^zeta", 12*eta, zeta),
    ("17.6: (17.4) needs beta < zeta'", beta, zetap),
    ("17.6: d <= m^6 << M^zeta", 6*eta, zeta),
    # Section 18
    ("18.1(b): beta < 0.66", beta, F(66, 100)),
    ("18.1(d): 0.66 < 0.675", F(66, 100), F(75, 100)*F(9, 10)),
    ("18.1(a): m^6 <= N^0.01", 6*eta, F(1, 100)),
    ("18.1(d): m << M^beta (15.1 for zeta - Re zeta)", eta, beta),
    ("18.2: 1/5 < beta", F(1, 5), beta),
    ("18.2: zeta < beta", zeta, beta),
    # Section 19
    ("19.2: sigma3 < 2 sigma3", sigma3, 2*sigma3),
    ("19.2: 2 sigma3 < beta", 2*sigma3, beta),
    ("19.2: 2 sigma3 < zeta", 2*sigma3, zeta),
    ("19.3(iv): zeta < 1", zeta, F(1)),
]
bad = [c for c in checks if not c[1] < c[2]]
for name, l, r in checks:
    print(f"{'ok ' if l < r else 'BAD'} {name:70s} {float(l):.6f} < {float(r):.6f}")
print("number of checks:", len(checks), " failures:", len(bad))
# numerical constants that are not exponents
print("18.1(a): (5/2)/8 > 1/4 :", F(5, 2)/8 > F(1, 4))
print("18.1(d): (5/2)/4 > 1/2 :", F(5, 2)/4 > F(1, 2))
g3 = F(1, 20)
print("18.1: 5 gamma3 = 1/4, 4 gamma3 = 1/5 :", 5*g3, 4*g3)
print("19.3(i): (5/2)(r-9M/8-1) >= r for r >= 2M: coefficient", F(5, 2)*(1-F(9, 16)))
print("17.6: 0.6M+3M~/4 <= 3M/4 needs M~ <= M/5; 0.25+0.04 = 0.29 < 0.3")
