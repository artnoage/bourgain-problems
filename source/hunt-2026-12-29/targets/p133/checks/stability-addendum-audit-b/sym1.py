# Symbolic checks of the formulas of Section 5.1, 5.3 (d=1 and d=2), exact arithmetic (sympy)
from sympy import *
import itertools
# ---------- 1. symmetries for a general initial time --------------------------------
def check_sym(d):
    t,t1,th,mu,be = symbols('t t1 theta mu beta', real=True)
    X = symbols('x1:%d'%(d+1), real=True)
    A = symbols('a1:%d'%(d+1), real=True)
    W = symbols('w1:%d'%(d+1), real=True)
    s = t-t1; L=-t1
    g = 1+4*be*s
    tp = t1+mu**2*s/g
    w2 = sum(w**2 for w in W)
    pt_th = th-w2*s/g; pt_mu = mu/g; pt_a=[2*W[l]*s+A[l]*g for l in range(d)]; pt_w=[W[l]/g for l in range(d)]; pt_be=be/g
    phase = pt_th+sum(pt_w[l]*X[l] for l in range(d))+pt_be*sum(x**2 for x in X)
    Y = [pt_mu*(X[l]-pt_a[l]) for l in range(d)]
    # v = e^{i phase} pt_mu^{d/2} u(tp, Y).  Write v = E*u with E=e^{i phase} mu(t)^{d/2}
    # i v_t + Lap v = E*[ i E_t/E u + i u_t tp' + i sum u_l dY_l/dt + mu(t)^2 Lap u + 2 mu(t) sum (i phase_l) u_l + (i Lap phase - |grad phase|^2) u ]
    # demand: coefficient of u : 0, coefficient of u_l: 0, tp' = mu(t)^2
    c_u = I*(I*diff(phase,t)+Rational(d,2)*diff(pt_mu,t)/pt_mu) + I*sum(diff(phase,x,2) for x in X) - sum(diff(phase,x)**2 for x in X)
    c_l = [I*diff(Y[l],t)+2*pt_mu*I*diff(phase,X[l]) for l in range(d)]
    print('d=',d,'coef u:',simplify(c_u),' coef grad u:',[simplify(c) for c in c_l],' tp_t-mu(t)^2:',simplify(diff(tp,t)-pt_mu**2))
    # value at t1
    print('   p(t1)=p:',[simplify(e.subs(t,t1)-f) for e,f in zip([pt_th,pt_mu,*pt_a,*pt_w,pt_be],[th,mu,*A,*W,be])])
    T = t1+L/(mu**2-4*be*L); nu = mu/(mu**2-4*be*L)
    print('   tp(T)=0:',simplify(tp.subs(t,T)),' |tp|:',simplify(-tp-(mu**2-4*be*L)*(T-t)/g),' lambda:',simplify(-tp*g/mu-(T-t)/nu))
    x0=[2*W[l]*(T-t1)+A[l]*(1+4*be*(T-t1)) for l in range(d)]
    print('   x0=x(T):',[simplify(pt_a[l].subs(t,T)-x0[l]) for l in range(d)], ' g(T)-mu^2/(mu^2-4 be L):',simplify(g.subs(t,T)-mu**2/(mu**2-4*be*L)))
    # derivative in epsilon at p0
    e = symbols('epsilon', real=True)
    th1,mu1,be1 = symbols('theta_1 mu_1 beta_1', real=True)
    A1 = symbols('A1:%d'%(d+1), real=True); W1=symbols('W1:%d'%(d+1), real=True)
    sub = {th:e*th1, mu:1+e*mu1, be:e*be1}
    sub.update({A[l]:e*A1[l] for l in range(d)}); sub.update({W[l]:e*W1[l] for l in range(d)})
    der = [simplify(diff(q.subs(sub),e).subs(e,0)) for q in [pt_th,pt_mu,*pt_a,*pt_w,pt_be]]
    print('   (gamma_i(t)):',der,' sigma:',factor(simplify(diff(tp.subs(sub),e).subs(e,0))))
check_sym(1); check_sym(2)

