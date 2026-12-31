"""F_1 of the table in 8.5: one rule for the critical vectors reproduces all printed digits.
(A),(B): u_1=(1,1,1,1), u_2 = 4 sqrt2 (K_T+i) f * (first column of adj K(r_0));  [C+-]: u_1=(1,1,1,1)/2, u_2 as in 8.4.
F_1 -> F_1/(c_1 conj c_2) for u_j -> c_j u_j.  Values of F_1 for the vectors of fcoins.py are read from fcoins.txt."""
import re
import mpmath as mp
import sys; sys.argv=['x']
src = open('fcoins.py').read().split('# ------------------------------------------------------------------ flint helpers')[0]
exec(src)
mp.mp.dps = 30
printed = {'SS+': ('0.01601','-0.0000207'), 'SS-': ('0.005649','0.000573'), 'EE+': ('-0.03189','0.01392'), 'EE-': ('0.04248','-0.000796'),
           'B>': ('-0.003111','0.01083'), 'B<': ('0.002532','-0.008814'), 'C+': ('-0.13696','0.11648'), 'C-': ('-0.12961','0.11581')}
our, cur = {}, None
for l in open('fcoins.txt'):
    m = re.match(r'\[(.*)\]\s*$', l); cur = m.group(1) if m else cur
    m = re.match(r'\s+F1\s+\((.*)\)', l)
    if m: our[cur] = complex(m.group(1).replace(' ', ''))
def agrees(x, s):       # does x round or truncate to the printed string s?
    d = len(s.split('.')[1]); return abs(x - float(s)) <= 1.0*10**(-d)
for n in printed:
    Kp, k, K33, X0, v0, et = COINS[n]()
    if n[0] in 'SEB':
        r0 = M_([X0/r2, -v0/r2]); km = k - r0
        Kr = M_([[Kp[0,0], Kp[0,1], km[0]], [Kp[1,0], Kp[1,1], km[1]], [mp.conj(km[0]), mp.conj(km[1]), K33]])
        assert abs(mp.det(Kr)) < 1e-25
        cof = lambda i, j: (-1)**(i+j)*mp.det(M_([[Kr[a, b] for b in range(3) if b != j] for a in range(3) if a != i]))
        col = M_([cof(0, i) for i in range(3)])                 # first column of adj: adj_{i0} = cofactor_{0i}
        assert mp.norm(Kr*col) < 1e-24
        w = 4*r2*(f123*col); j = max(range(4), key=lambda i: abs(et[i])); c2 = w[j]/et[j]; assert mp.norm(w - c2*et) < 1e-24
        c1 = mp.mpf(1)
    else: c1, c2 = mp.mpf(1)/2, mp.mpf(1)
    F = our[n]/complex(c1*mp.conj(c2))
    print("%-4s c_2=%s  F_1 = %.7f %+.7fi   printed %s %si   agree: %s" % (n, mp.nstr(c2, 6), F.real, F.imag, printed[n][0], printed[n][1], agrees(F.real, printed[n][0]) and agrees(F.imag, printed[n][1])))
