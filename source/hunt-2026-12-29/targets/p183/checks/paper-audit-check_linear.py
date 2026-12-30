"""High-precision test of the linearisation (10.3), (10.4) in Lemma 'smoothing' with synthetic extreme data satisfying the event G_q."""
from mpmath import mp, mpf, matrix, cos, sin, exp, atan2, log, sqrt, pi, expm, fabs
import random
mp.dps = 3000; random.seed(5)
R = lambda t: matrix([[cos(t), -sin(t)], [sin(t), cos(t)]])
def nrm(M):
    s = sum(M[i, j]**2 for i in range(2) for j in range(2)); d = M[0,0]*M[1,1]-M[0,1]*M[1,0]
    return sqrt((s+sqrt(abs(s*s-4*d*d)))/2)
def app(M, x): return M*matrix([cos(x), sin(x)])
def ang(v): return atan2(v[1], v[0])
def dd(x, y):                       # signed difference mod pi in (-pi/2,pi/2]
    t = (x-y) % pi
    return t if t <= pi/2 else t-pi
worst = -mpf(10)**9; w4 = [mpf(10)**9, -mpf(10)**9]; ratio_h = 0; cnt = 0
for trial in range(400):
    D = mpf(random.choice([20, 40, 80])); a0 = D*random.uniform(10, 14); j = a0+D*random.uniform(15, 25)
    uG = mpf(random.choice([1, 5, 50, 300])); N = j+uG+D*mpf(random.uniform(4, 6))
    Th = D/100*mpf(random.uniform(-1, 1))
    # B with log||B|| <= nL + D/100, |B e_xq| = e^{nL+Th}, nL=a0/2
    nb = exp(a0/2+D/100*mpf(random.uniform(0, 1))); nb = max(nb, exp(a0/2+Th))
    xq = mpf(random.uniform(0, 3.14))
    s2 = (exp(a0+2*Th)-nb**-2)/(nb**2-nb**-2)
    if s2 > 1 or s2 <= 0: continue
    al = mp.asin(sqrt(s2))*random.choice([1, -1]); xB = xq-al
    B = R(mpf(random.uniform(0, 3.14)))*matrix([[nb, 0], [0, 1/nb]])*R(-(xB+pi/2))
    z = ang(app(B, xq))
    off = max(exp(-D/100), mpf(10)**random.uniform(-3, 0)); xG = z-mp.asin(min(off, mpf(1)))
    ng = exp(uG/2); G = R(mpf(random.uniform(0, 3.14)))*matrix([[ng, 0], [0, 1/ng]])*R(-(xG+pi/2))
    r1 = exp(-(j+7*D-a0)/2)*mpf(random.uniform(.5, 1)); b = r1*mpf(random.uniform(-.5, .5))
    w = matrix([[random.gauss(0,1), random.gauss(0,1)], [random.gauss(0,1), 0]]); w[1,1] = -w[0,0]
    w = w*(exp(-j)*mpf(random.uniform(0, 1))/nrm(w))
    x = ang(G*(expm(w)*app(B, xq+b)))
    ez = matrix([cos(z), sin(z)]); we = w*ez; pw = ez[0]*we[1]-ez[1]*we[0]
    Bp = 1/(app(B, xq)[0]**2+app(B, xq)[1]**2); gz = app(G, z); Gp = 1/(gz[0]**2+gz[1]**2); U = Gp*Bp
    err = fabs(dd(x, ang(gz)+U*(b+pw/Bp)))
    if err > 0: worst = max(worst, (log(err)+N)/D)
    val = (log(U)+N-(j-a0))/D; w4 = [min(w4[0], val), max(w4[1], val)]
    ratio_h = max(ratio_h, fabs(pw)/Bp/r1); cnt += 1
print("samples", cnt, " sup (log|Err| + N)/D =", mp.nstr(worst, 6), "(paper: <= -0.9 up to a constant)")
print("range of (log(U e^N)-(j-a))/D:", mp.nstr(w4[0], 6), mp.nstr(w4[1], 6), "(paper: [3.98, 6.04])")
print("sup |p_w(z)|/B'(x_q)/r_1 =", mp.nstr(ratio_h, 5), "(paper: <= 1)")
