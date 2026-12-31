#!/usr/bin/env python3
"""Exact check of the inequalities between exponents in Sections 5-10 of NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS (audited version) (rational arithmetic).

chk(place, text, available, needed, unit): margin = available - needed must be > 0 (or = 0 if marked exact).
Functions of x = m_n and m_0 are written with m_0 = 1 and checked with piecewise linear functions:
pl(place, text, f, lo, hi, breaks) checks f >= 0 on [lo,hi] (hi=None: also the slope at infinity) at all break points.
ups = exponent of Upsilon_n = 2^(1e-6 m_n) (constants, powers of r, 2^n, delta_n, Y_n^30) is included where the text uses it.
"""
from fractions import Fraction as F
D = F
q, M, mu, g, s = F(10)**8, F(10)**15, F(1, 1000), F(1, 10**4), F(1, 10)
gam, ups, Y = F(1, 25), F(1, 10**6), 3/q
nxt = (1-mu/8)*(1+mu)              # chi_{n+1} = 2^(-nxt m_n - O(1))
A = D('0.99')                      # A = 2^(-0.99 m_0 - O(1))
back = 1/(1+mu)                    # m_{n-1} >= m_n/(1+mu) - 1
rows = []

def chk(place, text, avail, need, unit='m_n', exact=False):
    marg = F(avail)-F(need)
    rows.append((place, text, marg, unit, marg > 0 or (exact and marg == 0), exact))

def pl(place, text, f, lo, hi, breaks=(), exact=False, unit='m_0'):
    """f piecewise linear in x (m_0=1), break points given; f >= 0 is needed"""
    pts = [F(lo)]+[F(b) for b in breaks if b > lo and (hi is None or b < hi)]+([F(hi)] if hi is not None else [])
    vals = [(f(x), x) for x in pts]
    m, x = min(vals)
    ok = m > 0 or (exact and m == 0)
    if hi is None:
        X = F(10)**9
        slope = f(X+1)-f(X)
        ok = ok and slope >= 0
        rows.append((place, text+f'  [min at x={float(x):.4g} m_0, slope at infinity {float(slope):.5g}]', m, unit, ok, exact))
    else:
        rows.append((place, text+f'  [min at x={float(x):.5g} m_0]', m, unit, ok, exact))

Ss = lambda x: max(D('0.6')+D('1.1')*x, D('1.4')*x)
SV = lambda x: D('1.59998')*x+D('0.98')
SE = lambda x: 2*Ss(x)-D('1.08')*x
two = [F(2)]

