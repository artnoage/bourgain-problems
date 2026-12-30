# 50-digit test of the chain (1)-(3) of Section 4 of the report on full random passive matrices (not on the reduced cluster form).
# Not part of any proof.
import random
from mpmath import mp, mpf, mpc, matrix, sqrt, nstr

mp.dps = 50
random.seed(41)
R = lambda a=-2, b=2: mpf(random.randint(0, 10**12))/10**12*(b-a)+a

err_id = err_adm = mpf(0)
worst_w = worst_disp = mpf(-10)
cases = 0
for trial in range(120):
    n = random.randint(6, 9)
    w = mpf(random.choice(['0.2', '0.02', '0.002']))
    sig = mpf(10)**(-random.randint(1, 8))
    A = matrix(n, n)
    for i in range(n):
        for j in range(i):
            if j == i-1 or random.random() < .35:
                A[i, j] = A[j, i] = 1
    root, y = 0, n-1
    d = [mpc(R(), 0) for _ in range(n)]
    d[root] = mpc(R(), -sig)
    for i in range(1, n-1):
        t = random.random()
        if t < .3:
            d[i] = mpc(R(), -w)
        elif t < .5:
            d[i] = mpc(R(), -R(0, 1))
    z = mpc(R(), -w)

    def G(v):
        L = A.copy()
        for i in range(n):
            L[i, i] = d[i]
        L[y, y] = v
        return L**-1
    Gs = G(z)
    gs, us = sig*Gs[root, root], sqrt(sig)*Gs[y, root]
    # (1.1) for the column y: |u_*|^2 <= x - w x^2 <= 1/(4w), x = |G_yy(z)|
    x = abs(Gs[y, y])
    worst_w = max(worst_w, abs(us)**2-(x-w*x**2), abs(us)**2-1/(4*w))
    for _ in range(5):
        v = z.real+w*R(-1, 1)*mpf(10)**random.randint(-3, 3)
        Gv = G(v)
        g, u = sig*Gv[root, root], sqrt(sig)*Gv[y, root]
        # (1): g(v)-g_* = -(v-z) u_* u(v)
        rhs = -(v-z)*us*u
        err_id = max(err_id, abs(g-gs-rhs)/max(abs(rhs), mpf(10)**-40))
        # (3): |g(v)-g_*| >= d/(2(2 sigma + d)) if |q_*| <= 2 sigma, d = |q(v)-q_*|; in general |g-g_*| = sigma d/(|q||q_*|)
        q, qs = 1/Gv[root, root], 1/Gs[root, root]
        dd = abs(q-qs)
        err_adm = max(err_adm, abs(abs(g-gs)*abs(q)*abs(qs)/(sig*dd)-1) if dd > mpf(10)**-30 else mpf(0))
        if abs(qs) <= 2*sig:
            worst_disp = max(worst_disp, dd/(2*(2*sig+dd))-abs(g-gs))
        cases += 1
print('cases', cases)
print('identity (1), relative error to |g(v)-g_*|: %s' % nstr(err_id, 3))
print('|g-g_*| = sigma d/(|q||q_*|), relative error: %s' % nstr(err_adm, 3))
print('max of |u_*|^2-(x-w x^2) and |u_*|^2-1/(4w) (must be <= 0): %s' % nstr(worst_w, 3))
print('max of d/(2(2 sigma+d))-|g-g_*| where |q_*|<=2 sigma (must be <= 0; -10 = no such case): %s' % nstr(worst_disp, 3))
