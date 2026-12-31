# Lemma 2.2 (numerical), Lemma 3.2 and (a'),(b') of Section 3.7 (brute force, integers)
import numpy as np, itertools, math, random
np.seterr(all='raise')

# ---------- Lemma 2.2 ----------
N = 3; modes = np.arange(-N, N+1); L = 64
x = 2*np.pi*np.arange(L)/L
E = np.exp(1j*np.outer(x, modes))
f1, f2 = 0.7, -1.3
def f(y): return f1*y + f2*y*y
def grad_P(u):          # d/d ubar_n of P = Fourier coefficient of f(|u|^2)u
    U = E@u; g = f(abs(U)**2)*U
    return (E.conj().T@g)/L
def P(u):
    U = E@u; y = abs(U)**2
    return np.mean(f1*y**2/2 + f2*y**3/3)
# K(u;m) for p=1,2 explicitly:  p=1: b/2*( |U|^4 mean ) with 2(e1^2 - ...) ; use P_red(u;m) = P(u) + [terms in m-|u|^2]
# From the generating function: replacing S1=sum I_h by m in exp(sum...) for each kappa.
# For p=1: P1 = avint|U|^4: kappa=0,t=2: 4*e2 -> 4*(m^2-S2)/2 ; other kappas have t<=1: t=1: |kappa|=2: none. So K1 = P1 + 2(m^2-S1^2)
# For p=2: P2 = avint|U|^6: (3!)^2=36: kappa=0,t=3: 36*e3 -> 36*(m^3-3 m S2+2 S3)/6;  |kappa|=4 (t=1): coefficient 36/(a!b!) * (m - sum_{supp kappa} I)
def S(u, a): return np.sum(abs(u)**(2*a))
def Kp(u, m):
    # value of P_red(u;m) : p=1 part and p=2 part, p=2 part: difference to P2: 36*(e3(m)-e3(S1)) + sum_{kappa,|kappa|=4} coef X^kappa (m-S1)
    I = abs(u)**2; S1, S2, S3 = I.sum(), (I**2).sum(), (I**3).sum()
    P1 = np.mean(abs(E@u)**4); P2 = np.mean(abs(E@u)**6)
    red1 = P1 + 2*(m*m-S1*S1)
    # sum over kappa, |kappa|=4, no simple pairs of 36/(a!b!) X^kappa = 9* sum_kappa 4/(a!b!) X^kappa = 9*(P1 - 4 e2(I))
    q = 9*(P1 - 2*(S1*S1-S2))
    e3 = lambda s: (s**3-3*s*S2+2*S3)/6
    red2 = P2 + 36*(e3(m)-e3(S1)) + q*(m-S1)
    return f1*red1/2 + f2*red2/3
def num_grad(fun, u, h=1e-6):
    g = np.zeros(len(u), complex)
    for j in range(len(u)):
        e = np.zeros(len(u), complex); e[j] = h
        dx = (fun(u+e)-fun(u-e))/(2*h); dy = (fun(u+1j*e)-fun(u-1j*e))/(2*h)
        g[j] = (dx+1j*dy)/2      # d/d ubar
    return g
rng = np.random.default_rng(1)
u0 = 0.35*(rng.normal(size=2*N+1)+1j*rng.normal(size=2*N+1))/np.sqrt(2)
m = np.sum(abs(u0)**2)
print("K(u;m(u))=P(u):", abs(Kp(u0, m)-P(u0)))
lin = modes.astype(float)**2
def rhs_full(u): return -1j*(lin*u+grad_P(u))
def rhs_red(y):
    u = y[:-1]
    g = num_grad(lambda z: Kp(z, m), u)
    dm = (Kp(u, m+1e-5)-Kp(u, m-1e-5))/2e-5
    return np.concatenate([-1j*(lin*u+g), [dm]])
def rk4(F, y, T, n):
    h = T/n
    for _ in range(n):
        k1 = F(y); k2 = F(y+h/2*k1); k3 = F(y+h/2*k2); k4 = F(y+h*k3)
        y = y+h/6*(k1+2*k2+2*k3+k4)
    return y
T = 1.0; n = 2000
uT = rk4(rhs_full, u0.copy(), T, n)
yT = rk4(rhs_red, np.concatenate([u0, [0]]), T, n)
print("Lemma 2.2: max|u(T)-exp(-i theta_*)w(T)| =", np.max(abs(uT-np.exp(-1j*yT[-1])*yT[:-1])), " theta_*(T)=", yT[-1].real)

