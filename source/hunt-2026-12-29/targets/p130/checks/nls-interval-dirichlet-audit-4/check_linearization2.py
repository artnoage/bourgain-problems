#!/usr/bin/env python3
"""Two complements to check_linearization.py.
(A) a = 2: the excess over (3.19) must be exactly the k != 0 term of degree 6,  (f2/3) avg|u|^6 -> -(3/4) f2 I_1^2 I_2
    (class (2) of the proof of Lemma 6.5: mirrored pair u_{-2} conj(u_2) times u_1^2 conj(u_{-1})^2, l = 1 = 2a/4).
(B) large a: the ratio (kappa.nu)/(leading term (3.19)) must stay bounded and constant when a -> infinity
    (if one odd power of 1/a survived, the ratio would grow like A*a)."""
import check_linearization_core as C
from mpmath import mp, mpf
mp.dps = 80
print("(A)")
for (b, f2) in ((1, 3), (-1, 2), (1, 0)):
    for I1 in (mpf('1e-4'), mpf('1e-5'), mpf('1e-6')):
        for (a, B, c, d) in ((2, 9, 6, 7), (2, 11, 5, 10)):
            nu = C.freqs(I1, mpf(b), mpf(f2), {a, B, c, d}, 24)
            S = (nu[a]+nu[B]-nu[c]-nu[d])/I1**2
            pred = -mpf(b)**2/8*(C.G1(a)+C.G1(B)-C.G1(c)-C.G1(d)) - mpf(3)/4*f2
            print(f"b={b:2d} f2={f2} I1={mp.nstr(I1,3):>7} ({a},{B};{c},{d})  kappa.nu/I1^2 = {mp.nstr(S,12):>16}   (3.19)-(3/4)f2 = {mp.nstr(pred,12):>16}  quotient {mp.nstr(S/pred,9)}", flush=True)
print("(B)")
for (b, f2) in ((1, 0), (1, 3)):
    for I1 in (mpf('0.01'), mpf('0.0001')):
        for a in (10, 100, 1000, 10**4, 10**5, 10**6):
            for (B, c, d) in ((3*a+5, a+3, 3*a+4),):
                assert a*a+B*B == c*c+d*d
                kz = mpf(1)/a**2+mpf(1)/B**2-mpf(1)/c**2-mpf(1)/d**2
                nu = C.freqs(I1, mpf(b), mpf(f2), {a, B, c, d}, 24)
                S = nu[a]+nu[B]-nu[c]-nu[d]
                lead = -mpf(b)**2/8*I1**2*(C.G1(a)+C.G1(B)-C.G1(c)-C.G1(d))
                print(f"b={b} f2={f2} I1={mp.nstr(I1,3):>7} a={a:<8d} kappa.z*a^3={mp.nstr(kz*a**3,6):>9}  kappa.nu/(I1^2 kappa.z)={mp.nstr(S/(I1**2*kz),10):>14}  ratio to (3.19) {mp.nstr(S/lead,10)}", flush=True)
        # c - a << a and b >> a : a = 2*t^2-ish families
        for (a, B, c, d) in ((1000, 502001-1000+0, 0, 0),):
            a = 1000; s = 1; # c = a+1, b^2-d^2 = 2a+1 -> b = a+1.. choose b-d=1: b = a+1 , d = a  (trivial); choose c = a+7
            c = a+7; N = c*c-a*a   # = 7*(2a+7) odd
            B = (N+1)//2; d = (N-1)//2
            assert a*a+B*B == c*c+d*d
            kz = mpf(1)/a**2+mpf(1)/B**2-mpf(1)/c**2-mpf(1)/d**2
            nu = C.freqs(I1, mpf(b), mpf(f2), {a, B, c, d}, 24)
            S = nu[a]+nu[B]-nu[c]-nu[d]
            lead = -mpf(b)**2/8*I1**2*(C.G1(a)+C.G1(B)-C.G1(c)-C.G1(d))
            print(f"b={b} f2={f2} I1={mp.nstr(I1,3):>7} ({a},{B};{c},{d}) ratio to (3.19) {mp.nstr(S/lead,10)}", flush=True)
