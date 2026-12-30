#!/usr/bin/env python3
"""Illustration for Part 3, Section 15.  NOT USED IN THE PROOF (floating point, needs numpy and scipy).

Reduced model on the space V_1 of (15.14) with the coordinates q=(z,y_0,...,y_m), y_{m+1}=0:
    H = |p|^2/2 - w * sum_j (1-cos A_j)(1-cos B_j),   A_j = y_{j+1}-y_j,  B_j = y_{j+1}+y_j-2^{-j}z,
with the Euclidean structure (15.15).  This is the slow system of 15.4 with Q=0, equal strengths w_j=w and
constant coefficients.  The Jacobi length  int sqrt(2(E-V)) |dq|,  E=1/8, is minimized over all curves y=y(z)
from g_0 to g_{N+1} (polygon of 15.6), by Newton's method from the polygon.  The minimizer is an orbit.  Output:
the deviation xi_i of the orbit from the corners g_i of the polygon, and the momentum of the mode 38 along the
orbit, compared with the prediction mu_i * 2 theta_1(x_i) of (D4) and Lemma 15.6(b).

usage: python3 illustration_network.py m w dz     (for example 3 0.05 0.3; 5 0.05 0.4 takes about 15 seconds)
"""
import sys
import numpy as np
from scipy.linalg import solveh_banded

m = int(sys.argv[1]) if len(sys.argv) > 1 else 3
w = float(sys.argv[2]) if len(sys.argv) > 2 else 0.05
dz = float(sys.argv[3]) if len(sys.argv) > 3 else 0.3
E, N, d = 0.125, 2**(m-1), m+1

LA, LB, M = np.zeros((m+1, m+2)), np.zeros((m+1, m+2)), np.zeros((m+2, m+2))
for j in range(m+1):
    if j < m:
        LA[j, j+2] += 1
        LB[j, j+2] += 1
        M[j+2, j+2] += 10
    LA[j, j+1] -= 1
    LB[j, j+1] += 1
    LB[j, 0] -= 2.0**(-j)
    M += 10*(np.outer(LA[j], LA[j]) + np.outer(LB[j], LB[j]))
    M[0, 0] += 10*4.0**(-j)


def theta(x):
    t = [x]
    for j in range(m):
        t.append(min(t[-1], 2.0**(-j)-t[-1]))
    return np.array(t)


per = int(round(2*np.pi*2**m/dz))          # grid points on one edge
h = 2*np.pi*2**m/per
Y = [np.zeros(d)]
for i in range(N+1):
    y0 = Y[-1]
    Y += [y0 + theta(i*2.0**(-m))*h*s for s in range(1, per+1)]
Y = np.array(Y)
n = len(Y)
z = h*np.arange(n)
print("m=%d  N=%d turns  w=%g  %d unknowns" % (m, N, w, (n-2)*d))


def functional(Y, second):
    """discrete Jacobi length, its gradient and the blocks of its Hessian"""
    q = np.column_stack([z, Y])
    qb, dd = 0.5*(q[1:]+q[:-1]), q[1:]-q[:-1]
    A, B = qb@LA.T, qb@LB.T
    ca, sa, cb, sb = np.cos(A), np.sin(A), np.cos(B), np.sin(B)
    V = -w*np.sum((1-ca)*(1-cb), 1)
    phi, Md = np.sqrt(2*(E-V)), dd@M
    ln = np.sqrt(np.sum(Md*dd, 1))
    S = np.sum(phi*ln)
    if not second:
        return S
    gV = -w*((sa*(1-cb))@LA + ((1-ca)*sb)@LB)
    gp, u = -gV/phi[:, None], Md/ln[:, None]
    g1 = 0.5*ln[:, None]*gp + phi[:, None]*u
    g0 = 0.5*ln[:, None]*gp - phi[:, None]*u
    HV = -w*(np.einsum('kj,ja,jb->kab', ca*(1-cb), LA, LA) + np.einsum('kj,ja,jb->kab', (1-ca)*cb, LB, LB)
             + np.einsum('kj,ja,jb->kab', sa*sb, LA, LB) + np.einsum('kj,ja,jb->kab', sa*sb, LB, LA))
    Hp = -HV/phi[:, None, None] - np.einsum('ka,kb->kab', gp, gp)/phi[:, None, None]
    P = 0.25*ln[:, None, None]*Hp
    X = 0.5*np.einsum('ka,kb->kab', gp, u)
    R = phi[:, None, None]*(M[None]-np.einsum('ka,kb->kab', u, u))/ln[:, None, None]
    XT = np.swapaxes(X, 1, 2)
    g = (g1[:-1]+g0[1:])[:, 1:]
    D = ((P+X+XT+R)[:-1] + (P-X-XT+R)[1:])[:, 1:, 1:]
    O = (P+X-XT-R)[1:-1, 1:, 1:]
    ab = np.zeros((2*d, (n-2)*d))
    for a in range(d):
        for b in range(d):
            if b >= a:
                ab[b-a, a::d] += D[:, b, a]
            ab[d+b-a, a:(n-3)*d:d] += O[:, a, b]
    return S, g, ab


mu = 1e-2
S, g, ab = functional(Y, True)
S0 = S
for it in range(200):
    while True:
        ab2 = ab.copy()
        ab2[0] += mu
        try:
            st = solveh_banded(ab2, -g.ravel(), lower=True).reshape(n-2, d)
        except np.linalg.LinAlgError:
            mu = max(4*mu, 1e-6)
            continue
        Yn = Y.copy()
        Yn[1:-1] += min(1, 0.5/np.abs(st).max())*st
        if functional(Yn, False) <= S*(1+1e-10):
            break
        mu = max(4*mu, 1e-6)
    Y, mu = Yn, (mu/5 if mu > 1e-9 else 0.0)
    S, g, ab = functional(Y, True)
    if np.abs(g).max() < 1e-10:
        break
print("Newton steps %d, gradient %.1e, length minus length of the polygon %.4f" % (it+1, np.abs(g).max(), S-S0))
try:
    solveh_banded(ab, np.zeros((n-2)*d), lower=True)
    print("second variation positive definite: yes (strict local minimum)")
except np.linalg.LinAlgError:
    print("second variation positive definite: NO")

corner = [np.zeros(d)]
for i in range(N+1):
    corner.append(corner[-1] + theta(i*2.0**(-m))*2*np.pi*2**m)
dev = [np.abs(Y[i*per]-corner[i]).max() for i in range(N+2)]
print("|y(xi_i)|_infinity at the corners, max = %.3f:" % max(dev), np.round(dev, 3))
q = np.column_stack([z, Y])
dd, qb = q[1:]-q[:-1], 0.5*(q[1:]+q[:-1])
V = -w*np.sum((1-np.cos(qb@LA.T))*(1-np.cos(qb@LB.T)), 1)
p = dd/np.sqrt(np.sum((dd@M)*dd, 1))[:, None]*np.sqrt(2*(E-V))[:, None]
mid = [int((i+0.5)*per) for i in range(N+1)]
pred = []
for i in range(N+1):
    v = np.r_[1, theta(i*2.0**(-m))]
    pred.append(2*v[2]*0.5/np.sqrt(v@M@v))
print("momentum of the mode 38 in the middle of the edges:", np.round(2*p[mid, 2], 4))
print("prediction mu_i * 2 theta_1(x_i)                  :", np.round(pred, 4))
