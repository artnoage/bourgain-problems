"""Effect of a Galerkin truncation |j|<=N on the divisor of the resonant quadruple (3,11;7,9): exact linearization at the standing wave of
mode 1, once in the full equation (N large), once in the Galerkin system with N modes."""
from quadruple_divisor import spectrum
from reduced_quadruple import reduced
for (b, f2) in ((1.0, 0.0), (1.0, 2.0)):
    for N in (11, 12, 13, 14, 16, 24):
        row = []
        for A in (0.05, 0.025, 0.005, 0.0025):
            om = spectrum(A, b, f2, N)
            row.append((om[2] + om[10] - om[6] - om[8]) / A ** 2)
        print("b=%g f2=%g N=%2d: kappa.omega/A^2 for A=.05,.025,.005,.0025: %.5f %.5f %.5f %.5f, extrapolated %.5f" % (b, f2, N, *row, 2 * row[3] - row[2]))
