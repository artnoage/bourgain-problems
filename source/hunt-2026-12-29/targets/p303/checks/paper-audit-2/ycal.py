# End-to-end numerical computation of the operator Y (eq. (7.12), (7.13), (7.18) of the paper) for real coins.
# M(s) = h(s) + Per_A(s) on the six-fold covering of |s| = rho,  z = z0 e^{is}.
from walk import *
import cmath, math

def cexp(x): return acb(x).exp()
def split(cf, z, center=1.0):
    """zeros of X^2 disc; the three closest to center, and the fourth"""
    r = poly_roots(cf)
    r.sort(key=lambda x: abs(complex(x) - center))
    return r[:3], r[3]

def S_from_quartic(cf, X):
    p = cf[4]
    for k in (3, 2, 1, 0): p = p*X + cf[k]
    return midp(p).sqrt()/X

class Fold:
    def __init__(self, C, rho, eta=0.12, nh=1400, nhs=20, Rh=2.0, nq=70, z0=None, verbose=False, checkdirect=False):
        self.C, self.rho = C, arb(rho)
        self.nq = nq; self.z0 = acb(1) if z0 is None else z0
        # start at s = i rho
        s = I*self.rho
        z = self.z0*(I*s).exp()
        cf = quartic(C, z)
        small, r4 = split(cf, z)
        ins = [x for x in small if abs(complex(x)) < 1]; out = [x for x in small if abs(complex(x)) >= 1]
        if len(ins) == 2: pair, c, side = ins, out[0], -1
        elif len(out) == 2: pair, c, side = out, ins[0], +1
        else: raise ValueError('no pair')
        if verbose: print('small zeros', [complex(x) for x in small], 'r4', complex(r4), 'side', side)
        # consistency: r4 on the other side
        assert (abs(complex(r4)) - 1)*side < 0, 'r4 on the side of the pair'
        self.pair, self.c, self.r4, self.side = pair, c, r4, side
        self.R = arb(side*eta).exp()
        self.nh = nh
        # poles a=0, c=0 between the circles?
        # sign of S at X=-1 for s = i rho
        X = acb(-1)
        a, b, cc, *_ = data(C, z, X)
        S = midp(b*b - 4*a*cc).sqrt()
        ym, yp = (-b - S)/(2*a), (-b + S)/(2*a)
        if float((ym.abs_lower() + ym.abs_upper() - yp.abs_lower() - yp.abs_upper())*arb(10)**100) > 0: S = -S
        # continue in X from -1 to -R
        for j in range(1, 41):
            X = acb(-1)*(arb(side*eta)*j/40).exp()
            S2 = S_from_quartic(cf, X)
            if abs(complex(S2 - S)) > abs(complex(S2 + S)): S2 = -S2
            S = S2
        self.Sstart = S                          # at X=-R, s=i rho
        # h on the circle |s| = Rh*rho
        self.rh = self.rho*Rh; self.nhs = nhs
        svals, hv = [], []
        S = self.Sstart; prev_s = I*self.rho
        # radial continuation from i rho to i rh
        def move(S, s1, s2, m=12):
            for j in range(1, m+1):
                sj = s1 + (s2 - s1)*j/m
                zz = self.z0*(I*sj).exp()
                S2 = S_from_quartic(quartic(C, zz), acb(-1)*self.R)
                if abs(complex(S2 - S)) > abs(complex(S2 + S)): S2 = -S2
                S = S2
            return S
        S = move(S, prev_s, I*self.rh)
        for k in range(nhs):
            s = I*self.rh*acb(arb(2*k)/nhs).exp_pi_i()
            if k > 0: S = move(S, svals[-1], s)
            svals.append(s); hv.append(self.h_direct(s, S))
        # Taylor coefficients
        self.hc = []
        for m in range(nhs):
            t = acb_mat(4, 4)
            for k in range(nhs): t = t + hv[k]*(acb(-arb(2*k*m)/nhs).exp_pi_i())
            self.hc.append(t*(acb(1)/nhs))      # in powers of (s/(i rh))
        if verbose: print('h Taylor coefficient norms', ['%.1e' % norm(x) for x in self.hc])
        # sign of the period: compare M_direct with h + Per at s = i rho (or 3 i rho to help the trapezoidal rule)
        self.sq = None
        self.cur = I*self.rho
        self.theta0 = 0.5*math.pi
        # sign: continue S from the circle |X| = R (value Sstart at X = -R, s = i rho) to the middle of the pair
        ra, rb = self.pair
        if complex(ra).imag > complex(rb).imag: self.pair = [rb, ra]; ra, rb = rb, ra      # rb = top
        m = (ra + rb)/2; hh = (rb - ra)/2
        S = self.Sstart; X = -acb(self.R)
        for j in range(1, 401):
            Xn = self.R*acb(arb(400 - j)/400).exp_pi_i()
            S2 = S_from_quartic(cf, Xn)
            if abs(complex(S2 - S)) > abs(complex(S2 + S)): S2 = -S2
            S = S2; X = Xn
        lam = arb(2).root(8); fac = arb(1)
        X0 = X
        while True:
            fac = fac/lam
            Xn = m + (X0 - m)*fac
            S2 = S_from_quartic(cf, Xn)
            if abs(complex(S2 - S)) > abs(complex(S2 + S)): S2 = -S2
            S = S2
            if abs(complex(Xn - m)) < 1e-4*abs(complex(hh)): break
        S2 = S_from_quartic(cf, m)
        if abs(complex(S2 - S)) > abs(complex(S2 + S)): S2 = -S2
        E = S2*m
        P = self.period(z, cf, first=True)
        target = -E/hh
        if abs(complex(self.sq - target)) > abs(complex(self.sq + target)): self.sq = -self.sq; P = P*acb(-1)
        self.check = None
        if checkdirect:
            M = M_direct_circle(C, z, self.nh*2)
            self.check = (norm(M - self.h(self.cur) - P), norm(M - self.h(self.cur) + P))
            if verbose: print('check M = h + Per (first number small):', self.check)
        A = self.h(self.cur) + P
        ev = (A + herm(A) - eye(4))
        import numpy as np
        self.posdef = min(np.linalg.eigvalsh(np.array([[complex(ev[i, j]) for j in range(4)] for i in range(4)])))
        if verbose: print('smallest eigenvalue of 2 re M - 1 at s = i rho:', self.posdef)
    def h_direct(self, s, S0):
        z = self.z0*(I*s).exp(); n = self.nh
        tot = acb_mat(4, 4); S = S0
        for k in range(n):
            X = -self.R*acb(arb(2*k)/n).exp_pi_i()
            R1, R2, disc = R12(self.C, z, X)
            S2 = midp(disc).sqrt()
            if abs(complex(S2 - S)) > abs(complex(S2 + S)): S2 = -S2
            S = S2
            tot = tot + R1 + R2*(1/S)
        S2 = S0
        assert abs(complex(S - S0)) < abs(complex(S + S0)), 'S not single valued on the circle'
        return tot*(acb(1)/n)
    def h(self, s):
        x = s/(I*self.rh)
        t = self.hc[-1]
        for m in range(self.nhs-2, -1, -1): t = t*x + self.hc[m]
        return t
    def period(self, z, cf, first=False):
        ra, rb = self.pair; rc, rd = self.c, self.r4
        m = (ra + rb)/2; hh = (rb - ra)/2
        W = midp(-cf[4]*(m - rc)*(m - rd)).sqrt()
        if first: self.sq = W
        else:
            if abs(complex(W - self.sq)) > abs(complex(W + self.sq)): W = -W
            self.sq = W
        tot = acb_mat(4, 4); n = self.nq
        for j in range(n):
            X = m + hh*acb((arb(2*j + 1)/(2*n))).cos_pi()
            w = self.sq*((X - rc)/(m - rc)).sqrt()*((X - rd)/(m - rd)).sqrt()
            _, R2, _ = R12(self.C, z, X)
            tot = tot + R2*(1/w)
        return tot*(1/(I*n))
    def step(self, s):
        """move to s (close to the current point), track zeros"""
        z = self.z0*(I*s).exp()
        cf = quartic(self.C, z)
        self.pair = [newton(cf, x) for x in self.pair]
        self.c = newton(cf, self.c); self.r4 = newton(cf, self.r4)
        zs = [complex(x) for x in self.pair + [self.c, self.r4]]
        dmin = min(abs(zs[i] - zs[j]) for i in range(4) for j in range(i))
        assert dmin > 1e-12, 'zeros merged'
        self.cur = s
        return z, cf
    def sheets(self, n):
        """N at theta_j = 2 pi*6*j/n, j=0..n-1 (theta = 0: boundary value from the upper half plane)"""
        assert n % 24 == 0
        th = lambda j: arb(12*j)/n       # in units of pi
        j0 = n//24                       # theta = pi/2
        out = [None]*n
        for i in range(n):
            j = (j0 + i)
            s = self.rho*acb(th(j)).exp_pi_i()
            z, cf = self.step(s)
            P = self.period(z, cf)
            M = self.h(s) + P
            out[j % n] = (M, M.inv())
        # closure check
        s = self.rho*acb(th(j0)).exp_pi_i(); z, cf = self.step(s); P = self.period(z, cf)
        self.closure = norm(self.h(s) + P - out[j0][0])
        return out
