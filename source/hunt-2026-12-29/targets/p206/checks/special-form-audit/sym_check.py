"""Exact (symbolic) check of all algebra in Proposition S1, Steps 1-3.
For every branch of the definition of (u_l, v_l) we check
  (i)   u_l^2 + v_l^2 = 1,
  (ii)  form (S.1): u_l - k in span(gamma, sigma), v_l - q in span(delta),
  (iii) the sums (1/4) sum_l u_l e(-nl/4), same for v, for n = 0,1,2,3,
  (iv)  the product Pi = f_0 f_1 f_2 f_3,
  (v)   values at the gluing points.
Relations: r^2 = 1-k^2 ; s^2 = q(1-q) (q>=0) ; s^2 = p(1-p), p = |q| ; C^2+S^2 = 1.
"""
import sympy as sp

k, q, p, r, s, C, S, t = sp.symbols('k q p r s C S t', real=True)
I = sp.I
gam = [1, 0, -1, 0]
sig = [0, 1, 0, -1]
dlt = [1, -1, 1, -1]
# exact cos(pi l/2), sin(pi l/2), (-1)^l
for l in range(4):
    assert sp.cos(sp.pi*l/2) == gam[l] and sp.sin(sp.pi*l/2) == sig[l] and (-1)**l == dlt[l]

def red(expr, rel):
    """reduce polynomial expr modulo rel = (symbol, value of symbol^2)"""
    expr = sp.expand(expr)
    if rel is None:
        return sp.simplify(expr)
    sym, val = rel
    P = sp.Poly(expr, sym)
    out = 0
    for (d,), c in P.terms():
        out += c*val**(d//2)*sym**(d % 2)
    return sp.expand(out)

branches = {
    'q=0            ': dict(kv=k, qv=0, u=[k]*4, v=[r*dlt[l] for l in range(4)], rel=(r, 1-k**2)),
    'k=0, q>=0      ': dict(kv=0, qv=q, u=[2*s*sig[l] for l in range(4)], v=[q+(1-q)*dlt[l] for l in range(4)], rel=(s, q*(1-q))),
    'k=0, q=-p<=0   ': dict(kv=0, qv=-p, u=[2*s*gam[l] for l in range(4)], v=[-p+(1-p)*dlt[l] for l in range(4)], rel=(s, p*(1-p))),
    'kink [c1,c2]   ': dict(kv=S, qv=C, u=[S]*4, v=[C]*4, rel=(S, 1-C**2)),
    '[c2,c3]        ': dict(kv=1, qv=0, u=[1]*4, v=[0]*4, rel=None),
    '[0,v] in I     ': dict(kv=0, qv=0, u=[0]*4, v=dlt, rel=None),
    '[u+1,1] in I   ': dict(kv=0, qv=0, u=[S*(gam[l]+sig[l]) for l in range(4)], v=[C*dlt[l] for l in range(4)], rel=(S, 1-C**2)),
}
e = lambda m: sp.I**m      # e(m/4) = i^m
for name, B in branches.items():
    u, v, rel = B['u'], B['v'], B['rel']
    ok1 = all(red(sp.sympify(u[l])**2+sp.sympify(v[l])**2-1, rel) == 0 for l in range(4))
    # discrete Fourier sums, n = 0..3
    Fu = [sp.expand(sum(sp.sympify(u[l])*e(-n*l) for l in range(4))/4) for n in range(4)]
    Fv = [sp.expand(sum(sp.sympify(v[l])*e(-n*l) for l in range(4))/4) for n in range(4)]
    ok2 = sp.expand(Fu[0]-B['kv']) == 0 and sp.expand(Fv[0]-B['qv']) == 0 and Fu[2] == 0 and Fv[1] == 0 and Fv[3] == 0
    Pi = 1
    for l in range(4):
        Pi = sp.expand(Pi*(sp.sympify(u[l])+I*sp.sympify(v[l])))
    Pi = red(Pi, rel)
    print(name, '| u^2+v^2=1:', ok1, '| DFT pattern:', ok2, '| Pi =', sp.factor(Pi) if Pi != 1 else 1)
    print('      u-hat(n mod 4):', Fu, ' v-hat(n mod 4):', Fv)

# kink: Pi = e^{-4ib}
b = sp.symbols('b', real=True)
Pi_kink = sp.expand((sp.sin(b)+I*sp.cos(b))**4)
print('kink: Pi - exp(-4ib) =', sp.simplify(sp.expand(sp.expand_complex(Pi_kink-sp.exp(-4*I*b)))))

# gluing values
def U(qv, kv):
    if qv == 0:
        return [(kv, sp.sqrt(1-kv**2)*dlt[l]) for l in range(4)]
    if qv > 0:
        return [(2*sp.sqrt(qv*(1-qv))*sig[l], qv+(1-qv)*dlt[l]) for l in range(4)]
    a = -qv
    return [(2*sp.sqrt(a*(1-a))*gam[l], qv+(1-a)*dlt[l]) for l in range(4)]
print('c_0  (q,k)=(0,0):', U(0, 0))
print('c_1  (q,k)=(1,0):', U(1, 0), ' kink at b=0:', (0, 1))
print('c_2  kink at b=pi/2:', (sp.sin(sp.pi/2), sp.cos(sp.pi/2)), ' [c2,c3]: (1,0)')
print('c_3  (q,k)=(0,1):', U(0, 1))
print('u+1  psi=0 :', [(0*(gam[l]+sig[l]), 1*dlt[l]) for l in range(4)])
end = [(sp.sin(sp.pi)*(gam[l]+sig[l]), sp.cos(sp.pi)*dlt[l]) for l in range(4)]
start = [(0, dlt[l]) for l in range(4)]
print('y=1  psi=pi:', end, ' y=0:', start, ' (S.2):', all(end[l] == start[(l+1) % 4] for l in range(4)))
