"""High precision numerics (orientation only): R(C_flat) from (1.3) with the closed form (6.2)."""
import mpmath as mp
mp.mp.dps = 25
# on w=e^{i phi}, omega=-iT, s=1+T^2+i0
def Fb(T):
    # 2F1 at s+i0
    s = mp.mpf(1)+T*T
    z = mp.mpc(s, 0)
    val = mp.hyp2f1(mp.mpf(1)/3, mp.mpf(2)/3, 1, mp.mpc(s, mp.mpf(10)**(-22)))
    return val
c = mp.gamma(mp.mpf(1)/3)
def P(T):
    return mp.sqrt(3)/2*mp.hyp2f1(mp.mpf(1)/3, mp.mpf(2)/3, 1, -T*T)
# check Im F = P(T)
for T in [mp.mpf('0.1'), mp.mpf(1), mp.mpf(3), mp.mpf(20)]:
    print("T=", T, "Im F=", mp.nstr(mp.im(Fb(T)), 12), "P=", mp.nstr(P(T), 12))
# Gamma on the arc:  Gamma = 1 - omega F - (1/3) int_omega^1 F d omega.
# use recursion coefficients to cross-check at an interior point
F, g = [mp.mpf(1)], [mp.mpf(0)]
at = lambda a, i: a[i] if i >= 0 else 0
for l in range(1, 4000):
    F.append((-((l-1)**2-2*(l-1)-mp.mpf(8)/9)*at(F, l-1)+((l-2)**2+2*(l-2)-mp.mpf(8)/9)*at(F, l-2)+(l-3)**2*at(F, l-3))/l**2)
    g.append((mp.mpf(4)/3*at(F, l-1)-l*F[l]+(l-2)*at(F, l-2)-2*(l-1)*at(g, l-1)-(l-2)*at(g, l-2))/l)
# variation of Re Gamma: Gamma(w=1-) and Gamma(-1)
# Abel sums
print("l*beta_l, l*|gamma_l| for l=10,100,1000,3999:", [(l, mp.nstr(l*F[l]/2, 8), mp.nstr(l*abs(g[l]), 8)) for l in (10, 100, 1000, 3999)])
print("bounds: sqrt3/pi =", mp.nstr(mp.sqrt(3)/mp.pi, 8), " 3/pi =", mp.nstr(3/mp.pi, 8))
# integrate Gamma along the arc by ODE dGamma/dT = i(2/3 F + T F')   from T=0:  Gamma(T=0)= 1-(1/3) int_0^1 F(omega) d omega
# int_0^1 F(1-om^2) d om = 2F1(1/3,2/3;3/2;1) = 3/2 (Gauss), so Gamma(w=1) = 1/2
print('check 3/2:', mp.hyp2f1(mp.mpf(1)/3, mp.mpf(2)/3, mp.mpf(3)/2, 1))
G0 = mp.mpf(1)/2
print("Gamma(w=1) =", mp.nstr(G0, 12))
# int_0^T F dT' : Gamma = 1 + iT F(T) - (1/3)[int_0^1 F domega] - (1/3) int_{-iT}^0 F domega ; domega=-i dT
def Gam(T, I):   # I = int_0^T F(T') dT'
    return 1+1j*T*Fb(T)-(1-G0)-(mp.mpc(0, 1)*I)/3
# integrate in phi with substitution T=tan(phi/2)
import numpy as np
mp.mp.dps = 15
# Use Gauss-Legendre on geometric panels in phi
def panels():
    pts = [0]+[mp.pi*mp.mpf(2)**(-k) for k in range(30, 0, -1)]
    pts2 = [mp.pi-mp.pi*mp.mpf(2)**(-k) for k in range(2, 24)]+[mp.pi]
    return sorted(set(pts+pts2))
xs, ws = np.polynomial.legendre.leggauss(12)
pp = panels()
I = mp.mpc(0); lastphi = mp.mpf(0)
R = mp.matrix(3, 3)
def cumulative(phi0, phi1, n=10):
    xx, ww = np.polynomial.legendre.leggauss(n)
    s = mp.mpc(0)
    for x, w in zip(xx, ww):
        ph = (phi1-phi0)/2*mp.mpf(float(x))+(phi1+phi0)/2
        T = mp.tan(ph/2); s += mp.mpf(float(w))*Fb(T)*(1+T*T)/2
    return s*(phi1-phi0)/2
tot = mp.matrix(3, 3)
for a, b in zip(pp[:-1], pp[1:]):
    Ia = I; last = a
    for x, w in zip(xs, ws):
        ph = (b-a)/2*mp.mpf(float(x))+(a+b)/2
        Ia += cumulative(last, ph, 8); last = ph
        T = mp.tan(ph/2); Fv = Fb(T); G = Gam(T, Ia); m = (1+Fv)/2
        D = m+G*G/2; r2 = mp.sqrt(2)
        Mi = mp.matrix([[1/m, 0, 0], [0, 1/D, G/D/r2], [0, -G/D/r2, m/D]])
        K = Mi.H*Mi
        # average with the conjugate (phi -> -phi)
        tot += mp.mpf(float(w))*(b-a)/2*K.apply(mp.re)/mp.pi
    I = Ia+cumulative(last, b, 8)
R = tot-mp.eye(3)
print("R(C_flat) in the basis (v,n,nu):"); print(R)
E, Q = mp.eigsy((R+R.T)/2)
print("eigenvalues", E)
print("trace", R[0, 0]+R[1, 1]+R[2, 2])
