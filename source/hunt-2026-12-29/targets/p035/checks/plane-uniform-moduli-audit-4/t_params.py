"""Order of the parameters in [P], 1.3.  All parameters are chosen in the order of the text, each one from the PRECEDING ones only
(the function `need` records on which names a choice depends and refuses names that do not exist yet).  Then ALL inequalities found in
Sections 2 to 7 are checked with mpmath (arbitrary exponents)."""
from mpmath import mp, mpf, log, ceil, sqrt
mp.prec = 400
V = {}; order = []; dep = {}
def choose(name, f, *names):
    for q in names: assert q in V, (name, 'uses', q, 'before it is chosen')
    V[name] = mpf(f(*[V[q] for q in names])); order.append(name); dep[name] = names
C = mpf(1000); c = 1/C           # absolute constants (large / small)
M_F = lambda r: r**2; M_G = lambda r: r**2
delta = mpf(1)/2; Abar = mpf(7)
V['delta'] = delta; V['Abar'] = Abar
choose('b0', lambda: 3)
choose('Astar', lambda A: 200*(A+1), 'Abar'); choose('A0', lambda a: a+1, 'Astar')
def eps_n(n):
    r = ceil((n/2)**(mpf(1)/3)); return min(1/x+M_G(x)/n for x in (r, r+1, max(r-1, 1)))
def ch_n(A0, d):
    n = mpf(2)
    while not A0*eps_n(n) < d/8: n *= 2
    return n
choose('n', ch_n, 'A0', 'delta')
choose("e'", lambda d, A0: d/(100*A0), 'delta', 'A0'); choose('vk', lambda d, A0: d/(32*A0), 'delta', 'A0')
choose('beta0', lambda v, d, A0: v*d/(64*A0), 'vk', 'delta', 'A0')
c0 = mpf(1)/1000
choose('th0', lambda n: c0/n, 'n'); choose('H', lambda t: ceil(1/t), 'th0'); choose('beta5', lambda t, e: t*e/100, 'th0', "e'"); choose('beta', lambda b: c0*b, 'beta0')
choose('KA', lambda e, b: 128/e+C/b, "e'", 'beta')
choose('tau', lambda t, e, b, K: t*e*b/(800*12*K), 'th0', "e'", 'beta5', 'KA')
def ch_C0(KA, tau, beta, th0, e):
    j = ceil(log(4/tau, 2)); Ctau = 4*j*2**j/tau**2
    tot = log(6*KA/(beta/16), 2)+2 + 4*3*Ctau + 1 + (100/(th0*e))**2+4*3*Ctau+2       # number of the intervals and phases, mean value
    return ceil(16*tot/beta)+2
choose('C0', ch_C0, 'KA', 'tau', 'beta', 'th0', "e'")
choose('beta1', lambda b, K, H, C0, b0_: min(c*b/K, (c*b0_/(H*C0))**2), 'beta', 'KA', 'H', 'C0', 'beta0')
choose('K0', lambda C0, KA, b1: mpf(2)**int(C0+2)*KA/b1, 'C0', 'KA', 'beta1')
choose('K2', lambda e, b1: 100/(e*b1), "e'", 'beta1'); choose('cD', lambda K2: 1/(100*K2), 'K2')
choose('theta', lambda H, C0, b0_: c*b0_/(H*C0), 'H', 'C0', 'beta0')
choose('K3', lambda t: 100/t, 'theta'); choose('K4', lambda t: 10/t, 'theta'); choose('K6', lambda K3, t: 100*K3/t, 'K3', 'theta')
choose('eps2', lambda K2, K6, t, e: t*e/(5*10**5*K2*K6), 'K2', 'K6', 'th0', "e'")
choose('m0', lambda C0, K0, e2: C0*(log(4*K0/e2, 2)+4)+C0, 'C0', 'K0', 'eps2')
choose('K7', lambda H, m0, b0_: 3*C*H*m0/(c0*b0_)+10, 'H', 'm0', 'beta0')
choose('K8', lambda H, m0, b0_, K7: max(100*K7, 3*C*K7*H*m0/(c0*b0_)), 'H', 'm0', 'beta0', 'K7')
choose('eps', lambda H, m0, b0_, K7, K0, e2, t, K3, K2: min(c0*b0_/(3*C*K7*K0*H*m0), t/(600*K3*e2), mpf(1)/50, K2/K3, 1/(100*K0*K7)),
       'H', 'm0', 'beta0', 'K7', 'K0', 'eps2', 'theta', 'K3', 'K2')
