# Test of Lemma 4.2(c) in its real regime (theta = 1/100, huge modes), with 4000 digits; also theta=1/2, 1/3 with moderate modes.
import random, itertools, sys
sys.set_int_max_str_digits(0)
import mpmath as mp
random.seed(7)

def ratio(legs, lam0, theta, p):
    """legs: list of (n, s). returns |sum k/a| / (p <n1>^{theta-2} |k.n^2| / a_{n1}), everything divided by G(X)"""
    X = max(abs(n) for n, s in legs)
    k2 = abs(sum(s*n*n for n, s in legs))
    assert sum(s for n, s in legs) == 0 and sum(s*n for n, s in legs) == 0
    st = {}
    for n, s in legs:
        assert st.get(n, s) == s; st[n] = s
    if k2 == 0: return None
    XT = mp.mpf(X)**theta
    S = mp.mpf(0)
    for n, s in legs:
        S += s*mp.e**(2*(mp.mpf(abs(n))**theta-XT))
    R = p*mp.mpf(1+X)**(theta-2)*k2
    return abs(S)/R, X, k2

def run(theta, lam0, q, i, digits, trials, Cp):
    mp.mp.dps = digits
    theta = mp.mpf(theta)
    l1 = mp.mpf(lam0)*mp.mpf('1.01')**(i+1)
    Q = int(mp.floor((mp.mpf('5.5')*l1-lam0)**(1/theta)))+1      # near legs: |n| < Q
    p = Cp*(q*q*Q*Q+1)
    # check of the 'lambda_0 large' condition used in the proof
    x = mp.mpf(p)/4
    cond = (1-mp.mpf(2)**(-theta))*x**theta >= 3*mp.log(x)
    worst = mp.mpf(0); wl = None
    Xs = [p, p+1, 2*p, p**2, 10*p**3]
    for _ in range(trials):
        X = random.choice(Xs)+random.randint(0, 5)
        far = random.choice([2, 3, 3, 3])
        nn = q-far
        # near legs
        near = [(random.randint(-(Q-1), Q-1), 1) for _ in range(nn)]
        far_signs = random.choice([(1, -1)] if far == 2 and q % 2 == 0 else [(1, 1, -1)])
        s0 = -sum(far_signs)
        # signs of near legs with sum s0
        plus = (nn+s0)//2
        if (nn+s0) % 2: continue
        sg = [1]*plus+[-1]*(nn-plus); random.shuffle(sg)
        near = [(n, s) for (n, _), s in zip(near, sg)]
        R1 = sum(s*n for n, s in near)
        if far == 2:
            f1 = random.choice([1, -1])*X; f2 = f1+R1
            legs = near+[(f1, 1), (f2, -1)]
        else:
            g1 = random.choice([1, -1])*X
            mode = random.randint(0, 5)
            Xt = int(mp.mpf(X)**(1-theta))
            if mode == 0: g2 = -R1+random.choice([1, -1, 2, -2])          # B = 1, 2 (then g2 may be near: skip)
            elif mode == 1: g2 = random.choice([1, -1])*(Q+random.randint(0, 3))
            elif mode == 2: g2 = random.choice([1, -1])*(Xt+random.randint(0, 3))
            elif mode == 3: g2 = random.choice([1, -1])*(X//2+random.randint(-2, 2))
            elif mode == 4: g2 = -g1-R1+random.choice([1, -1])*(Q+random.randint(0, 9))
            else: g2 = random.choice([1, -1])*random.randint(Q, X)
            g3 = g1+g2+R1
            if abs(g2) < Q or abs(g3) < Q: continue
            legs = near+[(g1, 1), (g2, 1), (g3, -1)]
        try: r = ratio(legs, lam0, theta, p)
        except AssertionError: continue
        if r is None: 
            print("k.n^2=0 with far legs!", legs); continue
        if r[0] > worst: worst = r[0]; wl = (far, mp.nstr(mp.mpf(r[1]), 5), mp.nstr(mp.mpf(r[2]), 5))
    print(f"theta={mp.nstr(theta,4)} lam0={lam0} q={q} i={i} Q~{mp.nstr(mp.mpf(Q),3)} p~{mp.nstr(mp.mpf(p),3)} cond={cond} worst ratio (must be <=1): {mp.nstr(worst,6)}", wl)
    return worst

run('0.01', 10**8, 4, 0, 6000, 400, 200)
run('0.01', 10**8, 6, 0, 6000, 400, 200)
run('0.01', 10**8, 40, 5, 6000, 300, 200)
run('0.005', 10**6, 6, 0, 9000, 200, 200)
run('0.5', 30, 6, 0, 60, 20000, 200)
run('0.5', 30, 4, 0, 60, 20000, 200)
run('0.3333333', 40, 8, 1, 80, 20000, 200)
