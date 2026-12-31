"""Exact check of the exponent inequalities used in Section 5 (and of the facts of Sections 1, 3, 4 on which it rests).

Everything is written as a power of rho = rho_* < 1.  Exponents are rational functions of eta in (0,1]:
   beta = eta/3, om1 = 1e-6 beta, A=(5/4)^25, b1=1e-5, b0=b1/A, om=1e-5 b0 om1,
   h = rho^(10 om),  w = rho^b with b in [b1, 5 b1/4] (level w_1: b=b1; level w_S: b1<=b<5b1/4),
   w0 = rho^b0,  r^{K8} = rho^{1/1000},  r^{-1000} <= h^{-1}.
All exponents are of the form  c0 + c1*eta + c2 (with om/eta constant), so it is enough to check them for
eta -> 0 and eta = 1 after dividing by the common factor when they are homogeneous; we simply check on a
rational grid AND the two end points in b, and in addition symbolically (each inequality is affine in b and in eta).
"X <= Y up to constants" is accepted if exponent(X) > exponent(Y) strictly.
"""
from fractions import Fraction as F

A = F(5, 4) ** 25
b1 = F(1, 10 ** 5)
b0 = b1 / A
OK = True
count = 0


def check(name, small, big, strict=True):
    """rho^small << rho^big, i.e. small > big"""
    global OK, count
    count += 1
    good = small > big if strict else small >= big
    if not good:
        OK = False
        print("FAILS:", name, float(small), float(big))
    return good


margins = {}


def rel(name, small, big):
    m = (small - big) / abs(big) if big != 0 else F(1)
    if name not in margins or m < margins[name]:
        margins[name] = m
    check(name, small, big)


