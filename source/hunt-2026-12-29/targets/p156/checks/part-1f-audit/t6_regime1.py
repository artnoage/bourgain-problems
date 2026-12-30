"""T6. Regime I on exact resonances.  For every exact zero X of the block determinant near x_* (all M_* of them) and energies with
A^(M_*-1) >= mu*lam^0.3:
 (a) distance to the nearest Rouche zero xi_j of v_*-nu-mu c_*:  D := |xi-xi_j|/A ;  compare with (mu/A^(M_*-1))^(1/M_*)   (Step 3)
 (b) (F.15): E15 := | lam^2 (v(X)-v(Xbar))/A - rhat(Y) |  compared with D + lam^-4/A   (must stay bounded for Y away from the small denominators)
 (c) rhat is not constant: oscillation of arctan(rhat) over 41 values of Y  (Lemma F4)
Also degenerate energies nu = -mu c_* + s*mu^(1.0) etc. for M_*=1, and nu=0 exactly."""
from t2_exact import *
mp.dps = 90
def rouche(P, Ms, nu, mu, tc):
    deg = Ms+6; co = [tc[j] for j in range(deg+1)]; co[0] = -nu-mu*P['cs']
    if co[0] == 0: return [mpf(0)]*Ms
    rts = sorted(m.polyroots(co[::-1], maxsteps=3000, extraprec=800), key=abs)[:Ms]
    out = []
    G = lambda xi: P['v'](P['xs']+xi)-P['es']-nu-mu*P['cs']
    for x in rts:
        for _ in range(60):
            hh = mpf(10)**-40*max(abs(x), mpf(10)**-30); d = (G(x+hh)-G(x-hh))/(2*hh)
            if d == 0: break
            dx = G(x)/d; x = x-dx
            if abs(dx) < mpf(10)**-60*max(abs(x), mpf(10)**-40): break
        out.append(x)
    return out
def rhat(P, Ab, th, nu, mu, Y, io):
    W, N = WN(P, th*Ab, nu, mu, Y, io); return (N-P['cs']*W)/(Ab*W)
if __name__ == '__main__':
    for nm in POT:
        P, Ms = POT[nm]; tc = taylor_v(P, Ms+8); tc[0] = mpf(0); cs = P['cs']
        for nl, nr, io in [(4, 5, (1, 1)), (1, 5, (1, 0)), (4, 1, (0, 1))]:
            res = {}
            for trial in range(4):
                while True:
                    Y = mpf(random.random())
                    if min(abs(P['v'](site(P, P['xs'], Y, j))-P['es']) for j in list(range(-nl, 0))+list(range(1, nr+1))) > 0.03: break
                for ex in (0.6, 1, 1.5, 2, None):
                    sg = random.choice([-1, 1])*mpf(random.uniform(0.5, 2))
                    for lam in (mpf(10)**3, mpf(10)**5, mpf(10)**7):
                        mu = lam**-2; nu = mpf(0) if ex is None else -mu*cs+sg*lam**(-mpf(ex)); e = P['es']+nu
                        rz = rouche(P, Ms, nu, mu, tc)
                        for xi in roots_near(P, Ms, Y, nu, mu, nl, nr, tc):
                            A = max(abs(xi), abs(nu), mu)
                            if Ms > 1 and A**(Ms-1) < mu*lam**mpf('0.3'): continue
                            xb_ = min(rz, key=lambda z: abs(z-xi)); D = abs(xi-xb_)/A
                            e15 = abs(lam**2*(P['v'](P['xs']+xi)-P['v'](P['xs']+xb_))/A-rhat(P, A, xb_/A, nu, mu, Y, io))
                            vals = [m.atan(rhat(P, A, xb_/A, nu, mu, mpf(i)/41+mpf('0.003'), io)) for i in range(41)]
                            osc = max(abs(z-vals[0]) for z in vals)
                            k = int(m.log10(lam)+0.5); o = res.setdefault(k, [mpf(0), mpf(0), mpf(9), 0])
                            o[0] = max(o[0], D/(mu/A**(Ms-1))**(mpf(1)/Ms)); o[1] = max(o[1], e15/(D+lam**-4/A)); o[2] = min(o[2], osc); o[3] += 1
            print(nm, io, ' | '.join('lam=1e%d: (a) %s (b) %s (c) %s n=%d' % (k, m.nstr(o[0], 3), m.nstr(o[1], 4), m.nstr(o[2], 3), o[3]) for k, o in sorted(res.items()))); sys.stdout.flush()
