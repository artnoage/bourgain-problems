# Random attack on Lemma 4.4(b) and Lemma 4.6 (numerical evidence only, floating point).
# Lemma 4.6: single monomials with charge and momentum 0; the new quasi-norm is computed exactly
# (sum over the expansion), and compared with the bound of the proof.
# Lemma 4.4(b): one far and one close dynamic mode, two spectators, truncated Taylor arithmetic.
import math, random, sys, itertools
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
s = 0.1
br = lambda n: max(1, abs(n))
def d(i, j): return 1 if i == j else max(br(i), br(j))

# ---------------------------------------------------------------- Lemma 4.6(b) and (a), h in Lambda
CZ = 200 ** (s/2) * math.exp(s) * sum((math.e/8) ** (s*a) for a in range(2000))
c3 = CZ ** (-2/s)                       # C R^{s/2} <= 1
def binom_half(m, a):                   # binom(m/2, a)
    r = 1.0
    for i in range(a): r *= (m/2 - i)/(i+1)
    return r

MOMENTUM = True
def random_monomial(modes_c, modes_f):
    """random list of letters with charge 0 and (if MOMENTUM) momentum 0"""
    while True:
        r = random.choice([2, 4, 4, 6, 6, 8, 10])
        L = [(random.choice(modes_c + modes_f), random.choice([1, -1])) for _ in range(r-1)]
        ch = sum(x[1] for x in L); mo = sum(x[0]*x[1] for x in L)
        if abs(ch) != 1: continue
        last = (mo*ch, -ch)             # total charge 0, total momentum mo - mo = 0
        if not MOMENTUM: last = (random.choice(modes_c + modes_f), -ch)
        if last[0] in modes_c or last[0] in modes_f:
            return L + [last]

def test46(trials):
    worst_b = worst_10 = worst_a = 0.0
    for _ in range(trials):
        N = random.choice([4, 8, 16, 40])
        cut = random.choice([1, 2, 3])
        modes = random.sample(range(-N, N+1), min(2*N+1, random.choice([4, 6, 9, 15])))
        modes_c = [j for j in modes if abs(j) <= cut and random.random() < 0.8]
        modes_f = [j for j in modes if j not in modes_c]
        if not modes_f: continue
        up = 10 ** random.uniform(-4, 0); um = up * 10 ** random.uniform(-12, -1)
        u = {j: math.exp(random.uniform(math.log(um), math.log(up))) for j in modes}
        expo = random.uniform(0, 12)
        R = {j: 1.0 for j in modes_c}
        for j in modes_f: R[j] = c3 * br(j) ** (-expo) * 10 ** random.uniform(-3, 0)
        CR = random.choice([1.0, 2.0, 5.0, 12.0])
        CL = 1.0
        for j in modes:
            for jp in modes:
                rmin = max(2, math.ceil(br(j)/br(jp)))
                CL = max(CL, R[jp]/(rmin**CR * R[j]))
        ut = {j: R[j]*u[j] for j in modes}
        Jq = {j: math.exp(random.uniform(math.log(8), math.log(200))) for j in modes_f}  # tilde J / tilde u
        sig = random.uniform(0, 0.9); de = random.uniform(0.01, 1-sig)
        L = random_monomial(modes_c, modes_f) if modes_c or modes_f else None
        # letters: close: e^{+-i theta} (charge letter), far: z, zbar;  extra y-letters for close modes
        cnt = {}
        for (j, e) in L: cnt.setdefault(j, [0, 0]); cnt[j][0 if e > 0 else 1] += 1
        ys = {j: random.choice([0, 0, 1, 2]) for j in modes_c}
        kap = {j: (cnt[j][0]-cnt[j][1]) for j in cnt}
        deg = 0; supp = set()
        for j in modes_c:
            k = abs(kap.get(j, 0)); deg += k + ys[j]
            if k + ys[j]: supp.add(j)
        for j in modes_f:
            if j in cnt: deg += sum(cnt[j]); supp.add(j)
        if not supp: continue
        far = [j for j in modes_f if j in cnt]
        # (4.10)
        rho = 1.0
        for j in far: rho *= R[j] ** (sum(cnt[j])/2)
        for h in supp: worst_10 = max(worst_10, rho/(CL * max(deg, 2)**CR * R[h]))
        # old quasi-norm of the monomial with coefficient 1, e = empty
        uA = min(u[j] for j in supp)
        logold = -s*math.log(uA) + s*(sig+de)*deg
        # (b): exact new quasi-norm.  z^al zb^be = (Jt/u)^{m/2} sum_a binom(m/2,a) (ut/Jt)^a y^a e^{-i(al-be)theta}
        base = {}
        for j in far:
            m = sum(cnt[j]); k = abs(cnt[j][0]-cnt[j][1])
            pre = (Jq[j]*R[j]) ** (s*m/2) * math.exp(s*sig*k)
            q = math.exp(s*sig) * Jq[j] ** (-s)
            tot = 0.0; a = 1; b = m/2; term = b
            while a < 400 and abs(term) > 0:
                tot += abs(term)**s * q**a
                term *= (m/2 - a)/(a+1); a += 1
            t0 = pre; t1 = pre*tot
            if k == 0: base[j] = (t0, t1)       # (mode absent, mode present)
            else: base[j] = (0.0, t0+t1)
        clos = [j for j in supp if j in modes_c]
        fixed = math.exp(s*sig*sum(abs(kap.get(j, 0))+ys[j] for j in clos))
        new = 0.0
        for pat in itertools.product([0, 1], repeat=len(far)):
            w = fixed; present = list(clos)
            for j, p in zip(far, pat):
                w *= base[j][p]
                if p: present.append(j)
            if w == 0: continue
            um_ = min([ut[j] for j in present]) if present else up
            new += w * um_**(-s)
        # bound of the proof: C^2 (CL r^CR)^s e^{s sig r}/u(A)^s
        bound = 2*s*math.log(CZ) + s*math.log(CL) + s*CR*math.log(max(deg, 2)) + s*sig*deg - s*math.log(uA)
        worst_b = max(worst_b, math.exp(math.log(new) - bound))
        # the statement with (14.9): C (C_R/delta)^{s C_R} C_L^s
        bound2 = 2*s*math.log(CZ) + s*math.log(CL) + s*CR*math.log(max(CR/de, 1)) + logold
        assert (not MOMENTUM) or math.log(new) <= bound2 + 1e-9 or CR/de < 1, (new, bound2)
        # (a), h in Lambda, e = empty: |F| rho / ut_h <= CL r^CR / u(A)
        for h in supp:
            worst_a = max(worst_a, (rho/ut[h]) / (CL*max(deg, 2)**CR/uA))
    return worst_10, worst_a, worst_b

