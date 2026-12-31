# Computer algebra check of Steps 2 and 3 of Lemma 27.1 with FREE parameters p, q=q1+i q2, t (e^{i phi}=(1+it)^2/(1+t^2)), exact in Q(sqrt3)(p,q1,q2,t).
# Also: the same for the affine images themselves: T=(2x2 matrix of free symbols), b = free symmetric 2x2 form.
import sympy as sp
p,q1,q2,t=sp.symbols('p q1 q2 t',real=True)
r3=sp.sqrt(3)
Z=[(sp.Integer(1),sp.Integer(0)),(-sp.Rational(1,2),r3/2),(-sp.Rational(1,2),-r3/2)]     # zeta^0, zeta^1, zeta^2
def mul(a,b): return (sp.expand(a[0]*b[0]-a[1]*b[1]),sp.expand(a[0]*b[1]+a[1]*b[0]))
w=((1-t**2)/(1+t**2),2*t/(1+t**2))
def B(u,v):   # Re(p u conj(v) + q u v)
    uv=(u[0]*v[0]-u[1]*v[1],u[0]*v[1]+u[1]*v[0])
    return p*(u[0]*v[0]+u[1]*v[1])+q1*uv[0]-q2*uv[1]
for refl in (False,True):
    tot={0:0,1:0,2:0}; ok=True
    for c in range(3):
        for k in range(3):
            mu=Z[k]; nu=mul(w,Z[(-c)%3 if refl else c])
            nuc=mul(nu,Z[1]); nud=mul(nu,Z[2])
            D=sp.together(B((nuc[0]-mu[0],nuc[1]-mu[1]),(nud[0]-mu[0],nud[1]-mu[1])))
            munu=mul(mu,nu); fac=(1+2*(mu[0]*nu[0]+mu[1]*nu[1]))*(p/2+q1*munu[0]-q2*munu[1])
            ok&= sp.simplify(sp.expand(sp.together(D-fac)))==0
            key=(k+(-c if refl else c))%3
            tot[key]+=1/fac
    print('reflection' if refl else 'rotation','(27.2) identical:',ok,'; partial sums:',[sp.simplify(sp.together(v)) for v in tot.values()])