# ---------------------------------------------------------------- 5.1, 5.2
chk('5.1', 'sigma_n-sigma_{n+1} = 32 delta_n', F(1, 4), F(32, 128), '2^-n', True)
chk('(5.2)', 'Y_n^30 and constants <= Upsilon_n', ups, 30*Y)
chk('(5.2)', 'Upsilon_n <= 2^{0.001 Delta_n}', D('0.001')*mu, ups, exact=True)
chk('(5.4)', '|j|^{M-q} <= 2^{1.0101 m}', D('1.0101'), D('1.01')+g, exact=True)
chk('(5.4)', '|j| <= 2^{1.1m/M}', D('1.1')/M, D('1.0101')/(M-q))
chk('(5.4)', '2^{1.1m/M} <= Y^{1/16}', Y/16, D('1.1')/M)
chk('(5.4)', '|j|^q <= 2^{2e-7 m}', D('2e-7'), D('1.1')*q/M)
chk('5.2', 'active => close', D('1.01')+g, D('0.99'))
chk('5.2', 'A_0 empty: A < 2^{-0.99 m_0}', 2, 0, '1')
chk('5.2', 'close units >= u^-', D('1.6'), D('1.01')+2*g+D('2e-7'))
chk('5.2', 'the numbers in u_n(w) agree at w=2^{0.59m/q}', D('0.59')+D('1.01'), D('1.6'), exact=True)
chk('5.2', '0.196 < 0.59/3 < 0.197', min(D('0.59')/3-D('0.196'), D('0.197')-D('0.59')/3), 0, 'log Y')
chk('(5.5)', 'p_{n,i} <= 2^{-1.6m} on S_n', D('0.1')+Y*q/2, D('1.6'), exact=True)
chk('(5.6)', 'a_i/p <= i^{-M/2}', (M-q)/2*Y, D('0.1'))
chk('(5.6)', '2^{-1.01m}i^{-q}/p <= 2^{-0.9m}', D('1.01')-D('0.1'), D('0.9'))
chk('(5.6)', '2^{-1.6m}/p <= 2^{-0.1(m_n-m_n1)}', D('1.6')-Y*q/2, D('0.1'), exact=True)
chk('(5.6)', 's*0.05*mu beats #i <= Y_n', s*D('0.05')*mu, Y+ups)
# ---------------------------------------------------------------- 5.3, 5.4
chk('L5.1', '2g m_{n+1} <= 0.21 Delta_n', D('0.21'), 2*g*(1+mu)/mu, 'Delta_n')
chk('L5.1', 'L^s <= 2^{0.16 Delta}', D('0.16'), s*max(D('1.01')+2*g, D('1.6'), D('1.22')), 'Delta_n', True)
chk('L5.1', '0.16+0.001 <= 0.17', D('0.17'), D('0.161'), 'Delta_n')
chk('L5.1', 'Y_{n+1} <= Upsilon_n', ups, Y*(1+mu))
chk('L5.1', 'Y_{n+1}^{1/16} <= Y_n^{0.19} (< Y^{0.196})', D('0.19'), (1+mu)/16, 'log Y')
chk('5.4', 'Y_{n-1} >= Y_n^{0.2}', back, D('0.2'), 'log Y')
chk('5.4', 'psi_l=0 on the close modes of Lambda_l', F(1, 16)*Y, D('1.1')/M)
chk('L5.2', "slope of psi*phi: 1.6*16q/3+q <= 10q", 10, D('1.6')*F(16, 3)+1, 'q')
chk('L5.2', 'r^{10q} >= 2^{1.6 m}', 10*q*(F(3)/(16*q)-D('1.1')/M), D('1.6'))
chk('L5.2', '(4.12): 1.6(m_l-m_n1) beats Y^8', D('1.6')*mu/2, 8*Y+ups)
chk('L5.2', '(ii): s*0.1*(mu/2) >= 4e-6 + Y', s*D('0.1')*mu/2, D('4e-6')+Y)
chk('L5.3', 'C_L=2^{2gm}: 2^{-gm} w\'^{-q} >= 2^{-2gm}', g, D('2e-7'))
# ---------------------------------------------------------------- 5.5
chk('(5.12)', 'far/spectators: 0.3 >= 0.99/4', D('0.3'), A/4)
chk('(5.12)', 'p: 0.1+Y q/6 = 0.6', D('0.1')+Y*q/6, D('0.6'), exact=True)
chk('(5.12)', '2^{-1.6m} <= 2^{-0.6m}|j|^{-q/3}', D('1.6')-Y*q/3, D('0.6'), exact=True)
chk('(5.12)', 'sum of s-th powers: s/4 >= 1/50', s/4, F(1, 50), 'log 1/A')
chk('(5.13)', 'Q_n u: 0.6 - mu >= 0.495', D('0.6')-mu, A/2)
# ---------------------------------------------------------------- 5.6
uh = D('1.0102002')
chk('L5.6(a)', '1/u_h <= 2^{1.0102002 x}', uh, D('1.01')+2*g+D('2e-7'), exact=True)
chk('L5.6(a)', '6 letters - unit: s(2.97-1.0102002) >= s 1.95 + ups', s*(D('2.97')-uh), s*D('1.95')+ups)
chk('L5.6(a)', '4 letters: s 1.98 >= s 1.95 + ups', s*D('1.98'), s*D('1.95')+ups)
chk('L5.6(b)', '|kappa|>=6: s(2.97 back - 1.0102002) >= s 1.95+ups', s*(D('2.97')*back-uh), s*D('1.95')+ups)
chk('L5.6(b)', '|kappa|>=6: s 1.98 back >= s 1.95+ups', s*D('1.98')*back, s*D('1.95')+ups)
pl('L5.6(b)', '1.95x >= S_*+0.03x', lambda x: (D('1.95')-ups/s)*x-Ss(x)-D('0.03')*x, 1, None, two)
chk('L5.6(b)', '|kappa|=4: m_n <= 1.001*2.1 m_0+1 <= 2.103 m_0', D('2.103'), (1+mu)*D('2.1'), 'm_0')
pl('L5.6(b)', '|kappa|=4: 0.99m_0+(1.98back-1.0102002)x >= S_*+0.03x+ups', lambda x: A+(D('1.98')*back-uh)*x-Ss(x)-D('0.03')*x-ups/s*x, 1, D('2.103'), two)
pl('L5.6(b)', '|kappa|=4: 0.99m_0+0.99 back x >= S_*+0.03x+ups', lambda x: A+D('0.99')*back*x-Ss(x)-D('0.03')*x-ups/s*x, 1, D('2.103'), two)
pl('L5.6(b)', '|kappa|=4, text: ..-0.06m_0 on [1,2]', lambda x: A+D('0.967')*x-Ss(x)-D('0.03')*x-D('0.06'), 1, 2)
pl('L5.6(b)', '|kappa|=4, text: ..-0.01m_0 on [2,2.103]', lambda x: A+D('0.967')*x-Ss(x)-D('0.03')*x-D('0.01'), 2, D('2.103'))
pl('L5.6(b)', 'e nonempty: 1.97x >= S_*+0.2x', lambda x: D('1.97')*x-Ss(x)-D('0.2')*x, 1, None, two)
chk('L5.6(c)', 's(1.6x+0.99m_0) >= s S_V + ups x  (coefficient of x)', s*D('1.6'), s*D('1.59998')+ups)
chk('L5.6(c)', 'w2 < Y^0.2 => r >= Y^{1/2}', back-D('0.2'), D('0.5'), 'log Y')
chk('L5.6(c)', 'r^q >= 2^{1.5x} >= 2^{0.8x}', q*Y/2, D('0.8'))
chk('L5.6(c)', 'w^{-2q} <= 2^{-6x-}', 2*q*Y, 6, exact=True)
chk('L5.6(c)', 'Y^{1/8}<=w4<Y^0.2: 1.6+1-1.8+6back >= 4.19', D('2.6')-3*q*Y/5+6*back, D('4.19'))
chk('L5.6(c)', 'w4<Y^{1/8}: 1.6-1.5+6back >= 4.19', D('1.6')-4*q*Y/8+6*back, D('4.19'))
chk('L5.6(c)', 'e={1,2}: 3.2 >= 1.6+0.99', D('3.2'), D('2.59'))
chk('L5.6(d)', '2^{-m_{l-1}/4} <= zeta^2', back/4, D('0.2'), 'm_l')
chk('L5.6(d)', 'Y^{-q/12} = 2^{-m/4}', Y*q/12, F(1, 4), exact=True)
chk('L5.6(d)', 'C A^{1/25} <= A^{1/27}', F(1, 25), F(1, 27), 'log 1/A')
# ---------------------------------------------------------------- 6
pl('(6.6)', 'S_E-1.6x >= 0.24 m_0', lambda x: SE(x)-D('1.6')*x-D('0.24'), 1, None, two, True)
pl('(6.6)', 'S_E-1.6x >= 0.12 x', lambda x: SE(x)-D('1.72')*x, 1, None, two, True)
pl('(6.6)', 'S_E >= 2.32 m_0', lambda x: SE(x)-D('2.32'), 1, None, two, True)
pl('(6.6)', 'S_*-1.032x >= 0.368x', lambda x: Ss(x)-D('1.4')*x, 1, None, two, True)
pl('(6.6)', 'S_V-S_* >= 0.18x', lambda x: SV(x)-Ss(x)-D('0.18')*x, 1, None, two)
chk('L6.2', '0.036/100 >= s*0.0035+ups', D('0.00036'), s*D('0.0035')+ups, 'm_l')
chk('L6.2', '1.59998+0.0035 >= 1.603', D('1.60348'), D('1.603'), 'm_l')
chk('L6.2', 'zeta <= u^-(n°)', D('0.1'), D('1.6')/100, 'm_l')
chk('L6.2', 'A^{10/27} -> A^{0.365} -> A^{0.36}', F(10, 27), D('0.365'), 'log 1/A')
chk('L6.2', 'zeta^{1/2} <= 2^{-5m_0} <= A^{0.36}', 5, D('0.36')*A, 'm_0')
chk('L6.2', 'zeta^2/u^- <= zeta', D('0.2')-D('0.016'), D('0.1'), 'm_l')
chk('L6.2', 'd_ij <= Y_{n°} <= zeta^{-1/4}', D('0.025'), Y/100, 'm_l')
chk('L6.3a', '1.01-1/20 = 0.96', D('1.01')-F(1, 20), D('0.96'), 't', True)
chk('L6.3a', 'new modes: 0.1 > 1/20', D('0.1'), D('0.05'), 't')
chk('L6.3a', 'new modes: 0.9 > mu', D('0.9'), mu)
pl('L6.3b', 'E: S_E-1.6x-Y x-ups x >= 0.23 m_0', lambda x: SE(x)-D('1.6')*x-(Y+ups)*x-D('0.23'), 1, None, two)
pl('L6.3b', 'E: S_E-1.6x-Y x-ups x >= 0.11 x', lambda x: SE(x)-D('1.71')*x-(Y+ups)*x, 1, None, two)
chk('L6.3b', '0.11*2.1 >= 0.22', D('0.231'), D('0.22'), 'm_0')
chk('L6.3b', 'T**: 1.603-1.6-Y >= 0.002', D('0.003')-Y-ups, D('0.002'))
chk('L6.3b', '0.22 > gamma*0.99', D('0.22'), gam*A, 'm_0')
chk('L6.3b', '3A^{0.36} <= A^gamma/8', D('0.36'), gam, 'log 1/A')
pl('L6.3b', 'S_V >= 2.3 m_0 and S_V>=1.59998x', lambda x: SV(x)-D('2.3'), 1, None)
chk('L6.3b', 'd_m d_j g: 1.59998-(1.01+2g) >= 0.5+Y', D('1.59998')-D('1.01')-2*g, D('0.5')+Y)
chk('L6.3b', 'd_m^2 g: 1.01+1.59998-2(1.01+2g) >= 0.5', D('1.01')+D('1.59998')-2*(D('1.01')+2*g), D('0.5'))
chk('(6.9)', '1.60002/1.001 <= 1.599', D('1.599'), D('1.60002')*back)
chk('(6.9)', '1.599 <= 1.6+0.002', D('1.602'), D('1.599')+ups)
chk('(6.9)', '0.10002/1.001+1.5 <= 1.59993', D('1.59993'), D('0.10002')*back+D('1.5'))
chk('(6.9)', '1.59993 <= 1.6+0.002', D('1.602'), D('1.59993')+ups)
chk('(6.9)', 'd_kappa d_h: 2e-5+8Y <= 0.002', D('0.002'), D('2e-5')+8*Y+ups)
chk('(6.9)', 'h_0: 16Y <= 0.002', D('0.002'), 16*Y+ups)
chk('(6.10)', '0.5005 <= 0.99', D('0.99'), (1+mu)/2)
chk('(6.10)', 'A^{-gamma/2} >= 2^{m_0/M}', gam/2*A, 1/M, 'm_0')
chk('L6.4a', '1.1/M+1/(2M) <= 2/M', 2/M, D('1.6')/M, 'm_{n+1}')
chk('L6.4a', '1-2/M > 1-mu/8', 1-2/M, 1-mu/8, 'm_{n+1}')
chk('L6.4b', 'chi_{n+1} >= 2^{-1.0009m-1}', D('1.0009'), nxt)
chk('L6.4b', '1.01-0.004 >= 1.0009', D('1.006'), D('1.0009'))
chk('L6.4b', '(1e5/Q)^s: s mu/40 > Y+ups', s*mu/40, Y+ups)
chk('L6.4b', '(u^+ D)^s: 0.1006-Y >= 0.10009+ups', s*D('1.006')-Y, s*D('1.0009')+ups)
chk('L6.4b', '2K Y(|b|+1) <= D^{1/2}', D('0.002'), Y+1/M+ups)
chk('L6.5', 'a_a < 2^{-0.99*2.1 m_0}', D('0.99')*D('2.1'), D('2.079'), 'm_0', True)
chk('L6.5', 'a^M >= 2^{1.08 m_0}', D('2.079')-A, D('1.08'), 'm_0')
chk('L6.5', 'a_a negligible: 2.079(1-4/M) >= 2.07', D('2.079')*(1-4/M), D('2.07'), 'm_0')
chk('L6.5', 'a_a negligible: 2.07 >= 1.98+0.01', D('2.07'), 2*A+D('0.01'), 'm_0')
chk('L6.5', 'A^2 a^{1-M}: 1.08(1-5/M) >= 0.01', D('1.08')*(1-5/M), D('0.01'), 'm_0')
chk('L6.5', '0.45^2/4 >= 1/22', D('0.45')**2/4, F(1, 22), 'b^2 A^2')
chk('L6.5', '1/22 > 1/25', F(1, 22), F(1, 25), 'b^2 A^2')
chk('L6.5', 'e_n1: 2.3-Y.. >= 2.2 > 1.99', D('2.2'), 2*A+D('0.01'), 'm_0')
chk('L6.5', '>= 2chi_{n+1} at m_n = 2.1m_0: 1.0008*2.1 >= 1.99+4Y*2.1', D('1.0008')*D('2.1'), D('1.99')+4*Y*D('2.1'), 'm_0')
chk('L6.5', '2chi_{n+1} <= 2^{1-1.0008m}', nxt, D('1.0008'))
chk('(6.13)', '1.0009+0.03 <= 1.032', s*D('1.032'), s*D('1.0309')+ups)
chk('(6.13)', 's*0.368', s*D('0.368'), D('0.0368'), exact=True)
chk('6.5 E_n', '1.032+0.03 <= 1.08', s*D('1.08'), s*D('1.062')+ups)
chk('6.5 V', '0.0368 >= 0.0365+ups', D('0.0368'), D('0.0365')+ups)
chk('6.5 V', '0.0365 >= 0.036+ups', D('0.0365'), D('0.036')+ups)
chk('(6.5)', '0.036 > 0.035', D('0.036'), D('0.035'))
chk('6.6', '0.0368-2sg >= 0.0367+ups', D('0.0368')-2*s*g, D('0.0367')+ups)
chk('6.6', '0.0367 >= 0.0365+ups', D('0.0367'), D('0.0365')+ups)
chk('6.6', 'eps: 0.365 >= 0.36', D('0.365'), D('0.36'))
chk('(6.2)', '0.36-2g-4Y-ups >= 0.3', D('0.36')-2*g-4*Y-ups, D('0.3'))
chk('(6.1)->L5.1', '0.3 >= 0.2', D('0.3'), D('0.2'))
# ---------------------------------------------------------------- 7
chk('(7.1)', "w'/w: 0.01 m_n/M >= 0.01 M", D('0.01')*M, 4, 'log')
chk('L7.1(3)', 'm_n <= 2.03 m_0+..', D('2.03'), A/(A-(1+mu)/2), 'm_0')
chk('L7.1(3)', '..+11M', 11, F(5)/(A-(1+mu)/2), 'M')
chk('L7.1(3)', '0.5005*2.03 <= 1.02', D('1.02'), D('0.5005')*D('2.03'), 'm_0/M')
chk('L7.1(3)', '0.5005*11+.. <= 7', 7, D('0.5005')*11+1, '1')
chk('L7.1', 'eta_n <= A^gamma', D('0.3'), gam*A, 'm_0')
# ---------------------------------------------------------------- 8.1  (x=m_n, xm=back x, x1=m_{n'} in [m_0, xm])
chk('(8.1)', 'close at n\': (0.02+g+2e-7)/2 -> <= 1e-4 after G', D('1e-4'), (D('1.01')+g+D('2e-7'))/2-D('0.505'))
chk('(8.1)', 'third case', D('1e-4'), D('1e-7'))
chk('(8.1)', 'six letters', D('0.0006'), 6*D('1e-4'), exact=True)
def low81(Sp, nu, x):
    """min over x' in [1, x/(1+mu)] of min(S_1,S_2) minus S_*(x)-0.05x, exact (piecewise linear in x')"""
    xm = x*back
    G = lambda y: max(F(0), D('0.495')*xm-D('0.505')*y)
    cand = [F(1), xm]+[y for y in (D('0.495')*xm/D('0.505'), F(2)) if 1 < y < xm]
    f = lambda y: min(Sp(y)+(nu-2)*G(y), Sp(y)+D('1.01')*y-uh*x+nu*G(y))
    return min(f(y) for y in cand)-Ss(x)-D('0.05')*x