choose('csig', lambda e, K2: e/(2*K2), 'eps', 'K2')
choose('K9', lambda cs, K4, e, cD, t, ep: max(4*K4/cs, 12*K4/cD+2400*K4/(cD*t*ep*e)), 'csig', 'K4', 'eps', 'cD', 'th0', "e'")
choose('kappa', lambda n, K9, K3, K6, K8, cD, t, ep: 1/(10**6*n*(K9+K3+K8)*(K6/cD)/(t*ep)), 'n', 'K9', 'K3', 'K6', 'K8', 'cD', 'th0', "e'")
choose('eta', lambda K3, K4, K6, K8, m0: 1/(10**6*(K3+K4+K6+K8)*m0), 'K3', 'K4', 'K6', 'K8', 'm0')
globals_ = V
n, ep, vk, beta0, th0, H, beta5, beta, KA, tau, C0, beta1, K0, K2, cD, theta, K3, K4, K6, eps2, m0, K7, K8, eps, csig, K9, kappa, eta, A0, Astar = [V[q] for q in
   ['n', "e'", 'vk', 'beta0', 'th0', 'H', 'beta5', 'beta', 'KA', 'tau', 'C0', 'beta1', 'K0', 'K2', 'cD', 'theta', 'K3', 'K4', 'K6', 'eps2', 'm0', 'K7', 'K8', 'eps', 'csig', 'K9', 'kappa', 'eta', 'A0', 'Astar']]
