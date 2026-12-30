"""
Experiment K (exact algebraic check + numerics).  v2(x) = E0 - v1(x+c), theta2 = theta1 - c, U(n) = u(n1-n2):
  Psi(n1,n2) = (-1)^{n2} 1(n1=n2) solves H Psi = (E0+u(0)) Psi on Z^2, for every omega, lambda, theta1.
Case minus: v2(x) = E0 - v1(-x+c), theta2 = c - theta1, U = 0: Psi(n1,n2) = (-1)^{n2} 1(n1=-n2) solves H Psi = E0 Psi.
"""
import numpy as np
rng = np.random.default_rng(3); tp = 2*np.pi
def test(v1, v2, th1, th2, om, U, Psi, E, R=30):
    r = 0
    for n1 in range(-R, R+1):
        for n2 in range(-R, R+1):
            h = Psi(n1+1, n2)+Psi(n1-1, n2)+Psi(n1, n2+1)+Psi(n1, n2-1)+(v1(th1+n1*om)+v2(th2+n2*om)+U(n1, n2)-E)*Psi(n1, n2); r = max(r, abs(h))
    return r
for _ in range(3):
    lam, om, th, c, E0 = rng.uniform(1, 4), rng.uniform(), rng.uniform(), rng.uniform(), rng.uniform(-1, 1); u = dict(zip(range(-3, 4), rng.uniform(-.2, .2, 7)))
    v1 = lambda x: 2*lam*(np.cos(tp*x)+.2*np.cos(2*tp*x+1.1)); U = lambda a, b: u.get(a-b, 0.0)
    print("plus : residual %.1e" % test(v1, lambda x: E0-v1(x+c), th, th-c, om, U, lambda a, b: (-1.0)**b*(a == b), E0+u[0]),
          " minus: residual %.1e" % test(v1, lambda x: E0-v1(-x+c), th, c-th, om, lambda a, b: 0.0, lambda a, b: (-1.0)**b*(a == -b), E0))
lam, om, th = 2.0, (np.sqrt(5)-1)/2, .1234; amo = lambda x: 2*lam*np.cos(tp*x)
print("almost Mathieu, lambda1=lambda2=2, theta2=theta1+1/2, U=u*1(n1=n2), u=0.05, E=u: residual %.1e" % test(amo, amo, th, th+.5, om, lambda a, b: .05*(a == b), lambda a, b: (-1.0)**b*(a == b), .05))