# ---------------------------------------------------------------- Lemma 4.4(b)
DEG = 7
def mul(f, g):
    h = [[0.0]*(DEG+1-i) for i in range(DEG+1)]
    for i in range(DEG+1):
        for j in range(DEG+1-i):
            c = f[i][j]
            if c == 0: continue
            for a in range(DEG+1-i-j):
                for b in range(DEG+1-i-j-a):
                    h[i+a][j+b] += c*g[a][b]
    return h
def zero(): return [[0.0]*(DEG+1-i) for i in range(DEG+1)]
def test44(trials):
    worst = 0.0; done = 0
    C0 = 2*math.exp(2*s) + 6            # constant of the proof: [[g^iota - g_0]] <= C0 #Lambda D^s
    for _ in range(trials):
        up = 10 ** random.uniform(-3, 0); um = up*10 ** random.uniform(-6, -0.5)
        u = [math.exp(random.uniform(math.log(um), math.log(up))) for _ in range(2)]
        Q = (4*math.e**(2*s)) ** (1/s) * random.uniform(1.0, 10.0)
        i, j = random.choice([(3, 5), (4, 4), (7, 20)])
        dij = d(i, j); sig = random.uniform(0, 1)
        D = 10 ** random.uniform(-3, 3)
        # extremal data: Taylor coefficients allowed by the hypotheses (all with the largest size, positive):
        g = {}
        for e in ('0', '1', '2', '12'): g[e] = zero()
        for a in range(DEG+1):
            for b in range(DEG+1-a):
                n = a+b
                if n:
                    uj = min(([u[0]] if a else [])+([u[1]] if b else []))
                    g['0'][a][b] = D*uj*Q**(1-n)
                g['1'][a][b] = D*Q**(-n)/br(i); g['2'][a][b] = D*Q**(-n)/br(j)
                g['12'][a][b] = D*Q**(-n)/(um*dij)
        # smallest chi allowed: C #Lambda (u^+ D)^s <= chi^s with C = 2 C0
        chi = up*D*(2*C0*2) ** (1/s)
        # h = 1/(chi - g): all signs equal, the worst case for 1/g
        # with g = chi - G:  1/g = sum G^r / chi^{r+1}
        G = {e: [[x/chi for x in row] for row in g[e]] for e in g}
        inv0 = zero(); inv0[0][0] = 1.0; P = inv0
        tot = {e: zero() for e in g}; pw = {e: zero() for e in g}; pw['0'][0][0] = 1.0
        for r in range(12):
            for e in g:
                for a in range(DEG+1):
                    for b in range(DEG+1-a): tot[e][a][b] += pw[e][a][b]
            new = {}
            new['0'] = mul(pw['0'], G['0'])
            def add(*fs):
                z = zero()
                for f in fs:
                    for a in range(DEG+1):
                        for b in range(DEG+1-a): z[a][b] += f[a][b]
                return z
            new['1'] = add(mul(pw['0'], G['1']), mul(pw['1'], G['0']))
            new['2'] = add(mul(pw['0'], G['2']), mul(pw['2'], G['0']))
            new['12'] = add(mul(pw['0'], G['12']), mul(pw['12'], G['0']), mul(pw['1'], G['2']), mul(pw['2'], G['1']))
            pw = new
        om = {'1': 1/br(i), '2': 1/br(j), '12': 1/(um*dij)}
        S = 0.0
        for e in g:
            for a in range(DEG+1):
                for b in range(DEG+1-a):
                    c = tot[e][a][b]
                    if c <= 0: continue
                    if e == '0': w = min(([u[0]] if a else [])+([u[1]] if b else [])) if a+b else up
                    else: w = om[e]
                    # degree: |m| <= 2(a+b)
                    S += (c/(chi*w))**s * math.exp(2*s*sig*(a+b))
        worst = max(worst, up**s*S/(2*chi**(-s))); done += 1
    return worst, done

w10, wa, wb = test46(20000)
print("Lemma 4.6: C_Z = %.3f, c_3 = %.2e" % (CZ, c3))
print("  (4.10):   largest quotient rho/(C_L r^C_R R_h)         = %.4f (<= 1 expected)" % w10)
print("  4.6(a):   largest quotient of the terms with h in Lambda = %.4f (<= 1 expected)" % wa)
print("  4.6(b):   largest quotient new/(bound of the proof)      = %.4f (<= 1 expected)" % wb)
MOMENTUM = False
print("  control without conservation of momentum (only (4.10)):   = %.3g (must be > 1)" % test46(20000)[0])
MOMENTUM = True
w, n = test44(40)
print("Lemma 4.4(b): %d trials with extremal coefficients, largest quotient (u^+)^s[[1/g]]/(2 chi^-s) = %.4f (<= 1 expected)" % (n, w))
