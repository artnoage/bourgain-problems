"""3.4 on random symmetric A_3^- points in the normal form 3.1 (60 digits): eigenvector of D(k)C along the level curve and along X=0.
Checks: (i) (3.1)-solution: first two components of chi = (i rho/tau)(-1/v_1,1/v_2), third rho^2, <phi,psi> -> 1/(2 tau v_1 v_2 a b);
(ii) Taylor coefficients of the normalised eigenvector along the null direction: order 1 is P-odd and /= 0, order 2 has a P-even part /= 0 which equals that of the level curve"""
import mpmath as mp, random
mp.mp.dps = 60
I = mp.mpc(0, 1)
def herm(rows): return mp.matrix(rows)
for seed in range(1, 7):
    R = random.Random(seed); g = lambda lo, hi: mp.mpf(R.uniform(lo, hi))
    a = mp.sqrt(g(.2, .8)); b = mp.sqrt(1-a*a); v1 = g(.4, 1.5); v2 = g(.4, 1.5)*R.choice((1, -1)); tau = g(.4, 1.5)*R.choice((1, -1)); sg = R.choice((1, -1)); T00 = -sg*g(.3, 1.5)
    T = mp.matrix([[sg*v1*v1, sg*v1*v2+I*tau, 0], [sg*v1*v2-I*tau, sg*v2*v2, 0], [0, 0, T00]]); s2 = mp.sqrt(2)
    phi = mp.matrix([a, a, b, b])/s2; e = [mp.matrix([1, -1, 0, 0])/s2, mp.matrix([0, 0, 1, -1])/s2, mp.matrix([b, b, -a, -a])/s2]; Q = mp.matrix(4, 3)
    for j in range(3):
        for i in range(4): Q[i, j] = e[j][i]
    V = (T+I*mp.eye(3))*(T-I*mp.eye(3))**-1; C = phi*phi.H+Q*V*Q.H; P = mp.matrix([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]]); assert mp.norm(P*C*P-C) < 1e-50 and mp.norm(C*C.H-mp.eye(4)) < 1e-50
    D = lambda k: mp.diag([mp.expj(k[0]), mp.expj(-k[0]), mp.expj(k[1]), mp.expj(-k[1])])
    lev = lambda k: mp.det(mp.eye(4)-D(k)*C)
    out = []
    for rho in (mp.mpf(10)**-6, mp.mpf(10)**-7):
        # level curve point with u_1 = rho v_2 fixed: b cot(k_1/2) = 1/u_1, -a cot(k_2/2) = 1/u_2, u_2 = rho v_1 (1+c rho)
        k1 = 2*mp.atan(b*rho*v2); f = lambda c: lev([k1, 2*mp.atan(-a*rho*v1*(1+c*rho))])/rho**4
        # real branch: sg (v1 u1 - v2 u2)^2 + tau^2 T00 u1^2 u2^2 = 0 -> u2 = u1 v1/v2 -+ ...
        u1 = rho*v2; k = mp.sqrt(-T00*tau**2/sg); u2 = v1*u1/(v2+k*u1); c0 = (u2/(rho*v1)-1)/rho; c = mp.findroot(f, (c0, c0*(1+mp.mpf('1e-3'))+mp.mpf('1e-9')), tol=1e-30, maxsteps=60)
        kk = [k1, 2*mp.atan(-a*rho*v1*(1+c*rho))]; M = D(kk)*C-mp.eye(4); U, S, Vh = mp.svd_c(M); psi = Vh.H[:, 3]; ch = (C-mp.eye(4))*psi; w = Q.H*ch; sc = rho**2/w[2]; psi *= sc; w *= sc
        out.append((abs(w[0]/(I*rho/tau*(-1/v1))-1), abs(w[1]/(I*rho/tau/v2)-1), abs((phi.H*psi)[0]*(2*tau*v1*v2*a*b)-1), S[3], psi/(phi.H*psi)[0]))
    ps = out[1][4]; od = (ps-P*ps)/2; ev = (ps+P*ps)/2-phi
    pred1 = Q[:, 0:2]*((T[0:2, 0:2]-I*mp.eye(2))*mp.matrix([-1/v1, 1/v2]))*(I/tau)/(2*I)*(2*tau*v1*v2*a*b); pred2 = Q[:, 2]*(T00-I)/(2*I)*(2*tau*v1*v2*a*b); r = mp.mpf(10)**-7
    print('seed', seed, 'residual', mp.nstr(out[1][3], 2), '| rel. deviations at rho=1e-6, 1e-7:', [mp.nstr(x, 2) for x in out[0][:3]], [mp.nstr(x, 2) for x in out[1][:3]], '| odd part/rho against formula', mp.nstr(mp.norm(od/r-pred1)/mp.norm(pred1), 2), ' even part/rho^2 against formula', mp.nstr(mp.norm(ev/r**2-pred2)/mp.norm(pred2), 2))
