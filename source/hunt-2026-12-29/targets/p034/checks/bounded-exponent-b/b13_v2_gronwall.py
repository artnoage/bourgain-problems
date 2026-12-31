"""Remark on Proposition 3.1 of another text, which is not public: does its proof give the constant e^{-L_delta}?

Its (3.4) and (3.9) read   y' <= (kappa^2/2) omega,   2 kappa^2 d omega <= (1 + 4 delta^-4 log N)(4 y d + F).
Exact consequence:         y' <= L y + L F/(4 d),  L = L_delta,  y(0) = 0,  so y(1) <= F/(4d) (e^L - 1).
Here: solve the extremal equation by an explicit scheme and compare, and check both hypotheses.
"""
import math
bad = 0; n = 0
for N in (2, 3, 4, 6, 12, 60):
    for delta in (0.999, 0.9, 0.8, 0.7):
        L = 1+4*math.log(N)/delta**4; al = 8*math.log(N)/delta**4
        for kappa in (1.0, 0.3, 0.01):
            for d in (math.log(2), 5.0, 400.0):
                F = kappa**2*math.exp(-L)*d                    # the weaker hypothesis, with equality
                b = L*F/(4*d)
                m = 20000; y = 0.0; h = 1/m
                f = lambda y: L*y+b
                for _ in range(m):                             # RK4 for the extremal case
                    k1 = f(y); k2 = f(y+h/2*k1); k3 = f(y+h/2*k2); k4 = f(y+h*k3); y += h/6*(k1+2*k2+2*k3+k4)
                ex = F/(4*d)*(math.exp(L)-1); n += 1
                ok = abs(y/ex-1) < 1e-6 and y <= kappa**2/4 and d*(kappa**2/2-y) >= kappa**2*d/4 and al > L \
                     and N**(-8/delta**4) < math.exp(-L)
                # with the coarser alpha = 8 delta^-4 log N of the text the weaker hypothesis would NOT be enough:
                coarse = F/(4*d)*(math.exp(al)-1) > kappa**2/4
                if not (ok and coarse): bad += 1; print('FAIL', N, delta, kappa, d, y, ex)
print('cases', n, 'failures', bad)
