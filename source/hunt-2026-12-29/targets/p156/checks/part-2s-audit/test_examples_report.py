# Checks of two examples used in AUDIT.md (not part of any proof).
from mpmath import mp, mpf, mpc, cos, sin, cosh, pi, sqrt, findroot
import numpy as np
mp.dps = 30

# Example 1: complex exceptional lines x = +-i*alpha close to the real plane, Sigma nonempty, 0 not in Sigma
al = mpf('0.03')
v = lambda x, y: (cos(2*pi*x) - cosh(2*pi*al))*(2 + sin(2*pi*x)*cos(2*pi*y))
print('max |v| on x = i alpha       :', max(abs(v(mpc(0, al), mpf(t)/50)) for t in range(50)))
print('v on x=0 (constant)          :', v(0, mpf('0.1')), v(0, mpf('0.37')))
print('v on x=1/2 (constant)        :', v(mpf(1)/2, mpf('0.1')), v(mpf(1)/2, mpf('0.37')))
g = np.linspace(0, 1, 401)
X, Y = np.meshgrid(g, g)
V = (np.cos(2*np.pi*X) - np.cosh(2*np.pi*float(al)))*(2 + np.sin(2*np.pi*X)*np.cos(2*np.pi*Y))
print('max of v on the real torus   :', V.max(), '(negative, so 0 is not a value of v, 0 not in Sigma)')

# Example 2: v = cos 2 pi x + cos 2 pi y, Q = (x-1/2)^2 - y^2 - e/(2 pi^2).
# On {v=e} near (1/2,0): Q = (e/6)((x-1/2)^2+y^2)(1+o(1)); measure of {y: |Q|<=delta} ~ (delta/e)^(1/2) for C e^2 <= delta <= e
def Xof(y, e):                       # X = x-1/2 >= 0 on v = e
    c = np.cos(2*np.pi*y) - e        # cos 2 pi X = cos 2 pi y - e
    return np.arccos(np.clip(c, -1, 1))/(2*np.pi)
for e in (1e-2, 1e-3, 1e-4, 1e-5):
    y = np.linspace(-0.1, 0.1, 2000001)
    X = Xof(y, e)
    Q = X**2 - y**2 - e/(2*np.pi**2)
    r = np.median(Q[np.abs(y) > 0.01]/(e/6*(X**2 + y**2)[np.abs(y) > 0.01]))
    out = []
    for de in (e**2*10, e**1.5, e*1e-1 if e*1e-1 > 10*e**2 else e**1.5):
        meas = (np.abs(Q) <= de).mean()*0.2
        out.append('delta=%.1e: measure/(delta/e)^(1/2) = %.3f' % (de, meas/np.sqrt(de/e)))
    print('e=%.0e  median Q/((e/6)(X^2+y^2)) = %.4f ;' % (e, r), ' ; '.join(out))
