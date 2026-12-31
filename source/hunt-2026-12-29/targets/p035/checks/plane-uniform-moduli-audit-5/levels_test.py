"""Independent exact test of Lemma 3.1 and of the 'two levels' step in Lemma 4.1 (second implementation, no common code with coherence*.py).
Points of a metric space (Z^2 with the sup metric, so that all numbers are integers), arbitrary T, D (D=0 only with T=lb), arbitrary subsets B_k of F_k.
eps = 1/EPS with EPS = 50 (the largest value allowed in 1.3) and also EPS = 3 for (a)-(d) and the two-level step (needs eps(1+2 eps)<1)."""
import random, sys
INF = float('inf')
def run(seed, trials, EPS):
    rng = random.Random(seed)
    st = dict(families=0, points=0, maxlevel=0, viol_a=0, viol_c=0, viol_d=0, pairs_d=0, viol_two=0, pairs_two=0, pairs_two_diff1=0, nonbase_d_fail=0)
    for _ in range(trials):
        M = rng.randint(3, 14); S = 10**60
        lb = 10**rng.randint(3, 10)*4
        pts = []
        # cluster centres at many scales; T values drawn from a short list so that equal T occur; many critical ratios EPS^j
        base = [lb*EPS**j*rng.choice([1, 1, 1, 2])*rng.choice([1, 1, 3])//rng.choice([1, 1, 2]) for j in range(rng.randint(1, 9))]
        base = [max(lb, b) for b in base]
        for i in range(M):
            if pts and rng.random() < .8:
                q = rng.choice(pts); s = rng.choice(base+[q['T'], 2*q['T'], q['T']*EPS, q['T']//EPS+1])
                x = (q['x'][0]+rng.choice([-1, 0, 1])*s*rng.randint(0, 100)//100, q['x'][1]+rng.choice([-1, 0, 1])*s*rng.randint(0, 100)//100)
            else:
                x = (rng.randint(-S, S)//10**rng.randint(0, 60), rng.randint(-S, S)//10**rng.randint(0, 60))
            T = rng.choice(base+[lb]) if not pts or rng.random() < .6 else rng.choice(pts)['T']
            if T == lb: D = 0
            else: D = max(1, T//2//2**rng.randint(0, 60)) if rng.random() < .8 else T//2
            pts.append(dict(x=x, T=T, D=D, k=None, b=False))
        d = lambda a, b: max(abs(a[0]-b[0]), abs(a[1]-b[1]))
        rem = list(pts); B = []; levels = []
        k = 0
        while rem:
            k += 1
            Bk = list(B); Rk = list(rem)
            dk = lambda x, Bk=Bk: min([max(d(x, p['x']), p['D']) for p in Bk], default=INF)
            Tk = lambda x, Rk=Rk: max([max(0, p['T']-d(x, p['x'])) for p in Rk], default=0)
            sk = lambda x, dk=dk, Tk=Tk: min(dk(x), Tk(x))
            levels.append((dk, Tk, sk))
            F = [p for p in rem if p['T']*EPS >= sk(p['x'])]
            for p in F: p['k'] = k; p['b'] = rng.random() < rng.choice([0.3, 0.7, 1.0])
            rem = [p for p in rem if p['k'] is None]
            B += [p for p in F if p['b']]
        st['families'] += 1; st['points'] += M; st['maxlevel'] = max(st['maxlevel'], k)
        tests = [p['x'] for p in pts]+[(p['x'][0]+rng.choice([-1, 1])*p['T']//rng.randint(1, 5), p['x'][1]) for p in pts]
        for x in tests:
            for j in range(k-1):
                sj = levels[j][2](x); 
                if not (levels[j+1][2](x) <= levels[j+1][1](x) and levels[j+1][1](x)*EPS <= sj and levels[j+1][0](x) <= levels[j][0](x)): st['viol_a'] += 1
        for p in pts:
            kp = p['k']
            if levels[kp-1][2](p['x']) > EPS*p['T'] or levels[kp-1][2](p['x']) <= 0: st['viol_c'] += 1
            for j in range(kp-1):
                if not (levels[j][2](p['x']) > EPS*p['T']): st['viol_c'] += 1
            for o in pts:
                if o['k'] < kp and max(d(p['x'], o['x']), o['D']) <= EPS*p['T']:
                    if o['b']:
                        st['pairs_d'] += 1
                        if o['k'] != kp-1: st['viol_d'] += 1
                    elif o['k'] != kp-1: st['nonbase_d_fail'] += 1
                if o is not p and o['T'] == p['T'] and d(p['x'], o['x']) <= 2*p['T']:
                    st['pairs_two'] += 1
                    if abs(o['k']-kp) == 1: st['pairs_two_diff1'] += 1
                    if abs(o['k']-kp) >= 2: st['viol_two'] += 1
    return st
if __name__ == "__main__":
    for EPS in (50, 3, 1000):
        for seed in (1, 2):
            print("1/eps =", EPS, run(seed, int(sys.argv[1]) if len(sys.argv) > 1 else 20000, EPS), flush=True)
