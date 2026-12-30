"""
Cheap numerical test of the mechanism of Lemma 8.5 in the model with one slow variable
(m(varpi)=1, A constant, no locks):

  B^+(X0) = inf int_0^infty [ (X' - rho)^2/2 + q'^2/40 + mu (1 + nu A cos(2 k X)) sin^2 q ] ds,
            q(0)=pi/2, q(infty)=pi, X(0)=X0.

(For Hamiltonians |p|^2/2 - W(x) on the level E = rho^2/2 this is the excess of the Jacobi length.)
Prediction for slow phases (2 k rho << sqrt(40 mu)): B^+(X0) = S(f)/2 with f = A cos(2 k X0),
S(f) = 2 sqrt(mu (1+nu f)/10).  For fast phases the dependence on X0 disappears.
Numerical evidence only.
"""
import numpy as np
from scipy.optimize import minimize

mu, A, rho = 1.0, 2.0, 1.0 / 16
om = np.sqrt(40 * mu)


def B(X0, k, nu, T=2.6, n=1500):
    h = T / n

    def unpack(z):
        X = np.concatenate([[X0], z[:n]])            # free end for X
        q = np.concatenate([[np.pi / 2], z[n:], [np.pi]])
        return X, q

    def fun(z):
        X, q = unpack(z)
        dX, dq = np.diff(X) / h - rho, np.diff(q) / h
        Xm, qm = (X[1:] + X[:-1]) / 2, (q[1:] + q[:-1]) / 2
        W = mu * (1 + nu * A * np.cos(2 * k * Xm)) * np.sin(qm) ** 2
        val = h * np.sum(dX ** 2 / 2 + dq ** 2 / 40 + W)
        WX = -mu * nu * A * 2 * k * np.sin(2 * k * Xm) * np.sin(qm) ** 2
        Wq = mu * (1 + nu * A * np.cos(2 * k * Xm)) * np.sin(2 * qm)
        gX = np.zeros(n + 1)
        gq = np.zeros(n + 1)
        gX[1:] += dX + h * WX / 2
        gX[:-1] += -dX + h * WX / 2
        gq[1:] += dq / 20 + h * Wq / 2
        gq[:-1] += -dq / 20 + h * Wq / 2
        return val, np.concatenate([gX[1:], gq[1:-1]])

    s = np.linspace(0, T, n + 1)
    X = X0 + rho * s
    q = np.pi / 2 + (2 * np.arctan(np.exp(om * s)) - np.pi / 2)
    q[-1] = np.pi
    z0 = np.concatenate([X[1:], q[1:-1]])
    r = minimize(fun, z0, jac=True, method="L-BFGS-B", options=dict(maxiter=20000, maxfun=40000, ftol=1e-15, gtol=1e-11, maxcor=40))
    return r.fun


S = lambda f, nu: 2 * np.sqrt(mu * (1 + nu * f) / 10)
nu = 0.05
print("nu=%.3f, predicted amplitude (S(A)-S(-A))/2 = %.6f" % (nu, (S(A, nu) - S(-A, nu)) / 2))
for ratio in [0.01, 0.03, 0.1, 1.0, 3.0]:
    k = ratio * om / (2 * rho)                       # phase velocity / pendulum frequency = ratio
    vals = [B(X0, k, nu) for X0 in np.array([0, 0.25, 0.5, 0.75]) * np.pi / k]
    pred = [S(A * np.cos(2 * np.pi * t), nu) / 2 for t in (0, 0.25, 0.5, 0.75)]
    print("phase velocity/pendulum frequency = %-5g  B^+ =" % ratio, np.round(vals, 6), " slow-phase prediction", np.round(pred, 6),
          " amplitude %.6f" % (max(vals) - min(vals)))
