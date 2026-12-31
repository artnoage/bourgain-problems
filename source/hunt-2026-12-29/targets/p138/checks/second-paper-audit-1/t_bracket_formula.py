# exact check of the explicit one-mode formula used in the second derivation of Lemma 6.1
import sympy as sp, itertools
u,v,xi=sp.symbols('u v xi')      # v = conjugate of u
J=u*v-xi; I=sp.I
def br(G,F): return sp.expand(-I*(sp.diff(G,u)*sp.diff(F,v)-sp.diff(G,v)*sp.diff(F,u)))
ok=0
def P(x,e): return x**e if e>=0 else sp.Integer(0)
for m,mp in itertools.product(range(4),repeat=2):
    for k,kp in itertools.product(range(4),repeat=2):
        # opposite signs: J^m u^k , J^mp v^kp
        lhs=br(J**m*u**k,J**mp*v**kp)
        rhs=0
        if k*kp: rhs+=k*kp*J**(m+mp)*u**(k-1)*v**(kp-1)
        if k*mp+m*kp: rhs+=(k*mp+m*kp)*J**(m+mp-1)*u**k*v**kp
        assert sp.expand(lhs+I*rhs)==0; ok+=1
        # equal signs: J^m u^k , J^mp u^kp
        lhs=br(J**m*u**k,J**mp*u**kp); rhs=0
        if k*mp-m*kp: rhs=(k*mp-m*kp)*J**(m+mp-1)*u**(k+kp)
        assert sp.expand(lhs+I*rhs)==0; ok+=1
print('one-mode bracket formula: exact in',ok,'cases')