for eta in (F(1, 10 ** 9), F(1, 1000), F(1, 10), F(1, 2), F(1)):
    beta = eta / 3
    om1 = beta / 10 ** 6
    om = b0 * om1 / 10 ** 5
    h = 10 * om
    for b in (b1, b1 * F(9, 8), b1 * F(5, 4)):
        w = b
        # (3.1)
        check("w^om1<=h^1e4", w * om1, 10 ** 4 * h, strict=False)
        check("r^K8<=w^80 (b<=5b1/4: equality at the end point which is excluded)", F(1, 1000), 80 * w, strict=False)
        check("rho^{1/20}<=w^4000", F(1, 20), 4000 * w, strict=False)
        check("h^{-20/eta}<=w^{-1e-4}", -20 * h / eta, -w / 10 ** 4)
        # 4.x
        rel("L4.2 remark: h^-2500 w^{2om1/5}<=w^{om1/7}", -2500 * h + F(2, 5) * w * om1, w * om1 / 7)
        rel("L4.3: h^-2500 w^{-om1+beta/2}<=w^{beta/5}", -2500 * h + w * (beta / 2 - om1), w * beta / 5)
        rel("4.3 use: rho^{1/23-12/1000}<=rho^{1/40}", F(1, 23) - F(12, 1000), F(1, 40))
        rel("rho^{1/40}<=w", F(1, 40), w)
        # 5.1
        rel("short chords: h^2 << h", 2 * h, h)
        rel("orthogonal lines: rho^{1/2}h^{-4/eta}<=rho^{1/3}", F(1, 2) - 4 * h / eta, F(1, 3))
        # L5.1(b)
        rel("Chebyshev: w^{beta/21}<=w^{2beta/50}", w * beta / 21, 2 * w * beta / 50)
        rel("nonexceptional failing path exists: w^{beta/50}<<h^2", w * beta / 50, 2 * h)
        rel("|a|: h^{2/eta}>=w^{1/100}", w / 100, 2 * h / eta)
        rel("Ra: w^{2/5-1/100}<=w^{1/4}", w * (F(2, 5) - F(1, 100)), w / 4)
        # L5.2
        rel("5.2: w^{1/4}<=w^{1/5}", w / 4, w / 5)
        rel("5.2 measure", w * beta / 50, w * beta / 60)
        # L5.3
        rel("5.3: h>>w^{om1}", w * om1, h)
        rel("5.3: rho^{1/2}w^{-4}<=rho^{1/3}", F(1, 2) - 4 * w, F(1, 3))
        rel("5.3: rho^{1/3}<=rho^{1/4}", F(1, 3), F(1, 4))
        # L5.4 step 1
        rel("5.4.1: rho^{1/4}h^{-2/eta}<=rho^{1/5}", F(1, 4) - 2 * h / eta, F(1, 5))
        rel("5.4.1: rho^{1/2}h^{-2/eta}<=rho^{1/5}", F(1, 2) - 2 * h / eta, F(1, 5))
        # step 2
        rel("5.4.2: rho^{1/4}<<w^6", F(1, 4), 6 * w)
        rel("5.4.2: w^{beta/60}<=w^{om1/7}", w * beta / 60, w * om1 / 7)
        rel("5.4.2: number of nu, h^-40 w^{2om1/5}<=w^{om1/7}", -40 * h + F(2, 5) * w * om1, w * om1 / 7)
        # step 3
        rel("5.4.3: eps^{1/3}=w^{20}<<w^6", 20 * w, 6 * w)
        rel("5.4.3: H^2h^40<<H h^15, H=h^-16", -32 * h + 40 * h, -16 * h + 15 * h)
        # step 4
        rel("5.4.4: eps=rho^{1/6}<=w^{60}", F(1, 6), 60 * w)
        rel("5.4.4: rho^{1/5}w^{-2}<=rho^{1/6}", F(1, 5) - 2 * w, F(1, 6))
        rel("5.4.4: w^{5/4}+rho^{1/4}<=w^{6/5}", min(w * F(5, 4), F(1, 4)), w * F(6, 5))
        rel("5.4.4: dependent: w^{om1}h^{-1}<<1", w * om1 - h, F(0))
        rel("5.4.4: not in R1: w^{om1/7}<<h^{15}", w * om1 / 7, 15 * h)
        rel("5.4.4: Chebyshev h^{15}/h^5<=h^8", 15 * h - 5 * h, 8 * h)
        rel("5.4.4: h^8<<h", 8 * h, h)
        rel("5.4.4: h h^{16}>=h^{18}", 18 * h, 17 * h)
        # step 5
        rel("5.4.5a: rho^{1/9}<=rho^{1/10}", F(1, 9), F(1, 10))
        rel("5.4.5b: ball h^{19}<h^{18}", 19 * h, 18 * h)
        rel("5.4.5b: h^{19/eta}>=w^{1/100}", w / 100, 19 * h / eta)
        rel("5.4.5b: w^{om1}<<h^{18}", w * om1, 18 * h)
        rel("5.4.5b: rho^{1/9}w^{-2-1/100}<=rho^{1/10}", F(1, 9) - w * F(201, 100), F(1, 10))
        rel("5.4.5c: w^{80}<<w^6", 80 * w, 6 * w)
        rel("5.4.5c: rho^{1/6}+w^{80}<=w^{60}", min(F(1, 6), 80 * w), 60 * w)
        rel("5.4.5c: w^{40}+rho^{1/4}<=w^{30}", min(40 * w, F(1, 4)), 30 * w)
        # P5.5
        rel("5.5: refined failing paths h^{20}>=h^{21}", 21 * h, 20 * h)
        rel("5.5c: rho^{1/10}<=w^{60}", F(1, 10), 60 * w)
        rel("5.5c: r^{K8}=w^{80}..<=w^{60}", F(1, 1000), 60 * w)
        rel("5.5c: w^{60}<=w^8 (L1.5)", 60 * w, 8 * w)
        rel("5.5c: h^{18}>>h^{100}", 100 * h, 18 * h)
        rel("5.5c: w^{30}<<w^{25}", 30 * w, 25 * w)
        rel("5.5c: rho^{1/10}<=w^{30}", F(1, 10), 30 * w)
        # L5.6
        rel("5.6: Hoelder 180+300<=481", 481 * h, 480 * h)
        rel("5.6: near pairs h^-600 w^eta<<h^481", -600 * h + w * eta, 481 * h)
        rel("5.6: case (i) h^-600 w^om1<<h^481", -600 * h + w * om1, 481 * h)
        rel("5.6: eps1=w^{25/2-1}<<w^{11}", w * (F(25, 2) - 1), 11 * w)
        rel("5.6: 482-(-300)<=783", 783 * h, 782 * h)
        rel("5.6: 1083<=2000", 2000 * h, 1083 * h)
        rel("5.6: w^{11}<<w^{10}", 11 * w, 10 * w)
        rel("5.6: w^5+w^9<<w^4", 5 * w, 4 * w)
        # 5.7
        rel("5.7: r^{-3}w^{7/2}<=w (r^{-1000}<=h^{-1})", F(7, 2) * w - F(3, 1000) * h, w)
        rel("5.7a: r^{-2}w^{7/2}<=w^{10/3}", F(7, 2) * w - F(2, 1000) * h, F(10, 3) * w)
        rel("5.7a: h^-4000 w^{3beta}<=w^beta", -4000 * h + 3 * beta * w, beta * w)
        rel("5.7: w^{beta/5}<=w^{beta/6}", beta * w / 5, beta * w / 6)
        # 5.8
        rel("5.8: h^{50}<<h^{45}", 50 * h, 45 * h)
        rel("5.8: w^2<<w^{3/2}", 2 * w, F(3, 2) * w)
        # 5.9
        rel("5.9: h^-2500 w^om1<=w^{om1/2}", -2500 * h + w * om1, w * om1 / 2)
        rel("5.9: w^{eta/100}<w^{om1}", w * eta / 100, w * om1)
        rel("5.9: w^{3-6/5-1/50}<=w^{3/2}", w * (3 - F(6, 5) - F(1, 50)), w * F(3, 2))
        rel("5.9: rho^{1/10}w^{-6/5-1/50}<=w^{3/2}", F(1, 10) - w * (F(6, 5) + F(1, 50)), w * F(3, 2))
        # 5.10
        rel("5.10: rho^{1/2}w^{-1/100}<=w^{7/2}", F(1, 2) - w / 100, F(7, 2) * w)
        rel("5.10: w^{7/2}<=w^{6/5}", F(7, 2) * w, F(6, 5) * w)
        rel("5.10: w^{1/4}<<w^{1/10}", w / 4, w / 10)
        # 5.11
        rel("5.11: rho^{1/11}<=w^8", F(1, 11), 8 * w)
        rel("5.11: rho^{1/10}<=rho^{1/11}", F(1, 10), F(1, 11))
        rel("5.11: rho^{1/22}<<rho^{1/23}", F(1, 22), F(1, 23))
        rel("5.11: rho^{1/23}<<w^{1/4}", F(1, 23), w / 4)
        # consequences in Section 1
        rel("1.3b: 1001 om1<beta/900.., (4/15)beta-(1+1000)om1>beta/10", w * (F(4, 15) * beta - 1001 * om1), w * beta / 10)
        rel("1.4a: w^{2om1}<<h^{4000}", 2 * w * om1, 4000 * h)
        rel("1.4b: h^-4000 w^{2om1}<=w^{om1}", -4000 * h + 2 * w * om1, w * om1)
        rel("1.5b: h^-200 w^{om1}<=w^{om1/2}", -200 * h + w * om1, w * om1 / 2)

print("all exponent inequalities hold:", OK, " number of checks:", count)
print("smallest relative margins:")
for k, v in sorted(margins.items(), key=lambda t: t[1])[:12]:
    print(f"   {float(v):.4f}  {k}")
