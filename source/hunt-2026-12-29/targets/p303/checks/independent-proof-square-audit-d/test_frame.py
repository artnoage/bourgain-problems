"""finding m5: beta_1,beta_2 of (6.18) computed (i) with the moving frame F(t),V(t), (ii) with the constant frame F(0),V(0) (as in 8.4).
Synthetic model of synth.py, Case II.   usage: test_frame.py 2 seed"""
import sys
from synth import *
assert CASE == 2
h = mp.mpf('1e-40'); Fd = (Ft(h) - Ft(-h))/(2*h); Vtil = V0*(V0.H*V0)**-1
d = [d1, d2]; C1, C2 = Vtil.H*A1*F0, Vtil.H*A2*F0
row = lambda M, i: mp.matrix([[M[i, 0], M[i, 1]]])
x1, x2 = d1*(u1p.H*F0), d2*(u2p.H*F0)                 # extra rows t*d_j u_j'^* F of the constant frame
def gamma(l1, l2, s, t, const):
    a1 = s*(F0.H*(s*B1 + t*B1p)*F0); a2 = (s-t)*(F0.H*(s*B2 + t*B2p)*F0)
    p = [l1*s*row(C1, i) + l2*(s-t)*row(C2, i) for i in range(2)]
    if const:
        a1 += t*t*d1*(u1p.H*F0).H*(u1p.H*F0); a2 += t*t*d2*(u2p.H*F0).H*(u2p.H*F0)
        p[0] = p[0] + l1*t*x1; p[1] = p[1] + l2*t*x2
        # the first order terms s F^*A_1F, (s-t)F^*A_2F vanish (Case II)
    else:
        a1 += s*t*(Fd.H*A1*F0 + F0.H*A1*Fd); a2 += (s-t)*t*(Fd.H*A2*F0 + F0.H*A2*Fd)
    return l1*a1 + l2*a2 - p[0].H*p[0]/(d1*l1) - p[1].H*p[1]/(d2*l2)
for x in ('0.1', '0.37', '0.8'):
    x = mp.mpf(x)
    for l in ((mp.mpf(1), mp.mpf(1)), (mp.mpf('1.3'), mp.mpf('0.6'))):
        A, B = gamma(l[0], l[1], x, mp.mpf(1), False), gamma(l[0], l[1], x, mp.mpf(1), True)
        print("xi=%s l=(%s,%s): |Gamma_moving| = %s, |Gamma_moving - Gamma_const| = %s" % (mp.nstr(x, 3), mp.nstr(l[0], 3), mp.nstr(l[1], 3), mp.nstr(mp.norm(A), 6), mp.nstr(mp.norm(A - B), 3)))