def M_direct_circle(C, z, n): return M_direct(C, z, n)[0]

def fourier(vals, n, rho, kmax):
    """coefficients of s^{k/6}"""
    out = {}
    R = arb(rho).root(6)
    for k in range(-kmax, kmax+1):
        t = acb_mat(4, 4)
        for j in range(n): t = t + vals[j]*acb(-arb(2*((j*k) % n))/n).exp_pi_i()
        out[k] = t*(acb(1)/n/(R**k if k >= 0 else 1/R**(-k)))
    return out

def Ycal(C, rho, n=192, kmax=None, ret=False, **kw):
    F = Fold(C, rho, **kw)
    sh = F.sheets(n)
    N = [x[1] for x in sh]
    kmax = kmax or (n//2 - 7)
    c = fourier(N, n, rho, kmax)
    Y = acb_mat(4, 4)
    for k in range(-kmax, kmax+1):
        m = -6 - k
        if m in c and k % 6 != 0: Y = Y + herm(c[m])*c[k]*(1 - acb(arb(k)/3).exp_pi_i())
    Y = Y*(1/acb(PI))
    if ret: return Y, F, c, sh
    return Y
def tonp(A):
    import numpy as np
    return np.array([[complex(A[i, j]) for j in range(A.ncols())] for i in range(A.nrows())])
def expiH(C, H, t):
    """C exp(i t H), H hermitian given as nested list"""
    A = mat(H)*(I*arb(t))
    return C*A.exp()
