# (c) Step 6 of Prop. 4.5 on a true periodic finite gap spectral curve (no point masses). mpmath, 40 digits.
# Unknowns: centre c_n and half length delta_n of the gaps in z = sqrt(lambda - lambda_0), n in E.
# Equations: w = pi n on the gap n (period 1), and the actions I_n from (W3) are prescribed.
# dw/dz = P(z^2)/R(z), dE/dz = Q(z^2)/R(z), both with zero integral over every gap (Lemma 4.2). No formula of Section 4.6 or 4.7 is
# used to build the curve. Then:
#  T1  (4.9)  dV_3/dI_n = 8 (r_n + 3/4 I_n), with V_3 = 3 sum I^2 - 16 sum n int v^3 dlambda (W4) differentiated numerically;
#  T2  (4.12) pi n = c_n + <W_(n)>_n and (4.14) r_n = -3 pi n <v^2>_n + <G_(n)>_n;
#  T3  (4.27) x_n = w_<(c_n) against pi n, and the residue identity GG(w_<(c_n)) = G_<(c_n);
#  T4  (4.29) S.dV_3 against 16 sum tau_a GG(pi n_0 + 2 pi a).
# Evidence only, no proof.
import sys, time
from mpmath import mp, mpf, mpc, pi, sin, cos, sqrt, matrix, lu_solve, exp, sinh, cosh, expjpi
mp.dps = 40
t0 = time.time()
low = {1: mpf(1)/50, 3: mpf(1)/80}                       # actions of the low modes
n0, B = 31, 4                                            # supp S = {31,33,35,37}, tau = +,-,-,+, r = 1
other = {17: mpf(3)/10**6}                               # a further mode with a small action, in E_>= and inside of the circle
tau = [1, -1, -1, 1]
eps_hi = [mpf(3)/10**6, mpf(5)/10**6, mpf(2)/10**6, mpf(4)/10**6]   # their actions (they are different)
E = sorted(low) + sorted(other) + [n0 + 2*a for a in range(B)]
target = [low[n] for n in sorted(low)] + [other[n] for n in sorted(other)] + eps_hi
N = len(E)

M = 24                                                   # nodes on a gap, s = c - delta cos(th)
TH = [(k + mpf(1)/2)*pi/M for k in range(M)]
COS = [cos(t) for t in TH]; SIN = [sin(t) for t in TH]
CL = [[cos(l*t) for t in TH] for l in range(M)]; SL = [[sin(l*t) for t in TH] for l in range(M)]
NH = int(sys.argv[1]) if len(sys.argv) > 1 else 64       # step 1/NH; the small gaps give a singularity at distance 0.25 in u,
h = mpf(1)/NH                                            # so the quadrature error is about exp(-2 pi 0.25 NH)
BAND = []                                                # tanh-sinh nodes on a band: y in (0,1), fraction sin^2(pi y/2)
for i in range(-int(4.25*NH), int(4.25*NH) + 1):
    u = i*h; e = exp(-pi*sinh(u)); y = 1/(1 + e); yc = e/(1 + e)
    BAND.append((sin(pi*y/2)**2, sin(pi*yc/2)**2, pi*h*pi*cosh(u)*y*yc))   # weight of d theta, theta = pi y


def curve(c, d):
    """data of the curve with the gaps c_n -+ d_n"""
    am = [c[i] - d[i] for i in range(N)]; ap = [c[i] + d[i] for i in range(N)]
    def rest(i, s):                                      # |R(s)|/rho_i(s) on the gap i, with the sign (-1)^(number of gaps above)
        r = sqrt((s + am[i])*(s + ap[i]))
        for k in range(N):
            if k != i:
                r *= sqrt((s*s - am[k]**2)*(s*s - ap[k]**2))*(-1 if k > i else 1)
        return r
    S = [[c[i] - d[i]*COS[k] for k in range(M)] for i in range(N)]
    RR = [[rest(i, S[i][k]) for k in range(M)] for i in range(N)]
    A = matrix(N, N)
    for i in range(N):
        for l in range(N):
            A[i, l] = sum(S[i][k]**(2*l)/RR[i][k] for k in range(M))/M
    lead = lambda p: matrix([-sum(S[i][k]**(2*p)/RR[i][k] for k in range(M))/M for i in range(N)])
    x = lu_solve(A, lead(N)); P = [x[i] for i in range(N)] + [mpf(1)]
    sq = sum(am[i]**2 + ap[i]**2 for i in range(N))
    lam0 = -2*P[N-1] - sq                                # from w^2 = lambda + O(1/lambda)
    qN = mpf(3)/2*(lam0 - sq)
    b = matrix([3*lead(N+1)[i] + qN*lead(N)[i] for i in range(N)])
    x = lu_solve(A, b); Q = [x[i] for i in range(N)] + [qN, mpf(3)]
    ev = lambda pol, s2: mp.polyval(pol[::-1], s2)
    return am, ap, S, RR, P, Q, lam0, ev


