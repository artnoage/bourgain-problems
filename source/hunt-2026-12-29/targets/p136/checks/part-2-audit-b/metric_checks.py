"""Pointwise tests of the metric lemmas of 10.6-10.8 in a small model with the structure of (10.13)
(V = R, U = R^2, pendulum), 40 digits.  L(x,v) = max{p.v : H(p,x) <= E} is computed by Newton's method.
 T1  Lemma 10.3(a): inf of [L - Re.v]/(mu sin^2 q |v|)                        must stay > 0 uniformly in mu
 T2  Lemma 10.3(c): inf of [L - L0]/(mu sin^2 q |v0|)                          must stay > 0
 T3  Lemma 10.3(d): sup of [L - L0]/(mu sin^2 q |v0| + qdot^2/|v0|)            must stay bounded
 T4  Lemma 10.4   : p = Re +- w_f k_P +- grad C_* lies in D_x where sum A_b(Re) cos f_b >= f + 1e-3 a_*
 T5  (10.24)      : L(x,x') <= p*.v_0 + 3|Q_0|^2 1_{s<=1} on the test curve of Lemma 10.5
 T6  my second derivation: p = Re - d_X Sigma + w_F(X)(q) k_P - c_* Q lies in D_x
T4-T6 are also run with a coupling that violates the smallness conditions (10.17); there failures are expected."""
import mpmath as mp, random, sys
mp.mp.dps = 40
f = mp.mpf
R = f(1)/16; E = R*R/2; a1 = mp.pi/4
class Model:
    def __init__(s, mu, vs, k1, k2, w0=f('2e-3'), k=f(2), y1=f('1.5'), y2=f(-2)):
        s.mu, s.vs, s.k1, s.k2, s.w0, s.k, s.y1, s.y2 = map(f, (mu, vs, k1, k2, w0, k, y1, y2))
    def A(s, p):
        b1 = (1+p[1]+p[0]/2)/(1+R*mp.cos(a1)); b2 = (p[2]+f('0.7')*p[0])/(R*mp.sin(a1))
        return b1**4, b2**2, (2*b1**3/(1+R*mp.cos(a1)), 4*b1**3/(1+R*mp.cos(a1)), f(0)), (f('1.4')*b2/(R*mp.sin(a1)), f(0), 2*b2/(R*mp.sin(a1)))
    def mP(s, v): return (1-v*v)*(1-9*v*v)**3
    def dmP(s, v): return -2*v*(1-9*v*v)**3-54*v*(1-v*v)*(1-9*v*v)**2
    def phases(s, x): return s.k1*x[1]+s.y1*x[0], s.k2*x[2]+s.y2*x[0]
    def H(s, p, x, lock=True, coup=True):
        A1, A2, _, _ = s.A(p); f1, f2 = s.phases(x)
        psi = 1+(s.vs*(A1*mp.cos(f1)+A2*mp.cos(f2)) if coup else 0)
        r = (p[0]**2+p[1]**2+p[2]**2)/2+10*p[3]**2-s.mu*s.mP(p[3])*psi*mp.sin(x[3])**2
        if lock: r -= s.w0*(1+2*p[1]+p[0])**2*mp.sin(2*s.k*x[0])**2
        return r
    def dH(s, p, x):
        A1, A2, d1, d2 = s.A(p); f1, f2 = s.phases(x); c1, c2 = mp.cos(f1), mp.cos(f2)
        S2 = mp.sin(x[3])**2; m = s.mu*s.mP(p[3])*S2*s.vs; L2 = mp.sin(2*s.k*x[0])**2; b = 1+2*p[1]+p[0]
        psi = 1+s.vs*(A1*c1+A2*c2)
        return [p[0]-m*(d1[0]*c1+d2[0]*c2)-s.w0*2*b*L2, p[1]-m*d1[1]*c1-s.w0*4*b*L2, p[2]-m*d2[2]*c2, 20*p[3]-s.mu*s.dmP(p[3])*psi*S2]
    def L(s, x, v):
        """max of p.v over D_x; unknowns p and 1/tau with dH = tau v ; fixed point + Newton (finite differences of dH, 40 digits)"""
        n = mp.sqrt(v[0]**2+v[1]**2+v[2]**2+v[3]**2/20)
        p = [R*v[0]/n, R*v[1]/n, R*v[2]/n, R*v[3]/(20*n)]; tau = R/n
        for it in range(60):
            g = s.dH(p, x); F = [g[i]-tau*v[i] for i in range(4)]+[s.H(p, x)-E]
            if max(abs(z) for z in F) < f(10)**-34: break
            J = mp.matrix(5, 5); h = f(10)**-18
            for j in range(4):
                pp = list(p); pp[j] += h; pm = list(p); pm[j] -= h; gp, gm = s.dH(pp, x), s.dH(pm, x)
                for i in range(4): J[i, j] = (gp[i]-gm[i])/(2*h)
                J[4, j] = g[j]
            for i in range(4): J[i, 4] = -v[i]
            d = mp.lu_solve(J, mp.matrix([-z for z in F]))
            for i in range(4): p[i] += d[i]
            tau += d[4]
        else: raise RuntimeError('no convergence')
        return sum(p[i]*v[i] for i in range(4)), p
    def wf(s, q, F):
        """pendulum function (10.20)"""
        c = s.mu*(1+s.vs*F)*mp.sin(q)**2; v = mp.sqrt(c/10)
        for _ in range(60):
            d = (10*v*v-c*s.mP(v))/(20*v-c*s.dmP(v)) if v > 0 else f(0); v -= d
            if abs(d) < f(10)**-38: break
        return v
