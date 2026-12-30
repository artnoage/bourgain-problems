# Sign conventions of Section 5: (5.2) turns i qdot=dH/dqbar into (4.5) for varsigma^{-1}H; one-form alpha'=-Im sum qbar dq = sum |q|^2 dtheta;
# d(alpha')=-i sum dq^dqbar; iota_X d(alpha_0) = -dF for (4.5).
import sympy as sp
t=sp.symbols('t',real=True); vs=sp.Rational(1,4096)
N=2
I=sp.symbols('I1 I2',positive=True)
th=[sp.Function('th%d'%j)(t) for j in range(N)]; y=[sp.Function('y%d'%j)(t) for j in range(N)]
Q=sp.symbols('q1 q2'); QB=sp.symbols('b1 b2')
a,b,c=sp.symbols('a b c',real=True)
# a real Hamiltonian with generic non-gauge-invariant and diagonal terms
H=a*Q[0]*QB[0]*Q[1]*QB[1]+b*(Q[0]**2*QB[0]*QB[1]+QB[0]**2*Q[0]*Q[1])+c*(Q[0]**2*Q[1]+QB[0]**2*QB[1])+Q[0]*QB[0]+3*Q[1]*QB[1]
TH=sp.symbols('T1 T2',real=True); Y=sp.symbols('Y1 Y2',real=True)
q=[sp.sqrt(I[j]*(1+vs*Y[j]))*sp.exp(-sp.I*TH[j]) for j in range(N)]
qb=[sp.sqrt(I[j]*(1+vs*Y[j]))*sp.exp(sp.I*TH[j]) for j in range(N)]
sub=dict(zip(Q+QB,q+qb))
h=H.subs(sub,simultaneous=True)/vs
import random
random.seed(3)
worst=0
for trial in range(5):
    val={I[0]:random.uniform(.3,1),I[1]:random.uniform(.1,.5),a:random.uniform(-1,1),b:random.uniform(-1,1),c:random.uniform(-1,1),
         TH[0]:random.uniform(0,6),TH[1]:random.uniform(0,6),Y[0]:random.uniform(-1,1),Y[1]:random.uniform(-1,1)}
    for j in range(N):
        thd=sp.diff(h,Y[j])/I[j]; yd=-sp.diff(h,TH[j])/I[j]                # (4.5)
        qdot=sp.diff(q[j],TH[j])*thd+sp.diff(q[j],Y[j])*yd
        rhs=sp.diff(H,QB[j]).subs(sub,simultaneous=True)
        worst=max(worst,abs(complex(sp.N((sp.I*qdot-rhs).subs(val),40))))
        # one-form components: -Im(qbar dq) in directions theta_j, y_j
        f1=-sp.im(complex(sp.N((qb[j]*sp.diff(q[j],TH[j])).subs(val),30)))
        f2=-sp.im(complex(sp.N((qb[j]*sp.diff(q[j],Y[j])).subs(val),30)))
        worst=max(worst,abs(f1-float((I[j]*(1+vs*Y[j])).subs(val))),abs(f2))
print("max deviation (i qdot - dH/dqbar, one-form):",worst)
