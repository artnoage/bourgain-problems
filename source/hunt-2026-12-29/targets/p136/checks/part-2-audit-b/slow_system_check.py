"""Check of (10.8), (10.9): vector field of Lambda+Z_4+P in the variables w_nu against the
slow system in (J, vartheta, sigma).  60 digits, numerical differentiation, both signs of lambda.
Vectors: k_P on S_{-1}, Y_1 (last cell), Y_2=y_m, a few locks; r=1, B=4, m=2 geometry (only the algebra matters)."""
import mpmath as mp, random
mp.mp.dps = 60
random.seed(5)
r = 1; d = r + 9
stat = lambda t: [t*d+r+3+i for i in range(4)]
node = lambda t: t*d+r+7
kP = dict(zip(stat(-1), (-1, 3, -3, 1)))
eta = lambda t: dict(zip([t*d+i for i in range(4)], (-1, 3, -3, 1)))
y = lambda t: {**dict(zip(stat(t), (-4, 11, -9, 1))), node(t): 1}
def comb(*cs):
    out = {}
    for c, v in cs:
        for n, x in v.items(): out[n] = out.get(n, 0)+c*x
    return {n: x for n, x in out.items() if x}
Y1, Y2 = eta(1), y(2)
locks = [comb((4, eta(0)), (-1, eta(-1))), comb((4, eta(-1)), (-1, eta(1))), comb((2, y(1)), (-1, y(2)))]
for v in [kP, Y1, Y2]+locks:
    assert [sum(x*n**j for n, x in v.items()) for j in range(3)] == [0, 0, 0]
s = 7*d+r+8
l1 = lambda v: sum(abs(x) for x in v.values())
G = 2*max(l1(Y1), l1(Y2)); jb = [G-2*l1(Y1), G-2*l1(Y2)]
beta = [mp.mpf('0.7'), mp.mpf('0.3')]
modes = sorted(set(kP)|set(Y1)|set(Y2)|{n for k in locks for n in k}|{s})

def zk(w, k):
    p = mp.mpc(1)
    for n, x in k.items():
        p *= mp.conj(w[n])**x if x > 0 else w[n]**(-x)
    return p
def Ham(w, lam):
    I = {n: abs(w[n])**2 for n in modes}
    M = sum(I.values())
    P = mp.im(zk(w, kP))**2*(1+sum(beta[b]*I[s]**jb[b]*mp.re(zk(w, Yb)**4) for b, Yb in enumerate((Y1, Y2))))
    P += sum(mp.im(zk(w, k)**2)**2 for k in locks)
    return sum(n*n*I[n] for n in modes)+lam*M**2-lam/2*sum(x*x for x in I.values())+lam*I[s]*P
def W(J, th, eps):
    j = J[s]
    dt = lambda k: sum(x*th[n] for n, x in k.items())
    mon = lambda k, c: mp.fprod(J[n]**(c*abs(x)) for n, x in k.items())
    v = j*eps**14*mon(kP, 1)*mp.sin(dt(kP))**2*(1+eps**(2*G)*sum(beta[b]*j**jb[b]*mon(Yb, 2)*mp.cos(4*dt(Yb)) for b, Yb in enumerate((Y1, Y2))))
    return v+sum(j*eps**(4*l1(k)-2)*mon(k, 2)*mp.sin(2*dt(k))**2 for k in locks)
h = mp.mpf(10)**(-25)
for lam in (mp.mpf('1.3'), mp.mpf('-0.8')):
    eps = mp.mpf('0.9')          # not small: the identity is exact
    J = {n: mp.mpf(random.uniform(.6, 1.2)) for n in modes}
    th = {n: mp.mpf(random.uniform(-3, 3)) for n in modes}
    w = {n: eps*mp.sqrt(J[n])*mp.expj(-th[n]) for n in modes}
    M = sum(abs(w[n])**2 for n in modes)
    worst = 0
    for n in modes:
        # i dw/dt = dH/d(conj w) = (H_x + i H_y)/2
        def g(dx):
            v = dict(w); v[n] = w[n]+dx; return Ham(v, lam)
        Hx = (g(h)-g(-h))/(2*h); Hy = (g(1j*h)-g(-1j*h))/(2*h)
        wdot = -1j*(Hx+1j*Hy)/2
        thdot = -mp.im(wdot/w[n]); Idot = 2*mp.re(mp.conj(w[n])*wdot)
        dt_ds = -1/(lam*eps**2)
        lhs_th = thdot*dt_ds+(n*n+2*lam*M)/(lam*eps**2)
        lhs_J = Idot/eps**2*dt_ds
        def gJ(e): v = dict(J); v[n] += e; return W(v, th, eps)
        def gt(e): v = dict(th); v[n] += e; return W(J, v, eps)
        rhs_th = J[n]-(gJ(h)-gJ(-h))/(2*h)
        rhs_J = (gt(h)-gt(-h))/(2*h)
        worst = max(worst, abs(lhs_th-rhs_th), abs(lhs_J-rhs_J))
    print("lambda =", lam, " max deviation of (10.8)/(10.9) over", len(modes), "modes:", mp.nstr(worst, 5))