rnd = random.Random(5)
def lg(a, b): return f(10)**f(rnd.uniform(a, b))
def sgn(): return rnd.choice((-1, 1))
print("T1-T3: random points, sin q in [1e-6,1], |Q| <= 0.19, speed ratio qdot/|v0| in [1e-8,1e4]")
for mu in ('1e-2', '1e-3', '1e-5', '1e-7'):
    M = Model(mu, '1e-2', '0.01', '0.1'); lo1 = lo2 = f(10)**9; hi = f(0)
    for _ in range(400):
        q = mp.asin(lg(-6, 0)); x = [sgn()*lg(-6, mp.log10(f('0.19'))), f(rnd.uniform(0, 600)), f(rnd.uniform(0, 60)), q]
        t = rnd.uniform(0, 6.2831853); z = rnd.uniform(-1, 1)*(rnd.random() < .5)
        v = [f(z), mp.sqrt(1-f(z)**2)*mp.cos(t), mp.sqrt(1-f(z)**2)*mp.sin(t), sgn()*lg(-8, 4)]
        n = mp.sqrt(1+v[3]**2/20); s2 = mp.sin(q)**2
        L, _ = M.L(x, v); L0, _ = M.L([x[0], x[1], x[2], f(0)], [v[0], v[1], v[2], f(0)])
        al = rnd.uniform(0.02, 1.0); lo1 = min(lo1, (L-R*(mp.cos(al)*v[1]+mp.sin(al)*v[2]))/(M.mu*s2*n))
        # worst direction for (a): v parallel to e
        va = [f(0), mp.cos(al), mp.sin(al), sgn()*lg(-8, -2)]; La, _ = M.L(x, va); lo1 = min(lo1, (La-R)/(M.mu*s2*mp.sqrt(1+va[3]**2/20)))
        lo2 = min(lo2, (L-L0)/(M.mu*s2)); hi = max(hi, (L-L0)/(M.mu*s2+v[3]**2))
    print(f"  mu={mu}: (a) inf={mp.nstr(lo1,5)}   (c) inf={mp.nstr(lo2,5)}   (d) sup={mp.nstr(hi,5)}   (1/R = 16)")
