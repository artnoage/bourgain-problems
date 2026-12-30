"""(10.10), (10.11), (10.28), existence of R(r), action of nu_1: evaluated with the vectors of lin_alg_exact.py (100 digits).
usage: python3 data_checks.py      Evidence for the constants being independent of m (and, where claimed, of B)."""
import sys, io, contextlib, runpy
import mpmath as mp
mp.mp.dps = 100
q = lambda z: mp.mpf(int(z.numerator))/int(z.denominator)
rows = {}
for r in (1, 2, 3, 4):
    for B in (4, 5, 9, 20):
        for m in (5, 8, 16):
            if (r >= 3 and m == 16): continue
            sys.argv = ['x', str(r), str(B), str(m)]
            with contextlib.redirect_stdout(io.StringIO()): G = runpy.run_path('lin_alg_exact.py')
            d = r+9; kap = mp.mpf(B)**(-m); n1, n2 = G['nE1'], G['nE2']
            E1 = lambda n: q(G['Fr'](G['E1'].get(n, 0)))/n1
            E2 = lambda n: q(G['Fr'](G['E2'].get(n, 0)))/n2
            J0 = lambda n: q(G['Fr'](G['J0'][n]))
            cells = {u: G['cell'](G['t_of_u'](u)) for u in range(1, 2*m+1)}
            low = [n for u in cells for n in cells[u]]+G['stat'](0)
            Rmax = min(J0(n)/2/mp.sqrt(E1(n)**2+E2(n)**2) for n in low if E1(n) != 0 or E2(n) != 0)
            rows[(r, B, m)] = (Rmax, G, E1, E2, J0, cells, low, kap, d)
    R = min([mp.mpf(1)/16]+[v[0] for k, v in rows.items() if k[0] == r])
    print(f"r={r}: largest admissible R over all tested (B,m): min={mp.nstr(min(v[0] for k,v in rows.items() if k[0]==r),5)}, max={mp.nstr(max(v[0] for k,v in rows.items() if k[0]==r),5)}; used R={mp.nstr(R,5)}")
    for (r_, B, m), (Rm, G, E1, E2, J0, cells, low, kap, d) in rows.items():
        if r_ != r: continue
        a0 = kap**(2*r-1); a1 = mp.pi/4; ex = lambda n, al: J0(n)+R*(mp.cos(al)*E1(n)+mp.sin(al)*E2(n))
        def mm(n):
            c = [a0/2, mp.pi/3]; s = mp.atan2(E2(n), E1(n)) if (E1(n) != 0 or E2(n) != 0) else None
            if s is not None: c += [x for x in (s, s+mp.pi) if a0/2 < x < mp.pi/3]
            v = [ex(n, x) for x in c]; return min(v), max(v)
        ok1010 = all(mp.mpf('.5')*J0(n)-mp.mpf(10)**-80 <= mm(n)[0] and mm(n)[1] <= mp.mpf('1.5')*J0(n)+mp.mpf(10)**-80 for n in low)
        allC = G['C']; lo = min(mm(n)[0] for n in allC); hi = max(mm(n)[1] for n in allC)
        elo = mp.log(lo)/mp.log(kap)
        ap = [(ex(n, 2*a0))*mp.mpf(B)**(mp.mpf(2*r*abs(n))/d) for n in allC]; cst = max(ap)/mp.mpf(B)**(2*r+1)
        nu1 = G['node'](1); assert nu1 == 2*r+16
        gain = R*E2(nu1)*mp.sin(mp.pi/5)
        wrong = max((ex(n, a1))*mp.mpf(B)**(mp.mpf(2*r*abs(n))/d) for n in allC)
        print(f"   B={B:2d} m={m:2d}: (10.10) {ok1010}; min J^- = kappa^{mp.nstr(elo,5)} (claim: exponent <= {2*r+1}), max J^+ = {mp.nstr(hi,4)}; (10.28): max J e^(2a'|nu|)/B^(2r+1) = {mp.nstr(cst,4)}; J_nu1 at the end >= {mp.nstr(gain,4)}; same maximum for alpha_1 instead of alpha_0: {mp.nstr(wrong,3)}")
