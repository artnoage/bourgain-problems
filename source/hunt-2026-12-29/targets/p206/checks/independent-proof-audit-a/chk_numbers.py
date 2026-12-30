"""All inequalities between the numbers of 4.1 that are used in Lemma 3.2 and Lemma 4.1 (exact integer / rational arithmetic)."""
from fractions import Fraction as Fr
from sympy import primerange
bad = 0; cnt = 0
for Lam in list(range(10, 400))+[1000, 5003, 10007]:
    Xi2 = 40*Lam**2; s0 = 40*Lam**3; y0 = 40*Lam**6; T0 = 4*Lam**5*y0**2; X1 = 2*T0; L = 4*X1; X = 100*L; Xi = 3*X
    for K in primerange(5, Lam+1):
        c = {
         'K Xi2<=s0': K*Xi2 <= s0, '2s0+K<=y0': 2*s0+K <= y0, '2s0+K+1<=4y0/K^2': (2*s0+K+1)*K*K <= 4*y0, '4y0/K^2<=y0': 4 <= K*K,
         '2Lam<=2y0/K^2': 2*Lam*K*K <= 2*y0, 'K^2y0<=X1': K*K*y0 <= X1, 'X1<=Xi': X1 <= Xi,
         's0+2y0<=K^2y0': s0+2*y0 <= K*K*y0, '|V|<=T0/2': 2*K*K*y0*2 <= T0, '4K^4y0^2<=T0': 4*K**4*y0**2 <= T0,
         '2|V|/T<=1/(100K^2)': Fr(4*K*K*y0, T0) <= Fr(1, 100*K*K), 'T0/(2K)>=2': T0 >= 4*K,
         'at left end': -8*y0+4*y0+2*s0 < -K, 'at right end': -4*y0+8*y0-(2*s0+1)*K*K >= K*K*K,
         'Step1 low': X-4*L-s0-K >= Fr(X, 2), 'Step1 high': 2*X+4*L+s0+K <= 3*X, 'Step1 y shift': X-8*L >= Fr(X, 2) and 2*X+8*L <= 3*X,
         'Step4': y0-s0-K >= Fr(y0, 2) and 2*y0+s0+K <= 3*y0, 'Step6': y0-1-s0-K >= Fr(y0, 2) and 2*y0+1+s0+K <= 3*y0,
         'typical prob': Fr(4*Lam, Xi2) <= Fr(1, 10*K), 'Step6 prob': Fr(4*Lam, Xi2)+Fr(4*Lam, X1) <= Fr(1, 5*K), 'P(|xi|<=X1)>=9/10': Fr(4*Lam, X1) <= Fr(1, 10),
         'Lemma3.2': 2+s0+K <= Fr(X, 2), '(3.3)': 2*Lam <= min(Fr(X, 2), L, Fr(y0, 2)), 'dkappa': Fr(8, K*K)-Fr(1, 100*K*K) >= Fr(4, K*K), 'density x': Fr(2, K) <= 1}
        cnt += len(c)
        for k, v in c.items():
            if not v: bad += 1; print('FAIL', Lam, K, k)
print('checked', cnt, 'inequalities; failures:', bad)