def coupling_tests(vs, cstar, n=250, label=''):
    M = Model('1e-3', vs, '2e-7', '1e-5'); cs = f(cstar); bad4 = bad5 = bad6 = n5 = n4 = 0; w4 = w5 = w6 = -f(10)**9; r1 = f('0.19')
    for _ in range(n):
        al = f(rnd.choice((0.02, 0.05, 0.1, 0.4, 0.785))); e = (mp.cos(al), mp.sin(al)); Re = [f(0), R*e[0], R*e[1], f(0)]
        A1, A2, _, _ = M.A(Re); ast = min(A1, A2); fe = -(A1+A2); fm = 8
        # T4
        q = f(rnd.uniform(1.5, 3.2)); Q = sgn()*lg(-9, mp.log10(r1)); X = [f(rnd.uniform(0, 6.2831853))/M.k1, f(rnd.uniform(0, 6.2831853))/M.k2]
        x = [Q, X[0], X[1], q]; f1, f2 = M.phases(x); val = A1*mp.cos(f1)+A2*mp.cos(f2); F = val-ast/1000; w = M.wf(q, F)
        for i in (-1, 1):
            for j in (-1, 1):
                p = [j*cs*Q, Re[1], Re[2], i*w]; d = (M.H(p, x)-E)/(M.mu*M.vs*ast*mp.sin(q)**2+cs**2*Q**2); n4 += 1; w4 = max(w4, d); bad4 += d > 0
        # T5: ray from X0 in direction e, phases stay below f*
        Q0 = sgn()*lg(-12, -2) if rnd.random() < .7 else f(0); X0 = [f(rnd.uniform(0, 6.2831853))/M.k1, f(rnd.uniform(0, 6.2831853))/M.k2]
        w0 = None; pts = [f(0), f('0.3'), f('0.999'), f(2), f(20), f(100)]
        sup = max(A1*mp.cos(M.k1*(X0[0]+R*s_*e[0])+M.y1*u*Q0)+A2*mp.cos(M.k2*(X0[1]+R*s_*e[1])+M.y2*u*Q0) for s_ in pts for u in (-1, f('-0.5'), 0, f('0.5'), 1))
        fst = sup+ast/1000*f('1.0001')+abs(Q0)**2*10
        for s_ in pts:
            u = max(1-s_, f(0)); qq = mp.pi-2*mp.atan(mp.exp(-mp.sqrt(40*M.mu)*s_)); xx = [u*Q0, X0[0]+R*s_*e[0], X0[1]+R*s_*e[1], qq]
            wp = M.wf(qq, fst); qd = 20*wp-M.mu*M.dmP(wp)*(1+M.vs*fst)*mp.sin(qq)**2
            v = [-Q0 if s_ <= 1 else f(0), R*e[0], R*e[1], qd]; L, _ = M.L(xx, v)
            rhs = R*R+wp*qd+(3*Q0**2 if s_ <= 1 else 0); sc = M.mu*M.vs*ast*mp.sin(qq)**2+(Q0**2 if s_ <= 1 else 0)
            d = (L-rhs)/sc; n5 += 1; w5 = max(w5, d); bad5 += d > 0
        # T6
        for b in (1, 2):
            Ab, kb, Xb = ((A1, M.k1, X[0]), (A2, M.k2, X[1]))[b-1]; eta = 20*Ab*kb/mp.sqrt(M.mu)+3*ast/10000
            Q6 = sgn()*lg(-14, -6); FX = fe+Ab*(1+mp.cos(kb*Xb))-eta; h = f(10)**-15
            Sg = mp.quad(lambda t: (M.wf(t, FX+h)-M.wf(t, FX-h))/(2*h), [q, mp.pi])
            dX = Sg*(-Ab*mp.sin(kb*Xb)*kb); p = [-cs*Q6, Re[1]-(dX if b == 1 else 0), Re[2]-(dX if b == 2 else 0), M.wf(q, FX)]
            xx = [Q6, X[0], X[1], q]; d = (M.H(p, xx)-E)/(M.mu*M.vs*ast*mp.sin(q)**2+cs**2*Q6**2); w6 = max(w6, d); bad6 += d > 0
    print(f"  {label} varsigma={vs}, c_*={cstar}:  T4 violations {bad4}/{n4}, max={mp.nstr(w4,4)};  T5 {bad5}/{n5}, max={mp.nstr(w5,4)};  T6 {bad6}/{2*n}, max={mp.nstr(w6,4)}")
print("T4-T6: (H(p,x)-E) or (L-rhs), divided by the natural scale; must be <= 0")
coupling_tests('1e-9', '1e-9', label='(10.17) satisfied  ')
coupling_tests('1e-7', '1e-9', label='(10.17) satisfied  ')
coupling_tests('1e-2', '1e-9', label='(10.17) violated   ')
coupling_tests('1e-9', '1e-2', label='D_* condition violated')
