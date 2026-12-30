# All numerical inequalities between constants in the proof of Lemma 7 (text) and in the second derivation, for m=2..60, 2<=q<=m, several n0,l.
# exact rational arithmetic with rational upper bounds for the logarithms.
from fractions import Fraction as Fr
import math
def up(x): return Fr(math.ceil(x*10**9)+1, 10**9)     # rational upper bound of a float
bad = 0; cnt = 0
def ck(c, name, *a):
    global bad, cnt
    cnt += 1
    if not c:
        bad += 1; print('FAIL', name, a)
log2 = up(math.log(2))
for m in range(2, 61):
    for q in range(2, m+1):
        for n0 in (1, 2, 50):
            for l in (Fr(1), Fr(7, 2), Fr(1000)):
                # text
                n = 3200*m**4; L1 = 20000*m**4*n0*l; L0 = 160000*m**5*n0*l; hn = 2*n*n0*l
                l2q = up(math.log(2*q)); lq = up(math.log(q))
                ck(L0 == 8*m*L1, 'L0=8mL1'); ck(hn == Fr(32, 100)*L1, 'hn')
                ck(l+log2/2+2*n0*l <= 4*n0*l, '5.8', m, q)
                s = L1/(2*q)-l-1
                ck(s >= l, 's>=l'); ck(2*(q-1)*(s+l+1) < L1, 'projector')
                ck(2*s-2*q*l >= L1/q-4*q*l, 'l_T')
                ck((L1/q-4*q*l-4*q*q)/(50*q*q) >= L1/(100*q**3), 'G_T')
                ck(L1/(200*q**3)-4*n0*l >= L1/(400*q**3), 'step 5')
                ck(L1+hn+lq < L0, 's_- > -L0')
                ck(n*L1/(400*q**3*L0) >= 1, 'n steps')
                p = Fr((q-1)*(2*q+1), 2*q*q)
                ck(p <= 1-Fr(1, 2*q), 'p(q-1)')
                Fup = p*(L0+hn+l2q)+Fr(3, 2*q)*(hn+q*log2)
                ck(Fup <= (1-Fr(1, 2*q))*L0+2*hn+l2q+2, 'F(Q)')
                ck((L1+hn+l2q)+Fup <= (1-Fr(1, 4*q))*L0, 'final')
                # second derivation
                n = 82000*m**7; L1 = 328000*m**7*n0*l; L0 = 24*m*L1; hn = 2*n*n0*l
                ck(hn == L1/2, 'hn 2')
                e0 = 2*q*n0*l
                ck(q*log2/2+2*q*(n0-1)*l+q*l <= e0, 'e0')
                s = L1/(2*q)-l-1
                ck(s >= l, 's>=l 2'); ck(2*(q-1)*(s+l+1) < L1, 'projector 2')
                ck(n*log2 <= hn, 'n log 2 <= hn')
                K = q*(L0+3*hn+l2q)
                ck(s*s > 2*K*e0, 'positive increment')
                p1 = K*K/(n*(s*s-2*K*e0))
                ck(p1 <= Fr(1, 4*q), 'not stopped', m, q, float(p1))
                den = q*(L0-L1-hn-lq)
                p2 = ((q-1)*L0+2*q*hn+(q-1)*l2q)/den
                ck(den > 0 and p2 <= 1-Fr(1, q)+Fr(1, 4*q), 'stopped large', m, q, float(p2))
                ck(p1+p2 <= 1-Fr(1, 2*q), 'final 2')
print('checked inequalities:', cnt, 'failures:', bad)
# kernel mass in step (4)
print('int_0^1 e^y/(1+e^y)^2 dy = ', 1/(1+math.exp(-1))-.5, '>= 1/5')