R = mpf(1); b0 = mpf(3)
from mpmath import tan, pi, atan
chk = [
 ('Prop 1.1: A0(eps_n+6e\')<delta/4', A0*(eps_n(n)+6*ep) < delta/4), ("e'<=1/8", ep <= mpf(1)/8), ('eps_n<=1/2', eps_n(n) <= .5),
 ('Prop 1.1 (b): 2beta0/vk<=delta/4', 2*beta0/vk <= delta/4), ('Prop 1.1 (c)', vk+2*beta0/vk <= delta/(8*A0)),
 ('2.1: 12 tau KA <= th0 e\' beta5/800', 12*tau*KA <= th0*ep*beta5/800*(1+mpf(10)**-50)), ('2.2: tan(pi/8+th0)<1/2', tan(pi/8+th0) < .5),
 ('L2.1: KA>=C/beta', KA >= C/beta), ('L2.1: beta1<=c beta/KA', beta1 <= c*beta/KA), ('L2.1: K0', K0 >= 2**4*KA/beta1), ('L2.1: h1/2>=l_b', KA/2 >= beta1),
 ('(2.3): 3/100 th0 <= sin(th0/20)', mpf(3)/100*th0 <= th0/20*(1-th0**2)), ('L2.2: KA>=16', KA >= 16), ("L2.3: KA/16>=8/e'", KA/16 >= 8/ep), ('L2.3: n beta5<=1', n*beta5 <= 1), ("L2.3: 4n kappa/e'<=1", 4*n*kappa/ep <= 1),
 ('L2.4: 1/pi-1/50>1/10+1/20', 1/pi-mpf(1)/50 > mpf(3)/20),
 ('L3.1(b) eps<1', eps < 1), ('L4.1: eps+2eps^2<1', eps+2*eps**2 < 1), ('S3: Lip sigma<=1/(100K2)', csig <= 1/(100*K2)), ('4.1: Lip<=1/20', 1/(100*K2) <= mpf(1)/20),
 ('4.2: K2>=2', K2 >= 2), ('(4.3),(4.7): beta1 K2=100/e\'', abs(beta1*K2-100/ep) < 1e-50*100/ep), ('L4.1: 4/(2K2)<1', 4/(2*K2) < 1),
 ('5.2 I: theta K3/60>1', theta*K3/60 > 1), ('5.2 I.1: theta K4>1, K4>=1', theta*K4 > 1 and K4 >= 1), ('I.1: (4.7)->L2.3', 100/ep*K4 >= 8/ep),
 ('I.2: csig K9>3K4', csig*K9 > 3*K4), ('I.2: eps(K9-2R\')>=h', eps*(K9-12*K4/cD) >= 2400*K4/(cD*th0*ep)*(1-mpf(10)**-50)), ('I.2: 1/eps2>=h', 1/eps2 >= 2400*K4/(cD*th0*ep)), ('I.2: 2n kappa K9<=1', 2*n*kappa*K9 <= 1),
 ("I.2: 6 n kappa h small", 6*n*kappa*2400*K6/(cD*th0*ep) <= 1),
 ('Prep: 1/(eps eps2)>=2K3', 1/(eps*eps2) >= 2*K3), ('Prep: csig(K3+1)<=1', csig*(K3+1) <= 1), ('Prep: theta/(60 eps eps2)>=10K3', theta/(60*eps*eps2) >= 10*K3*(1-mpf(10)**-50)), ('Prep: 1/(2K2 eps2)>=10K6', 1/(2*K2*eps2) >= 10*K6),
 ('II.1: theta K6=100K3>=2K3+..', theta*K6 >= 10*K3), ('II.1: o active: K6>=2K3', K6 >= 2*K3), ('II.1a: (4.7)->L2.3 with 8R', 100/ep*K6 >= 64/ep), ('II.1b: (4.7)->L2.3 with 4delta_k', 100/ep*K6 >= 8/ep*4*K3), ('II.1b: 2n kappa(K3+1)<=1', 2*n*kappa*(K3+1) <= 1),
 ('II.2: R/eps2-2eps R\'>=h', 1/eps2-2*eps*6*K6/cD >= 2400*K6/(cD*th0*ep)), ('II.2: 2K3<=R\'', 2*K3 <= 6*K6/cD),
 ('end of 5.2: 48A+151<=A*-1', 48*Abar+151 <= Astar-1),
 ('eta small: eta*(4K6+...)<=1/10', eta*(4*K6+4*K4+20*K3+20) <= mpf(1)/10),
 ('6.1: m0', m0 >= C0*(log(4*K0/eps2, 2)+2)+C0-1),
 ('(6.2)', C*(1/K7+K7/K8+K7*K0*eps) <= c0*beta0/(H*m0)*(1+mpf(10)**-50)), ('6.2: K8>=100K7', K8 >= 100*K7), ('(6.4)', 1/(8*K0*eps)-1 >= 1/(10*K0*eps) and 1/(10*K0*eps) >= 10*K7*(1-mpf(10)**-50)),
 ('6.2 (beta): 2csig K7<=1', 2*csig*K7 <= 1), ('6.2 (beta): 4K7<=1/(8K0 eps)', 4*K7 <= 1/(8*K0*eps)), ('6.2 (beta): K8/3>=4K7', K8/3 >= 4*K7),
 ('6.3: 24/pi th0 H+1<=9 th0 H', 24/pi*th0*H+1 <= 9*th0*H), ('6.3: 18 th0(n+1)<=36c0<=1/2', 18*th0*(n+1) <= 36*c0 and 36*c0 <= .5),
 ('S7 (P3)', 10*beta+10*H*C0*sqrt(beta1)+2*H*C0*(32*theta+2*sqrt(beta1))+2*H*m0*C*(1/K7+K7/K8+K7*K0*eps) <= beta0/4),
]
bad = [q for q, v in chk if not v]
print('order:', ' < '.join(order)); print('number of checked inequalities', len(chk), 'violated:', bad)
for q in order: print('  %-6s depends on %-60s log2 = %s' % (q, ','.join(dep[q]), mp.nstr(log(abs(V[q]), 2), 6)))
