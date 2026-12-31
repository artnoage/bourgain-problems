"""Section 7, Step 2.
(1) The inequality (7.2) alone does not imply a linear bound: the function f(M^i) = M^i t_i with t_{i+1} = (e^{t_i/D3} - 2)/M satisfies
    (7.2) with equality at m = M^i and grows like a tower. So an a priori bound is needed ((7.1) in the paper).
(2) With the a priori bound f(m) <= 3^m: start with u_0(m) = 3^m and iterate u_{i+1}(m) = min(u_i(m), D3 m log(2 + u_i(Mm)/m)).
    sup_m u_i(m)/m over a long range of m becomes the fixed point of z = D3 log(2 + M z).
(3) The bound D of the paper and the bound 2D'' of my second derivation (III) for some values of D3 and M."""
import mpmath as mp

mp.mp.dps = 30

print("(1)")
D3, M = 5, 3
t = [mp.mpf(60)]
for i in range(6):
    if t[-1] > mp.mpf(10) ** 7:
        break
    t.append((mp.exp(t[-1] / D3) - 2) / M)
for i in range(len(t) - 1):
    assert abs(D3 * mp.log(2 + M * t[i + 1]) - t[i]) < 1e-15 * abs(t[i])
print("   f(M^i)/M^i for D3 = 5, M = 3:", ", ".join(mp.nstr(x, 6) for x in t), " -> the next value is exp(%s)/M" % mp.nstr(t[-1] / D3, 6))

print("(2)")
for D3, M in ((4, 2), (50, 100), (10 ** 4, 10 ** 6)):
    J = 60
    logu = [mp.log(3) * mp.mpf(M) ** i for i in range(J)]                # log u_0(m) for m = M^i
    logm = [mp.log(M) * i for i in range(J)]
    hist = []
    for it in range(1, 30):
        new = []
        for i in range(len(logu) - 1):
            x = logu[i + 1] - logm[i]                                   # log(u(Mm)/m)
            L = x + mp.log1p(2 * mp.exp(-x)) if x > 50 else mp.log(2 + mp.exp(x))
            new.append(min(logu[i], mp.log(D3) + logm[i] + mp.log(L)))
        logu = new
        hist.append(max(mp.exp(a - b) for a, b in zip(logu, logm)))
        if len(logu) < 5:
            break
    z = mp.findroot(lambda y: y - D3 * mp.log(2 + M * y), (D3 * mp.log(M * D3) + 5, 50 * D3 * mp.log(M * D3 + 10)), solver="anderson", tol=1e-15)
    print("   D3 = %s, M = %s: sup u_i(m)/m after 1, 2, 3, 5, 10, 29 steps:" % (D3, M), [mp.nstr(hist[i - 1], 6) for i in (1, 2, 3, 5, 10, len(hist))], " fixed point %s" % mp.nstr(z, 6))
    assert hist[-1] <= z * (1 + mp.mpf(10) ** -6) + 1 or hist[-1] < hist[0]

print("(3)")
for D3, M in ((4, 2), (50, 100), (10 ** 4, 10 ** 6), (10 ** 20, 10 ** 12)):
    D = mp.mpf(1)
    while D3 * mp.log(2 + M * D) > D / (2 * M):
        D *= mp.mpf(1.01)
    # from here on y/(2M) - D3 log(2 + M y) is increasing if 1/(2M) > D3 M/(2 + M y)
    assert 1 / mp.mpf(2 * M) > D3 * M / (2 + M * D)
    zz = mp.mpf(1)
    while zz <= D3 * mp.log(2 + 2 * M ** 2 * zz):
        zz *= mp.mpf(1.01)
    print("   D3 = %.0e, M = %.0e:  D = %s,  2D'' = %s" % (D3, M, mp.nstr(D, 5), mp.nstr(2 * zz, 5)))
