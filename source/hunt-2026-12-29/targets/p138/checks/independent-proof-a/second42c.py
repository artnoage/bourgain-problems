# Check of my second derivation of Lemma 4.2(c): |sum k_n/a_n| <= 9 X^{theta-2} |k.n^2| G(X) for X >= 12 q^2 Q^2 (at most 3 far legs),
# i.e. a numerical constant instead of p_i; also |k.n^2| >= X/2 at least. mpmath, 60 digits.
import random, mpmath as mp
mp.mp.dps = 60
random.seed(5)
def run(theta, lam0, trials):
    Q = int(mp.ceil((mp.mpf(9)/2*lam0)**(1/theta))); worst = 0; wk = None; wd = 1e9; cnt = {}
    for _ in range(trials):
        near = random.choice([0, 1, 2, 3, 4, 5]); nf = random.choice([2, 3, 3, 3])
        if near+nf < 4: near = 4-nf
        q = near+nf
        if q % 2: near += 1; q += 1
        Xmin = 12*q*q*Q*Q
        signs = [1]*(q//2)+[-1]*(q//2); random.shuffle(signs)
        legs = [(random.randint(-Q+1, Q-1) if random.random() < .7 else random.choice([-1, 1])*(Q-1-random.randint(0, 2)), s) for s in signs[:near]]
        R1 = sum(s*n for n, s in legs); fs = signs[near:]
        X = Xmin*random.choice([1, 1, 2, 7, 1000])+random.randint(0, 50)
        if nf == 2:
            f1 = random.choice([-1, 1])*X
            f2 = -(R1+fs[0]*f1)*fs[1]; far = [(f1, fs[0]), (f2, fs[1])]
        else:
            f1 = random.choice([-1, 1])*X
            typ = random.choice(['tiny', 'small', 'thr', 'mid', 'big'])
            Y = {'tiny': random.randint(Q, 3*Q), 'small': random.randint(Q, 40*Q), 'thr': int(X**(1-theta)*random.uniform(.3, 3)), 'mid': int(X*random.random()), 'big': X-random.randint(0, 5*Q)}[typ]
            if random.random() < .5: f2 = random.choice([-1, 1])*max(Y, Q)
            else: f2 = f1+random.choice([-1, 1])*Y if typ != 'big' else f1-random.randint(-9, 9)
            f3 = -(R1+fs[0]*f1+fs[1]*f2)*fs[2]; far = [(f1, fs[0]), (f2, fs[1]), (f3, fs[2])]
        k = {}
        for n, s in legs+far: k[n] = k.get(n, 0)+s
        k = {n: v for n, v in k.items() if v}
        if not k: continue
        assert sum(k.values()) == 0 and sum(n*v for n, v in k.items()) == 0
        XX = max(abs(n) for n in k); qq = sum(map(abs, k.values()))
        if sum(abs(v) for n, v in k.items() if abs(n) >= Q) > 3 or XX < 12*qq*qq*Q*Q: continue
        D = abs(sum(v*n*n for n, v in k.items()))
        S = abs(sum(v*mp.exp(2*mp.mpf(abs(n))**theta-2*mp.mpf(XX)**theta) for n, v in k.items()))
        r = float(S/(mp.mpf(XX)**(theta-2)*D)); wd = min(wd, D/XX); cnt[nf] = cnt.get(nf, 0)+1
        if r > worst: worst, wk = r, k
    print(f"theta={mp.nstr(theta,4)} lam0={lam0} Q={Q}: tested {cnt}, max ratio {worst:.3f} (bound 9), min |k.n^2|/X = {wd:.3f}, worst k = {wk}")
run(mp.mpf(1)/2, 4, 20000); run(mp.mpf(1)/2, 40, 20000); run(mp.mpf(1)/3, 6, 20000); run(mp.mpf(1)/5, 10, 10000)
for m in range(3, 9):
    k = {}
    for n, v in ((m*m-m, 1), (m*m-m+1, -1), (m, 1), (1-m, 1), (0, -2)): k[n] = k.get(n, 0)+v
    assert sum(k.values()) == 0 == sum(n*v for n, v in k.items()) == sum(n*n*v for n, v in k.items()) and sum(map(abs, k.values())) == 6
print("exact 6-leg resonances with far modes ~ m^2: k = e_{m^2-m}-e_{m^2-m+1}+e_m+e_{1-m}-2e_0, k.n^2=0 for m=3..8: ok")
