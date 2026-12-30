"""Audit A, test 4: the four-matrix step in the proof of Proposition 11.
Claim: V a line, W a plane in R^3, y_1,y_1',y_2,y_2' in CO(3) with norms in [1/2,2], | ||y_i||-||y_i'|| | >= rho0, and
   ||P_V y y~ P_W - c|| <= eps for the four products (y in {y_1,y_1'}, y~ in {y_2,y_2'})   ==>   ||c|| <= C eps / rho0^2.
We maximise  R = ||c|| rho0^2 / eps  by random restarts + Nelder-Mead/BFGS on a smooth surrogate; R must stay bounded as rho0 -> 0.
Second part: if dim W = 1 (dim V + dim W = 2) there is an exact counterexample with eps = 0, c != 0."""
import numpy as np
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation as Rot

e1 = np.array([1., 0, 0])


def vals(p, rho0):
    # a = y_1^T e1, a' = y_1'^T e1 (vectors of length |y|); B = y_2|_W, B' = y_2'|_W (conformal 3x2 matrices)
    n1 = 1 + .5 * np.tanh(p[12]) * .5; n1p = n1 + rho0 * (1 + p[13] ** 2)
    n2 = 1 + .5 * np.tanh(p[14]) * .5; n2p = n2 + rho0 * (1 + p[15] ** 2)
    a = n1 * Rot.from_rotvec(p[0:3]).as_matrix()[0]; ap = n1p * Rot.from_rotvec(p[3:6]).as_matrix()[0]
    B = n2 * Rot.from_rotvec(p[6:9]).as_matrix()[:, :2]; Bp = n2p * Rot.from_rotvec(p[9:12]).as_matrix()[:, :2]
    return np.array([a @ B, ap @ B, a @ Bp, ap @ Bp])


def obj(p, rho0):
    v = vals(p, rho0); c = v.mean(0); eps = np.sqrt(((v - c) ** 2).sum(1)).max()
    return -np.log(np.linalg.norm(c) + 1e-300) + np.log(eps + 1e-300)


if __name__ == '__main__':
    rng = np.random.default_rng(1)
    for rho0 in (.3, .1, .03, .01):
        best = -np.inf
        for _ in range(60):
            p = rng.normal(size=16); p[3:6] = p[0:3] + rho0 * rng.normal(size=3) * rng.choice([1, 10]); p[9:12] = p[6:9] + rho0 * rng.normal(size=3) * rng.choice([1, 10])
            for _ in range(3):
                p = minimize(obj, p, args=(rho0,), method='Nelder-Mead', options=dict(maxiter=6000, maxfev=6000, xatol=1e-10, fatol=1e-10, adaptive=True)).x
            best = max(best, np.exp(-obj(p, rho0)))
        print(f'rho0={rho0:5.2f}: max |c|/eps = {best:12.4g}, times rho0^2 = {best*rho0**2:.3f}, times rho0 = {best*rho0:.3f}')
    a, ap = np.array([1., 0, 0]), np.array([1., 1, 0]); b, bp = np.array([1., 0, 0]), np.array([1., 0, 1])
    print('dim W=1: values', a @ b, ap @ b, a @ bp, ap @ bp, ' |a|,|a\'|,|b|,|b\'| =', *[round(float(np.linalg.norm(x)), 3) for x in (a, ap, b, bp)], '-> all equal 1 although the norms differ: the step needs dim V+dim W=3')
