"""Exactly solvable check of (3.8), (3.9), (3.11), (3.13): exact tail of one pole, a = 2/sqrt3, k = 2/3, e = p = V = 0, l constant in n, D = d/dtheta.
Path density p(theta,tau) = Gaussian, centre tau/sqrt3 (+2 R tau for the weight J = exp(R theta + ...)), variance 2 tau;  alpha = exp(mu theta + om n)."""
import sympy as sp
th, mu, R, x = sp.symbols('theta mu R x', real=True); t = sp.symbols('tau', positive=True)
a = 2/sp.sqrt(3); k = sp.Rational(2, 3)
om = mu**2 - sp.Rational(3, 2)*a*mu - 2*k                                   # (2.3)
al = sp.exp(mu*th + om*t)
assert sp.simplify(sp.diff(al, t) - (sp.diff(al, th, 2) - sp.Rational(3, 2)*a*sp.diff(al, th) - 2*k*al)) == 0
# w l = Gaussian solving the forward equation of L = D^2 + (a/2) D in theta;  J = exp(R theta - (R^2 + a R/2) tau) solves -d_n J = L J
wl = sp.exp(-(th - a*t/2)**2/(4*t))/sp.sqrt(4*sp.pi*t)
J = sp.exp(R*th - (R**2 + a*R/2)*t)
assert sp.simplify((sp.diff(wl, t) - (sp.diff(wl, th, 2) - a/2*sp.diff(wl, th)))/wl) == 0
assert sp.simplify((sp.diff(J, t) + sp.diff(J, th, 2) + a/2*sp.diff(J, th))/J) == 0
rho = sp.simplify(wl*J)
r = sp.diff(sp.log(J), th); rb = sp.simplify(sp.diff(sp.log(wl), th)); rh = sp.simplify(r + rb)
c = a*t/2 + 2*R*t                                                            # centre of rho
def E(F, tilt=0):
    F = sp.expand(sp.simplify(F.subs(th, x + c + 2*tilt*t)))                 # mean w.r.t. rho*exp(tilt*theta), normalised
    P = sp.Poly(F, x); m = {0: 1, 1: 0, 2: 2*t, 3: 0, 4: 12*t**2}
    return sp.simplify(sum(co*m[pw[0]] for pw, co in P.terms()))
print('mass of rho constant:', sp.simplify(sp.simplify(rho/(sp.exp(-(th - c)**2/(4*t))/sp.sqrt(4*sp.pi*t)))))
print('rh =', sp.simplify(rh.subs(th, x + c)), ' E rh^2 =', E(rh**2), ' E rh^4 =', E(rh**4), ' E (D rb)^2 =', sp.simplify(sp.diff(rb, th)**2))
print('(3.8) :', sp.simplify(sp.diff(E(r**2), t) - 2*sp.diff(r, th)**2) == 0)
print('(3.9) :', sp.simplify(sp.diff(E(rb**2), t) + 2*sp.diff(rb, th)**2) == 0)
print('(3.11):', E(rh**4), '<= 9 *', sp.simplify(sp.diff(rh, th)**2))
logI = mu*c + mu**2*t + om*t                                                 # log int rho alpha
rate = E(-sp.Rational(4, 3) + 2*rh*rb + a*rh + 2*sp.diff(rb, th), tilt=mu)
print('(3.13): d/dn log int rho alpha =', sp.simplify(sp.diff(logI, t)), '; right side =', sp.simplify(rate), '; equal:', sp.simplify(sp.diff(logI, t) - rate) == 0)
