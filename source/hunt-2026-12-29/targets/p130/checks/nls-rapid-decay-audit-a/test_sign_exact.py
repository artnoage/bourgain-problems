"""Sign conventions: V = -L on (b,pi), 0 on (0,b), b = 3 pi/4, L = 400. Exact eigenfunctions with psi'(0) > 0 (30 digits).
This checks part (ii) of test_misc.py, where the values near x = 0 are below double precision for the lowest modes."""
from mpmath import mp, mpf, pi, sqrt, sinh, cosh, sin, cos, findroot, quad, coth, cot, sign
mp.dps = 30
L = mpf(400); b = 3*pi/4; d = pi-b
def phi(lam, x):      # solution with phi(0)=0, phi'(0)=1
    if lam < 0:
        k = sqrt(-lam); S, C = sinh(k*b)/k, cosh(k*b)
        if x <= b: return sinh(k*x)/k
    else:
        k = sqrt(lam); S, C = sin(k*b)/k, cos(k*b)
        if x <= b: return sin(k*x)/k
    w = sqrt(lam+L)
    return S*cos(w*(x-b))+C/w*sin(w*(x-b))
f = lambda lam: phi(lam, pi)
# find the first eight zeros of f by a sign scan
ev = []; lam = -L+mpf('0.01'); step = mpf('0.5'); fa = f(lam)
while len(ev) < 8:
    fb = f(lam+step)
    if fa*fb < 0: ev.append(findroot(f, (lam, lam+step), solver='anderson', tol=1e-20))
    lam += step; fa = fb
out = []
for j, l in enumerate(ev, 1):
    nrm = sqrt(quad(lambda x: phi(l, x)**2, [0, b/2, b, b+d/2, pi]))
    out.append(quad(lambda x: phi(l, x)*sin(j*x), [0, b/2, b, b+d/2, pi])/nrm)
print("eigenvalues:", [mp.nstr(e, 8) for e in ev])
print("int psi_j sin(jx) dx, psi_j'(0)>0, j=1..8:", [mp.nstr(o, 4) for o in out])