# ---------- Lemma 3.2 ----------
def D(n, s, e=1): return sum(si*ni**(2*e) for si, ni in zip(s, n))
# (a) exhaustively for |modes|<=60
bad = 0; cnt = 0; mineven = 10**9
B = 40
for a in range(-B, B+1):
    for b in range(a, B+1):
        for c in range(-B, B+1):
            d = a+b-c
            if abs(d) > B or c > d: continue
            if {a, b} == {c, d}: continue
            cnt += 1
            w1 = max(abs(a), abs(b), abs(c), abs(d), 1)
            DD = abs(a*a+b*b-c*c-d*d)
            assert DD >= 2 and DD % 2 == 0
            if not (DD >= w1/8 or min(max(1, abs(z)) for z in (a, b, c, d)) >= w1/2): bad += 1
print("Lemma 3.2(a): cases", cnt, "violations", bad)
# (b): random, with adversarial choice of the three largest
random.seed(2)
viol = 0; tot = 0; worst = 9
for e in (1, 2, 3):
    worst = 9
    for trial in range(300000):
        r = random.choice([4, 6, 8, 10])
        w1 = random.randint((8*r)**2, (8*r)**2*random.choice([1, 2, 5, 20]))
        h = int(math.isqrt(w1)/(8*r)) if math.isqrt(w1)**2 == w1 else int(math.sqrt(w1)/(8*r))
        if h < 1: continue
        small = [random.randint(-h, h) for _ in range(r-3)]
        # signs: total zero; n1 has +
        signs = [1]*(r//2)+[-1]*(r//2); signs.remove(1); random.shuffle(signs)
        s2, s3, ss = signs[0], signs[1], signs[2:]
        s = sum(si*ni for si, ni in zip(ss, small))
        # n1 + s2 n2 + s3 n3 = -s
        # choose n2 adversarially (near n1, near -n1, near 0, near n1/2 or random)
        n1 = w1
        n2 = random.choice([n1-random.randint(0, 3), -n1+random.randint(0, 3), random.randint(-w1, w1), n1//2+random.randint(-3, 3), random.randint(-2*h-2, 2*h+2)])
        n3 = s3*(-s-n1-s2*n2)
        lam = [(n1, 1), (n2, s2), (n3, s3)]+list(zip(small, ss))
        k = {}
        for n_, si in lam: k[n_] = k.get(n_, 0)+si
        k = {a: b for a, b in k.items() if b}
        if not k: continue
        W1 = max(max(1, abs(a)) for a in k)
        w = sorted([max(1, abs(a)) for a, _ in lam], reverse=True)
        if w[3] > math.sqrt(W1)/(8*r): continue
        tot += 1
        DD = abs(sum(si*n_**(2*e) for n_, si in lam))
        worst = min(worst, DD/W1)
        if DD < W1/2: viol += 1
    print("Lemma 3.2(b)/(b') e=%d: tested %d violations %d, min |D|/w1 = %.3f" % (e, tot, viol, worst))
# (a') e=2,3
for e in (2, 3, 4):
    ce = min(1/8, 2.0**(3-2*e)); w = 9e99
    for a in range(-20, 21):
        for b in range(a, 21):
            for c in range(-20, 21):
                d = a+b-c
                if c > d or abs(d) > 20 or {a, b} == {c, d}: continue
                DD = abs(a**(2*e)+b**(2*e)-c**(2*e)-d**(2*e)); w1 = max(abs(a), abs(b), abs(c), abs(d))
                assert DD >= 2 and DD % 2 == 0
                w = min(w, DD/w1)
    print("(a') e=%d: min |D|/w1 = %.3f >= c_e = %.4f" % (e, w, ce))
# D=0 => |k|>=6 : exhaustive for |k|=4 done above ; smallest examples with |k|=6
ex = []
R = range(-5, 6)
for t in itertools.combinations_with_replacement(R, 3):
    for u in itertools.combinations_with_replacement(R, 3):
        if t < u and not set(t) & set(u) and sum(t) == sum(u) and sum(z*z for z in t) == sum(z*z for z in u): ex.append((t, u))
print("examples with |k|=6, D=0:", ex[:5], len(ex))
