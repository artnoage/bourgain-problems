"""Near the upper edge (lambda=0.1, E=2.05): is the 0.7 % difference between the finite difference of N and (6.3)
a discretisation effect?  Refine the step of the finite difference and the grid (not part of any proof)."""
from t1_ids import Nu, deriv

lam, E = 0.1, 2.05
for n in (2**14, 2**16, 2**18):
    b = Nu(E, lam, n=n)
    row = [f"(6.3) with inner step {h:.0e}: {deriv(b, E, lam, h):.6f}" for h in (1e-3, 1e-4, 1e-5)]
    print(f"grid {n}: " + ", ".join(row))
    row = []
    for h in (1e-3, 3e-4, 1e-4, 3e-5):
        a, c = Nu(E - h, lam, n=n), Nu(E + h, lam, n=n)
        row.append(f"h={h:.0e}: {(c.N()-a.N())/(2*h):.6f}")
    print("          finite difference of N  " + ", ".join(row))
for E0, E1 in [(2.04, 2.06), (2.045, 2.055), (2.049, 2.051), (2.0499, 2.0501)]:
    from t1_ids import rhs
    a, c = Nu(E0, lam, n=2**17), Nu(E1, lam, n=2**17)
    print(f"increment {E0}->{E1}: N(E')-N(E) = {c.N()-a.N():.9f},  (6.2) = {rhs(c, a, E0, E1-E0, lam):.9f}")
