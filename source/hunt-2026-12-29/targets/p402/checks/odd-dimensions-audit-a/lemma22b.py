# Lemma 2.2, second test: maximise V_x V_q subject to rho <= rho0 (penalised hill climbing from the linked-sphere
# configurations), for rho0 = 1e-1..1e-4.  Lemma predicts max(V_x V_q) = O(rho0).
# Control: the same with n too small (2p < d), where the linked spheres give V_x V_q ~ 1 at rho = 0.
import numpy as np, math, sys
from lemma22 import rho_V, linked_conf, random_conf, rng

def climb_pen(X, Q, rho0, it):
    r, a, b = rho_V(X, Q)
    f = lambda t: math.log(max(t[1] * t[2], 1e-300)) - 40 * max(0.0, math.log(max(t[0], 1e-300) / rho0))
    best = f((r, a, b)); X0, Q0 = X, Q
    for k in range(it):
        s = 10 ** rng.uniform(-6, -0.5)
        X1 = X + s * rng.normal(size=X.shape) * (rng.random(X.shape) < 0.3)
        Q1 = Q + s * rng.normal(size=Q.shape) * (rng.random(Q.shape) < 0.3)
        t = rho_V(X1, Q1)
        if t is None: continue
        val = f(t)
        if val > best: X, Q, best = X1, Q1, val
    return X, Q

def run(d, p, label, it=8000, reps=2):
    N = p + 2
    for rho0 in (1e-1, 1e-2, 1e-3, 1e-4):
        top = (0, None)
        for s1 in range(0, d):
            for rep in range(reps):
                X, Q = linked_conf(d, N, s1, rho0 / 10)
                X, Q = climb_pen(X, Q, rho0, it)
                r, a, b = rho_V(X, Q)
                if r <= 1.05 * rho0 and a * b > top[0]: top = (a * b, s1, r, a, b)
        print(f"{label} d={d} p={p}: rho<= {rho0:g}: max V_x V_q = {top[0]:.4g}  ratio/rho0 = {top[0]/rho0:.4g}  (s1={top[1]}, Vx={top[3]:.3g}, Vq={top[4]:.3g})")
        sys.stdout.flush()

if __name__ == "__main__":
    for d in range(2, 7):
        run(d, (d + 1) // 2, "LEMMA  ")
    for d in (3, 5):
        run(d, (d - 1) // 2, "CONTROL")
