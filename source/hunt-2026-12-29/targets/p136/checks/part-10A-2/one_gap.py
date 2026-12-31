"""Independent test for one gap: no quasi-momentum expansion is used for the left side.
The cnoidal wave u = 2 a^2 k^2 sn^2(a x) + const, a = 2K(k), period 1, mean value 0, has the band edges a^2 k^2, a^2, a^2(1+k^2) (+ const).
Left:  I_1 = (1/4 pi) int u^2 dx, H_K = int (u_x^2/2 + u^3) dx from the wave itself; d^2H_K/dI_1^2 by differentiation in k.
Right: 48 rho p^2/|R(mu)| (53.3) with rho, mu, p from integrals over the gap.
"""
from mpmath import mp, mpf, ellipk, ellipe, ellipfun, quad, diff, sqrt, pi, asin, sin, cos, linspace, inf
mp.dps = 40
def wave(k, n=None):
    K = ellipk(k*k); a = 2*K; c0 = -2*a*a*(1-ellipe(k*k)/K)
    sn = ellipfun('sn'); m = k*k
    # u_x^2 as a polynomial in s = sn^2: u_x = 4 a^3 k^2 sn cn dn
    n = n or int(60+mp.dps*float(K)*2.2)                      # trapezoidal rule, spectrally accurate for periodic analytic functions
    S2 = S3 = D = mpf(0)
    for j in range(n):
        s = sn(a*mpf(j)/n, m=m)**2
        u = 2*a*a*m*s+c0
        S2 += u*u; S3 += u**3; D += (4*a**3*m)**2*s*(1-s)*(1-m*s)
    return S2/n/(4*pi), (D/2+S3)/n
def right(k):
    """lambda - lambda_0 = a^2 dn^2(v, k), 0 < v < K(k), on the gap: all integrals over the gap are complete elliptic integrals"""
    a = 2*ellipk(k*k); m = k*k; K1 = ellipk(m); E1 = ellipe(m)
    x1 = a*a*E1/K1; x2 = a**4*(2*(2-m)*E1-(1-m)*K1)/(3*K1)      # means of x = lambda - lambda_0 and of x^2
    rho = -(x2-x1**2)                                             # (53.4) with equality, because N = 1
    p = pi/(4*K1/a)                                               # int_G p/|R|^(1/2) dlambda = pi h/2 with h = 1
    R = x1*(x1-a*a*(1-m))*(a*a-x1)
    return 48*rho*p*p/R, rho, -rho, None
if __name__ == "__main__":
    print("limit of (53.3)*I_1^(1/3) from the solitary wave: ", mp.nstr(-mpf(64)/9*(3*pi/4)**(mpf(5)/3), 8))
    for k in ('0.05', '0.3', '0.7', '0.95', '0.999', '0.99999', '0.9999999', '0.9999999999'):
        k = mpf(k)
        f = lambda t: wave(t)
        h = mpf(10)**-3*min(k, 1-k)
        # derivatives in k by central differences of order 12
        c1 = [mpf(6)/7, -mpf(15)/56, mpf(5)/63, -mpf(1)/56, mpf(1)/385, -mpf(1)/5544]
        c2 = [mpf(12)/7, -mpf(15)/56, mpf(10)/189, -mpf(1)/112, mpf(2)/1925, -mpf(1)/16632]
        I0, H0 = f(k); I1 = H1 = I2 = H2 = mpf(0)
        for j in range(1, 7):
            Ip, Hp = f(k+j*h); Im, Hm = f(k-j*h)
            I1 += c1[j-1]*(Ip-Im)/h; H1 += c1[j-1]*(Hp-Hm)/h
            I2 += c2[j-1]*(Ip+Im-2*I0)/h**2; H2 += c2[j-1]*(Hp+Hm-2*H0)/h**2
        left = (H2*I1-H1*I2)/I1**3
        r, rho, bound, e = right(k)
        print("k=%-10s I_1=%-14s freq omega_1=%-18s left d2H/dI2 = %-24s right (53.3) = %-24s diff %s   (53.3)*I_1^(1/3)=%s" % (
            ('1-'+mp.nstr(1-k, 3) if k > mpf('0.99') else mp.nstr(k, 6)), mp.nstr(I0, 9), mp.nstr(H1/I1, 12), mp.nstr(left, 18), mp.nstr(r, 18), mp.nstr(left-r, 3), mp.nstr(r*I0**(mpf(1)/3), 8)))