def side(S, RR, pol, ev, i):
    """imaginary part on the upper side of the gap i of the integral of pol(s^2)/R from the left end"""
    f = [ev(pol, S[i][k]**2)/RR[i][k] for k in range(M)]   # pol/R = -i f/rho on the upper side
    fl = [2*sum(f[k]*CL[l][k] for k in range(M))/M for l in range(M)]
    return [-sum(fl[l]*SL[l][k]/l for l in range(1, M)) for k in range(M)], fl[0]/2


def band(am, ap, pol, ev, i):
    """integral of pol(s^2)/R(s) over the band below the gap i (i = 0: from 0)"""
    lo = -am[0] if i == 0 else ap[i-1]; hi = am[i]; L = hi - lo; tot = mpf(0)
    for f0, f1, w in BAND:
        x0 = L*f0; x1 = L*f1; s = lo + x0                # x0 = s - lo, x1 = hi - s, exact near both ends
        r = mpf(1)
        for k in range(N):
            if k == i:
                r *= sqrt((x1 + ap[i] - am[i])*(s + ap[i]))*(sqrt(s + am[i]) if i else 1)
            elif k == i - 1:
                r *= sqrt((x0 + ap[k] - am[k])*(s + am[k])*(s + ap[k]))
            else:
                r *= sqrt((s*s - am[k]**2)*(s*s - ap[k]**2))
        tot += w*ev(pol, s*s)/r
    sg = -1 if (N - i) % 2 else 1
    return sg*tot*(mpf(1)/2 if i == 0 else 1)


def data(U):
    c = [U[i] for i in range(N)]; d = [U[N+i] for i in range(N)]
    am, ap, S, RR, P, Q, lam0, ev = curve(c, d)
    v = [side(S, RR, P, ev, i)[0] for i in range(N)]
    w = pi/M
    I = [4/pi*sum(v[i][k]*S[i][k]*d[i]*SIN[k] for k in range(M))*w for i in range(N)]
    V3l = [sum(v[i][k]**3*2*S[i][k]*d[i]*SIN[k] for k in range(M))*w for i in range(N)]
    con = [band(am, ap, P, ev, i) - pi*(E[i] - (E[i-1] if i else 0)) for i in range(N)]
    V3 = 3*sum(x*x for x in I) - 16*sum(E[i]*V3l[i] for i in range(N))
    return I, con, V3, (c, d, am, ap, S, RR, P, Q, lam0, ev, v)


U = matrix([pi*n for n in E] + [sqrt(target[i]/(6*E[i])) for i in range(N)])
def resid(U):
    I, con, V3, _ = data(U)
    return matrix([(I[i] - target[i])/target[i] for i in range(N)] + con), V3
for it in range(12):
    F, _ = resid(U); err = max(abs(F[i]) for i in range(2*N))
    print("Newton step %d: residual %.1e  (%.0f s)" % (it, err, time.time() - t0)); sys.stdout.flush()
    if err < mpf(10)**(-31): break
    J = matrix(2*N, 2*N)
    for a in range(2*N):
        st = mpf(10)**(-18)*(U[N + a % N]); UU = U.copy(); UU[a] += st; FF, _ = resid(UU)
        for b in range(2*N): J[b, a] = (FF[b] - F[b])/st
    U = U - lu_solve(J, F)

I, con, V3, (c, d, am, ap, S, RR, P, Q, lam0, ev, v) = data(U)
print("lambda_0 = %s,  sum 2 pi n 2 I_n = %s (= int u^2)" % (mp.nstr(lam0, 12), mp.nstr(sum(4*pi*E[i]*I[i] for i in range(N)), 12)))
print("half lengths:", [mp.nstr(x, 4) for x in d], " min v on nodes > 0:", min(min(x) for x in v) > 0)

# numerical gradient of V_3 with respect to the actions, along the family of periodic curves
D = matrix(2*N, 2*N); g = matrix(1, 2*N)
for a in range(2*N):
    st = mpf(10)**(-12)*U[N + a % N]; Up = U.copy(); Um = U.copy(); Up[a] += st; Um[a] -= st
    Ip, cp, Vp, _ = data(Up); Im, cm, Vm, _ = data(Um)
    for b in range(N): D[b, a] = (Ip[b] - Im[b])/(2*st); D[N+b, a] = (cp[b] - cm[b])/(2*st)
    g[a] = (Vp - Vm)/(2*st)
