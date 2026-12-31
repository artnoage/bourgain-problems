#!/usr/bin/env python3
"""One step of Section 6 for a toy Hamiltonian with the resonant index {0,4,5 | 1,2,6}  (sum 9, squares 41).

 H = h(I) + R,   h = sum j^2 I_j - (b/2) sum I_j^2 + (1/2) sum T_ij I_i I_j,   R = 2 Re( c * ub_0 ub_4 ub_5 u_1 u_2 u_6 ) * (1 + g.I)
 F = R_k/(i k.dh) + R_{-k}/(-i k.dh)                                    (6.10)
 flow of F:  i du/dt = dF/d(ubar)                                         (4.6)
We check with 40 digits
   (1) (h + R) o Phi - h  = E,  E = int_0^1 t {R,F} o phi^t dt            (my exact formula for (6.12) if Y = R)
   (2) E = O(R^2/divisor * ...) : ratio E/eps^4 converges, whereas R ~ eps^3
   (3) {h,F} = -R  numerically
"""
from mpmath import mp, mpf, mpc, matrix
import random

mp.dps = 40
modes = [0, 4, 5, 1, 2, 6]
k = {0: 1, 4: 1, 5: 1, 1: -1, 2: -1, 6: -1}       # index: ubar has index +1
assert sum(k.values()) == 0 and sum(j*k[j] for j in modes) == 0 and sum(j*j*k[j] for j in modes) == 0
b = mpf(1)
rng = random.Random(3)
T = {(i, j): mpf(rng.uniform(-1, 1))/50/max(1, abs(i), abs(j)) for i in modes for j in modes}
T = {(i, j): (T[(i, j)]+T[(j, i)])/2 for i in modes for j in modes}
gg = {j: mpf(rng.uniform(-1, 1)) for j in modes}
c0 = mpc('0.7', '0.4')


def I(u):
    return {j: (u[j]*u[j].conjugate()).real for j in modes}


def h(u):
    A = I(u)
    return sum(j*j*A[j] for j in modes)-b/2*sum(A[j]**2 for j in modes)+sum(T[(i, j)]*A[i]*A[j] for i in modes for j in modes)/2


def omega(A):
    return {j: j*j-b*A[j]+sum(T[(i, j)]*A[i] for i in modes) for j in modes}


def div(A):
    om = omega(A)
    return sum(k[j]*om[j] for j in modes)


def mono(u):
    """monomial of index k: ubar_0 ubar_4 ubar_5 u_1 u_2 u_6"""
    p = mpc(1)
    for j in modes:
        p *= u[j].conjugate() if k[j] > 0 else u[j]
    return p


def Rk(u):
    A = I(u)
    return c0*mono(u)*(1+sum(gg[j]*A[j] for j in modes))


def R(u):
    return 2*Rk(u).real


def F(u):
    A = I(u)
    z = Rk(u)/(mpc(0, 1)*div(A))
    return 2*z.real


def grad_bar(func_parts, u):
    raise NotImplementedError


def dF_dubar(u):
    """dF/d ubar_j for F = f + conj(f), f = Rk/(i D):  dF/dubar = df/dubar + conj(df/du)"""
    A = I(u)
    D = div(A)
    pre = 1+sum(gg[j]*A[j] for j in modes)
    m = mono(u)
    f = c0*m*pre/(mpc(0, 1)*D)
    out = {}
    for j in modes:
        dA = c0*m*gg[j]/(mpc(0, 1)*D)-f/D*(sum(k[i]*T[(i, j)] for i in modes)-b*k[j])   # d/dI_j of the coefficient
        dbar = dA*u[j]
        du = dA*u[j].conjugate()
        if k[j] > 0:
            dbar += f/u[j].conjugate()
        else:
            du += f/u[j]
        out[j] = dbar+du.conjugate()
    return out


def dG_dubar_num(G, u, j, eps):
    """numerical Wirtinger derivative of a real function"""
    e = eps
    def sh(dx):
        v = dict(u)
        v[j] = v[j]+dx
        return G(v)
    gx = (sh(e)-sh(-e))/(2*e)
    gy = (sh(mpc(0, e))-sh(mpc(0, -e)))/(2*e)
    return (gx+mpc(0, 1)*gy)/2


def bracket(G, u, size):
    """{G,F} = sum_j -i ( dG/du dF/dubar - dG/dubar dF/du ) = 2 Im( dG/du * dF/dubar ) for real G, F"""
    dF = dF_dubar(u)
    s = mpf(0)
    for j in modes:
        gb = dG_dubar_num(G, u, j, size*mpf(10)**(-12))
        s += 2*(gb.conjugate()*dF[j]).imag
    return s


def rk4_flow(u, n=60, t1=mpf(1), rec=None):
    """du/dt = -i dF/dubar"""
    hh = t1/n
    v = dict(u)
    path = [dict(v)]
    def f(w):
        d = dF_dubar(w)
        return {j: -mpc(0, 1)*d[j] for j in modes}
    for _ in range(n):
        k1 = f(v)
        k2 = f({j: v[j]+hh/2*k1[j] for j in modes})
        k3 = f({j: v[j]+hh/2*k2[j] for j in modes})
        k4 = f({j: v[j]+hh*k3[j] for j in modes})
        v = {j: v[j]+hh/6*(k1[j]+2*k2[j]+2*k3[j]+k4[j]) for j in modes}
        path.append(dict(v))
    return v, path


ph = {j: mpf(rng.uniform(0, 6.28)) for j in modes}
am = {j: mpf(rng.uniform(0.5, 1)) for j in modes}
print("  eps        R/eps^3        {h,F}/R      E/eps^4        (int t{R,F}o phi dt)/E     max|displacement|/sqrt(eps)")
for e in range(2, 9):
    eps = mpf(10)**(-e)
    u = {j: mp.sqrt(eps*am[j])*mp.expj(-ph[j]) for j in modes}
    n = 20
    v, path = rk4_flow(u, n)
    E = (h(v)+R(v))-h(u)
    hF = bracket(h, u, mp.sqrt(eps))
    # Simpson for int_0^1 t {R,F}(phi^t u) dt
    vals = [mpf(i)/n*bracket(R, path[i], mp.sqrt(eps)) for i in range(n+1)]
    simp = (vals[0]+vals[-1]+4*sum(vals[1:-1:2])+2*sum(vals[2:-1:2]))/(3*n)
    disp = max(abs(v[j]-u[j]) for j in modes)/mp.sqrt(eps)
    print("  1e-%d  %14s  %12s  %14s  %18s   %s" % (e, mp.nstr(R(u)/eps**3, 8), mp.nstr(hF/R(u), 12), mp.nstr(E/eps**4, 8), mp.nstr(simp/E, 12), mp.nstr(disp, 4)))
