#!/usr/bin/env python3
"""Numerical test of the proof of Theorem 3: psi with |psi| = 1 only on the lower half circle.
psi = F of num_prop21.py (conformal map onto a disc cut by a chord), f with zeros in D and on T.
Checks:  b a(z^j) -> f(zeta_0) z^j ;  sup_u int |V(u,eta)| P_w dm <= ||V||_1 for EVERY w (Littlewood), also when |eta|<1 on most of T."""
import numpy as np
N = 2**20
t = 2*np.pi*(np.arange(N)+0.5)/N
z = np.exp(1j*t)
th1 = np.pi/5; p = np.exp(1j*th1); al = (np.pi-th1)/np.pi

def psi_of(z):
    x = 1j*(1+z)/(1-z)
    r = np.abs(x); a = np.angle(x)
    a = np.where(a < -1e-9, a+2*np.pi, a); a = np.clip(a, 0, np.pi)
    xi = np.exp(1j*th1)*r**al*np.exp(1j*al*a)
    return (p-np.conj(p)*xi)/(1-xi)

psi = psi_of(z)
E = t > np.pi
f = lambda z: (z-0.4j)*(1-z)*(2+z**3)/4
V = lambda l, k: 1.0 if abs(l) <= k else 2-abs(l)/k
us = np.exp(2j*np.pi*np.arange(32)/32)
def L1V(k):
    M = 2**14; x = np.exp(2j*np.pi*np.arange(M)/M)
    return np.abs(sum(V(l, k)*x**l for l in range(-2*k, 2*k+1))).mean()

for k in (1, 3, 6):
    print("k", k, "||V||_1 =", L1V(k))
    for zeta0, name in ((np.exp(1j*4.4), "zeta0 in E"), (np.exp(1j*1.3), "zeta0 not in E")):
        for r in (0.5, 0.9, 0.99, 0.999, 0.9998):
            w = r*zeta0
            P = (1-r*r)/np.abs(z-w)**2
            pw = psi_of(np.array([w]))[0]
            eta = (psi-pw)/(1-np.conj(pw)*psi)
            assert abs((eta*P).mean()) < 1e-6*1/(1-r), (eta*P).mean()
            # matrix of b a
            M = np.array([[V(l, k)*(f(z)*eta**j*np.conj(eta)**l*P).mean() for j in range(k+1)] for l in range(2*k+1)])
            T = np.zeros_like(M)
            for j in range(k+1): T[j, j] = f(zeta0)
            err = np.abs(M-T).sum()
            nb = max((np.abs(sum(V(l, k)*u**l*np.conj(eta)**l for l in range(0, 2*k+1)) + sum(V(l, k)*u**(-l)*eta**l for l in range(1, 2*k+1)))*P).mean() for u in us)
            print(f"  {name} r={r}: |psi(w)|={abs(pw):.5f} harm.meas.(T-E)={(P*(~E)).mean():.2e}  err={err:.3e}  norm bound b={nb:.4f}")