y = lu_solve(D.T, g.T); dV = [y[i] for i in range(N)]

# r_n, Gamma
en = []; acc = mpf(0)
for i in range(N): acc += band(am, ap, Q, ev, i); en.append(acc)
rn = [en[i] - (pi*E[i])**3 for i in range(N)]
Gam = [[a - (3*(pi*E[i])**2*x - x**3) for a, x in zip(side(S, RR, Q, ev, i)[0], v[i])] for i in range(N)]
print("T1 (4.9): n, dV_3/dI_n, 8(r_n + 3/4 I_n), relative difference")
for i in range(N):
    R = 8*(rn[i] + mpf(3)/4*I[i]); print("   %3d  %s  %s  %.1e" % (E[i], mp.nstr(dV[i], 15), mp.nstr(R, 15), abs(dV[i] - R)/abs(R)))

def cauchy(H, idx, z, skip=None):
    """(1/pi) sum over the gaps +-idx, except skip, of int H/(s-z)"""
    t = mpf(0)
    for i in idx:
        for k in range(M):
            m = H[i][k]*d[i]*SIN[k]*(pi/M)/pi
            if i != skip: t += m/(S[i][k] - z)
            t += m/(-S[i][k] - z)
    return t
mean = lambda f: sum(f)/M                                # <f>_n on the nodes
e1 = max(abs(pi*E[i] - c[i] - mean([cauchy(v, range(N), S[i][k], i) for k in range(M)])) for i in range(N))
Gn = [mean([cauchy(Gam, range(N), S[i][k], i) for k in range(M)]) for i in range(N)]
e2 = max(abs(rn[i] + 3*pi*E[i]*mean([x*x for x in v[i]]) - Gn[i]) for i in range(N))
print("T2 (4.12), (4.14): largest errors %.1e, %.1e" % (e1, e2))

th = mpf(4)/5                                            # here theta = 0.8; in the paper theta is small and n_0 much larger
lowi = [i for i in range(N) if E[i] < (1 - th)*n0]; hii = [i for i in range(N) if E[i] >= n0]
q = lambda z: cauchy(v, lowi, z); G = lambda z: cauchy(Gam, lowi, z)
def dq(z):
    t = mpf(0)
    for i in lowi:
        for k in range(M):
            m = v[i][k]*d[i]*SIN[k]/M; t += m/(S[i][k] - z)**2 + m/(S[i][k] + z)**2
    return t
rad = mpf('0.7')*pi*th*n0; NN = 256
nod = []
for k in range(NN):
    u = expjpi(mpf(2*k)/NN); z = pi*n0 + rad*u; nod.append((z + q(z), G(z)*(1 + dq(z))*rad*u/NN))
GG = lambda x: sum(b/(a - x) for a, b in nod)
kap = max(low.values()); hi = max(eps_hi)
print("circle: radius %s; low gaps end at %s, circle starts at %s; theta n_0 = %s, 2 B = %d <= 0.4 theta n_0: %s" % (mp.nstr(rad, 5), mp.nstr(ap[lowi[-1]], 5), mp.nstr(pi*n0 - rad, 5), mp.nstr(th*n0, 4), 2*B, 2*B <= 0.4*th*n0))
print("T3 (4.27) and residue: n, x_n - pi n, <G_(n)> - G_<(c_n), GG(x_n) - G_<(c_n), GG(x_n) - GG(pi n)")
for i in hii:
    xn = c[i] + q(c[i])
    print("   %3d  %.2e  %.2e  %.1e  %.2e   (action of the mode: %.0e)" % (E[i], xn - pi*E[i], Gn[i] - G(c[i]), abs(GG(xn) - G(c[i])), (GG(xn) - GG(pi*E[i])).real, eps_hi[i - hii[0]]))
lhs = sum(2*tau[a]*dV[hii[a]] for a in range(B)); main = 16*sum(tau[a]*GG(pi*(n0 + 2*a)) for a in range(B))
print("T4 (4.29): S.dV_3 = %s, 16 sum tau GG = %s, difference %.2e;  sizes: 2 sum |dV_3| = %.2e, largest action in supp S = %.0e, kappa^(3/2) = %.1e" % (mp.nstr(lhs, 10), mp.nstr(main.real, 10), lhs - main.real, 2*sum(abs(dV[i]) for i in hii), hi, kap**1.5))
print("time %.0f s" % (time.time() - t0))