# ---------- 2. (D_i S(t1))^sharp ------------------------------------------------------
def check_DS(d):
    L = symbols('L', positive=True); tau=1/L-1
    Yv = symbols('y1:%d'%(d+1), real=True); Xv = symbols('x1:%d'%(d+1), real=True)
    Q = Function('Q', real=True)
    x2 = sum(x**2 for x in Xv)
    S = L**(-Rational(d,2))*Q(*[x/L for x in Xv])*exp(-I*x2/(4*L)+I/L)
    def sharp(f):
        g = f.subs({Xv[l]:L*Yv[l] for l in range(d)},simultaneous=True)
        return exp(-I-I*tau)*L**Rational(d,2)*g*exp(I*L*sum(y**2 for y in Yv)/4)
    ops = {'i':I*S, 'd/2+x.grad':Rational(d,2)*S+sum(Xv[l]*diff(S,Xv[l]) for l in range(d))}
    for l in range(d):
        ops['-d_%d'%l]=-diff(S,Xv[l]); ops['i x_%d'%l]=I*Xv[l]*S
    ops['i|x|^2']=I*x2*S
    Qy = Q(*Yv); y2=sum(y**2 for y in Yv)
    Q1 = Rational(d,2)*Qy+sum(Yv[l]*diff(Qy,Yv[l]) for l in range(d))
    exp_ = {'i':I*Qy,'d/2+x.grad':Q1-I*L/2*y2*Qy,'i|x|^2':I*L**2*y2*Qy}
    for l in range(d):
        exp_['-d_%d'%l]=-diff(Qy,Yv[l])/L+I/2*Yv[l]*Qy; exp_['i x_%d'%l]=I*L*Yv[l]*Qy
    for k in ops:
        print('d=',d,k,simplify((sharp(ops[k])-exp_[k]).doit()))
check_DS(1); check_DS(2)

# ---------- 3. q(t) ---------------------------------------------------------------------
L,l = symbols('L ell', positive=True)  # L=|t1|, ell=|t|
x = symbols('x', real=True)
q_th=1/l-1/L; q_mu=L/l; q_be=Rational(1,4)*(L/l**2-1/l)
# S(t)= l^{-d/2} Q(x/l) exp(-i x^2/(4l)+i/l); G_q S(t1) = e^{i q_th+i q_be x^2} q_mu^{d/2} L^{-d/2} Q(q_mu x/L) exp(-i (q_mu x)^2/(4L)+i/L)
print('q(t): modulus arg',simplify(q_mu*x/L-x/l),' amplitude',simplify(q_mu/L-1/l),' phase',simplify(q_th+q_be*x**2-(q_mu*x)**2/(4*L)+1/L-(-x**2/(4*l)+1/l)))
# ---------- 4. exponents ----------------------------------------------------------------
for M in range(8,41,2):
    M=Integer(M)
    for d in (1,2):
        kap = M/2+Rational(3,4) if d==1 else M/2+Rational(1,2)
        k1 = M-3
        ok = {}
        if d==1:
            ok['4-2kap<=-kap-1/2']= 4-2*kap<=-kap-Rational(1,2)
            ok['7-2kap<=-1/2'] = 7-2*kap<=-Rational(1,2)
        else:
            ok['k1>=kap+1/2']=k1>=kap+Rational(1,2)
            ok['k1+M/2>=M+1']=k1+M/2>=M+1
            ok['k1+kap>=M+3/2']=k1+kap>=M+Rational(3,2)
            ok['k1+M >= M+1+1/2']=k1+M-Rational(1,2)>=M+1
            ok['M+1/2+M/2>=M+2']=M+Rational(1,2)+M/2>=M+2
            ok['3-k1<=-1/2']=3-k1<=-Rational(1,2)
        if not all(ok.values()): print('FAIL',M,d,ok)
print('exponents ok for even M in [8,40] (linear inequalities, so for all M>=8)')
print('M=8,d=2: slack', 'k1-kap-1/2 =',5-Rational(9,2)-Rational(1,2),' k1+M/2-(M+1) =',5+4-9,' k1+kap-(M+3/2) =',5+Rational(9,2)-Rational(19,2))
