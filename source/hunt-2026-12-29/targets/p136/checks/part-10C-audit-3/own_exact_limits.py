# Exact (symbolic) tests of (60.5) in the limit of closing gaps, at the constant potential |u|^2 = I_0 = A^2 (one open gap [-A,A]).
# (60.6) with gamma_n -> 0 gives -rho_n ~ (gamma_n^2/8)(1 + A^2/(2 mu_n^2)), |R(mu_n)| ~ (gamma_n^2/4)(...), mu_n = sign(n) sqrt(pi^2 n^2 + A^2), so all terms of (60.5) have limits.
import sympy as sp
A, n, h0, hn, I0 = sp.symbols('A n h0 hn I0', positive=True); pi = sp.pi
mu = sp.sqrt(pi**2 * n**2 + A**2); k = 2 * pi * n
beta = (h0 + hn) * mu / 2 - hn * pi * n / 2                       # p = -(h0+hn)/2 lambda + beta, p(mu_n) = -pi n h_n/2
D2 = sp.expand(4 * (h0 + hn)**2 + 16 * (-A**2 / 2) * beta**2 / (A**2 * mu**2) - 8 * (1 + A**2 / (2 * mu**2)) * (hn * pi * n / 2)**2 / (pi**2 * n**2))
H0n = D2.coeff(h0, 1).coeff(hn, 1) / 2; Hnn = D2.coeff(hn, 2)
print('one closing gap n:  H_00 =', sp.simplify(D2.coeff(h0, 2)))
print('  H_0n - (2 + 2k/sqrt(k^2+4I_0)), k = 2 pi n :', sp.simplify(H0n - (2 + 2 * k / sp.sqrt(k**2 + 4 * A**2))))
print('  derivative of the exact frequency 2I_0 + sqrt(k^4+4I_0k^2) (linearization at the constant solution) minus the same:', sp.simplify(sp.diff(2 * I0 + sp.sqrt(k**4 + 4 * I0 * k**2), I0) - (2 + 2 * k / sp.sqrt(k**2 + 4 * I0))))
print('  H_nn - [2 - 2(1 - pi n/mu)^2 - A^2/mu^2] :', sp.simplify(Hnn - (2 - 2 * (1 - pi * n / mu)**2 - A**2 / mu**2)), '  value at I_0=3/2, n=1:', sp.N(Hnn.subs({A: sp.sqrt(sp.Rational(3, 2)), n: 1}), 13))
# two closing gaps +-1, I_0 = 3/2
A2 = sp.Rational(3, 2); m = sp.sqrt(pi**2 + A2); hm, hz, hp, b, c, l = sp.symbols('hm hz hp b c l'); s = hm + hz + hp
p = -s / 2 * l**2 + b * l + c
sol = sp.solve([2 * p.subs(l, m) / (pi * 2 * m) + hp, 2 * p.subs(l, -m) / (pi * 2 * m) + hm], [b, c], dict=True)[0]; p = p.subs(sol)
cl = lambda x, y: -8 * (1 + A2 / 2 / x**2) * p.subs(l, x)**2 / ((x**2 - A2) * (x - y)**2)
D = sp.expand(4 * s**2 + 16 * (-A2 / 2) * p.subs(l, 0)**2 / (A2 * m**4) + cl(m, -m) + cl(-m, m))
print('two closing gaps +-1, I_0=3/2: H_11 =', sp.N(D.coeff(hp, 2), 12), ' H_{-1,1} =', sp.N(D.coeff(hp, 1).coeff(hm, 1) / 2, 12), ' H_01 =', sp.N(D.coeff(hp, 1).coeff(hz, 1) / 2, 12), '  (numerically, gaps with I=1e-9, own_examples.py E3: 1.85874015317, 3.99067086479)')