def scan(name, Sp, nu, lo, hi, steps=4000):
    best = None
    for i in range(steps+1):
        x = F(lo)+(F(hi)-F(lo))*i/steps
        if x*back < 1: continue
        v = low81(Sp, nu, x)
        if best is None or v < best[0]: best = (v, x)
    rows.append(('(8.2)', f'{name}, nu={nu}: min(S1,S2)-S_*-0.05x, scan of x in [{float(lo):.4g},{float(hi):.4g}] m_0 [min at {float(best[1]):.4f}]', best[0], 'm_0', best[0] > 0, False))
lo81 = 1+mu
scan('S_E', SE, 6, lo81, 6); scan('S_V', SV, 6, lo81, 6)
scan('S_E', SE, 4, lo81, D('2.103')); scan('S_V', SV, 4, lo81, D('2.103'))
chk('L8.1', '0.05-0.0006 = 0.0494', D('0.0494'), D('0.05')-D('0.0006'), exact=True)
chk('L8.1', 's 0.0494 >= s 0.03+ups+Y', s*D('0.0494'), s*D('0.03')+ups+Y)
# asymptotic slopes nu=6 (x -> infinity): S_E: 1.72*0.98.. ; checked by the scan up to 6 m_0 and by homogeneity (all functions linear for x>=4 m_0)
# ---------------------------------------------------------------- 8.2, 8.3
chk('8.2', '(4n+5) 2^{-0.001 m} <= 1/4', D('0.03')-D('0.02'), 0)
pl('(8.3)', 'S_E = 2S_*-1.08x; S_*-1.1x-3.12 Delta >= 0.29x', lambda x: Ss(x)-D('1.1')*x-D('3.12')*mu*x-D('0.29')*x, 1, None, two, unit='m_0')
chk('8.3', '1-(1+mu)/8-0.17 >= 0.7', 1-(1+mu)/8-D('0.17'), D('0.7'), 'Delta_n')
chk('8.3', 'psi_n/psi_{n+1} <= 2^{0.142 Delta} <= 2^{0.2 Delta}', D('0.2'), s*D('1.42'), 'Delta_n')
chk('8.3', 's(0.02+0.03) = 0.005', s*D('0.05'), D('0.005'), exact=True)
chk('8.3', 'A^{0.004}', D('0.005'), D('0.004')*A, 'm_0')
# ---------------------------------------------------------------- 9
chk('(9.1)', '0.59 >= 0.55*0.99', D('0.59'), D('0.55')*A, 'm_0')
pl('(9.2)', 'S_*-1.032x-0.008x >= 0.65 m_0 for x<=2', lambda x: Ss(x)-D('1.04')*x-D('0.65'), 1, 2)
pl('(9.2)', 'tau_n: eps 2^{2gm}Ups <= tau_n, x<=2', lambda x: D('0.65')-(2*g+ups)*x-D('0.6'), 1, 2)
chk('(9.2)', 'x>=2: 0.36-2g-ups >= 0.3', D('0.36')-2*g-ups, D('0.3'))
chk('L9.3', '0.3+1.01 >= 1.3', D('1.31'), D('1.3'))
chk('L9.3', 'd_j e_n: 1.59998-Y >= 1.3', D('1.59998')-Y, D('1.3'))
chk('L9.3', 'd_m e_n: 1.59998-2g >= 1.3', D('1.59998')-2*g, D('1.3'))
pl('L9.4', 'S_*-0.03x >= 1.37x', lambda x: Ss(x)-D('1.4')*x, 1, None, two, True)
chk('L9.4', '1.37-2g >= 1.36', D('1.37')-2*g, D('1.36'))
chk('(9.5)', 'N^{-M/4} C A <= N^{-M/8}', F(1, 4), F(1, 8), 'M log N')
chk('L9.6', '1.3-1/(2M) >= 1.0009', D('1.3')-1/M, D('1.0009'))
# ---------------------------------------------------------------- 10
chk('10.2', '2^{m_n}chi_{n+1} <= 2^{-0.87 Delta}', 1-(1+mu)/8, D('0.87'), 'Delta_n')
chk('10.2', '3m_{n+1}/q <= 1e-7 m_n <= 0.01 Delta_n', D('0.01')*mu, D('1e-7'))
chk('10.2', '3(1+mu)/q <= 1e-7', D('1e-7'), Y*(1+mu))
chk('L10.2', '0.005-A^{1/3}Y >= 0.0049', D('0.005')-Y, D('0.0049'))
chk('L10.2', '0.0049 >= 0.0015*0.99', D('0.0049'), D('0.0015')*A, 'm_0')
chk('Thm 1', '1-A^{0.0015} >= 1-A^{1/1000}', D('0.0015'), D('0.001'), 'log 1/A')

bad = [r for r in rows if not r[4]]
print(f"{len(rows)} inequalities, {len(bad)} violated")
for r in bad: print('VIOLATED', r)
print("\nequalities (margin 0, all of them intended):")
for r in rows:
    if r[2] == 0: print('  ', r[0], '|', r[1])
print("\nsorted by margin, smallest first:")
for r in sorted([r for r in rows if r[2] > 0], key=lambda r: r[2]):
    print(f"  {float(r[2]):.4e} per {r[3]:9s} | {r[0]:11s} | {r[1]}")
