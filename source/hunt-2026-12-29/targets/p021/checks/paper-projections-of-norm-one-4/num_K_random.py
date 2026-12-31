# Check of the inequality (*) of the second derivation A at random points (illustration, not proof; 40 digits).
# K = 28|y| + v ;  claim: Levi(K) - |y| R^4/|z|^6 n n^T - (I - n n^T)/(4|y|) >= 0   (all d, no special coordinates)
import sympy as sp, mpmath as mp, random
mp.mp.dps = 40
random.seed(7)
for d in (2, 3, 4):
    xs = sp.symbols('x0:%d' % d, real=True); ys = sp.symbols('y0:%d' % d, real=True)
    X2 = sum(t**2 for t in xs); Y2 = sum(t**2 for t in ys); XY = sum(a*b for a, b in zip(xs, ys))
    K = 28*sp.sqrt(Y2) - (X2*Y2 - XY**2)/(sp.sqrt(Y2)*(X2 + Y2))
    H = [[None]*d for _ in range(d)]
    for j in range(d):
        for k in range(d):
            H[j][k] = (sp.diff(K, xs[j], xs[k]) + sp.diff(K, ys[j], ys[k])
                       + sp.I*(sp.diff(K, xs[j], ys[k]) - sp.diff(K, ys[j], xs[k])))/4
    f = sp.lambdify(list(xs) + list(ys), H, 'mpmath')
    worst = mp.inf; worstU = mp.inf
    for trial in range(400):
        sx = mp.mpf(10)**random.uniform(-3, 3)
        x = [sx*mp.mpf(random.gauss(0, 1)) for _ in range(d)]
        y = [mp.mpf(random.gauss(0, 1)) for _ in range(d)]
        if trial % 4 == 0:   # points of U: x nearly orthogonal to y and of comparable size
            c = sum(a*b for a, b in zip(x, y))/sum(b*b for b in y)
            x = [a - c*b for a, b in zip(x, y)]
            nx = mp.sqrt(sum(a*a for a in x)); ny = mp.sqrt(sum(b*b for b in y))
            q0 = mp.mpf(random.uniform(0.6, 1.6)); x = [a*q0*ny/nx for a in x]
        ny = mp.sqrt(sum(b*b for b in y)); z2 = sum(a*a for a in x) + ny**2
        n = [b/ny for b in y]; xn = sum(a*b for a, b in zip(x, n))
        R2 = sum((a - xn*b)**2 for a, b in zip(x, n))
        L = mp.matrix(f(*x, *y))
        M = mp.matrix(d, d)
        for j in range(d):
            for k in range(d):
                nn = n[j]*n[k]
                M[j, k] = L[j, k] - ny*R2**2/z2**3*nn - ((1 if j == k else 0) - nn)/(4*ny)
        e = min(mp.eighe(M, eigvals_only=True))*mp.sqrt(z2)
        worst = min(worst, e)
        zz = abs(sum((mp.mpc(a, b))**2 for a, b in zip(x, y)))/z2
        if mp.mpf(1)/4 <= zz <= mp.mpf(1)/2:
            eU = min(mp.eighe(L, eigvals_only=True))*mp.sqrt(z2)
            worstU = min(worstU, eU)
    print('d=%d  smallest eigenvalue of |z|*(Levi(K) - bound): %s ;  in U smallest eigenvalue of |z|*Levi(K): %s ; claimed lower bound (sqrt3/4)^5 = %s'
          % (d, mp.nstr(worst, 6), mp.nstr(worstU, 6), mp.nstr((mp.sqrt(3)/4)**5, 6)), flush=True)
