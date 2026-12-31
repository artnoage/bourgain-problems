"""Exact bookkeeping of the exponents in 30.3, 30.4, 30.5, 30.8 (symbolic / rational)."""
import sympy as sp
s,d,tau,M,rho,b,a1=sp.symbols('s d tau M rho beta a_1',positive=True)
half=sp.Rational(1,2)
# general step: C_6 eta^k T L^(d/2) (S_0 + L^(w+d) P^(1/4)),  T=eta^-k L^M, P=L^(-2(s-1)), S_0=L^(-(s-w-d/2)*q)
def step(M,w,q): return sp.expand(M+d/2-(s-w-d/2)*q), sp.expand(M+d/2+w+d-(s-1)/2)
e=step(s/4,8*tau,half);  assert sp.simplify(e[0]-(-s/4+4*tau+3*d/4))==0 and sp.simplify(e[1]-(-s/4+8*tau+3*d/2+half))==0
e=step(s/4,4*tau,half);  assert sp.simplify(e[0]-(-s/4+2*tau+3*d/4))==0 and sp.simplify(e[1]-(-s/4+4*tau+3*d/2+half))==0
s1=2*(d+1)*tau; e=step(s/(2*(d+1)),s1,1/(d+1))
assert sp.simplify(e[0]-(-s/(2*(d+1))+d/2+2*tau+d/(2*(d+1))))==0 and sp.simplify(e[1]-(-s*d/(2*(d+1))+3*d/2+s1+half))==0
# Remark 1 in 30.4: conditions for general M
e=step(M,8*tau,half); m1=sp.solve(e[0],M)[0]; m2=sp.solve(e[1],M)[0]; m3=(s-8*tau-d/2)/2
assert sp.simplify(m2-(s/2-8*tau-(3*d+1)/2))==0 and sp.simplify(m1-m2-(4*tau+3*d/4+half))==0 and sp.simplify(m3-m2-(4*tau+5*d/4+half))==0
print("30.4, 30.8(i),(ii): exponents of (30.5)/(20.23) and Remark 1: right; bounds for M:",m2,"<",sp.simplify(m1),",",sp.simplify(m3))
# (ii) with M=s/4 (does the method give s/(4d) under (A1),(A2)?): leading coefficient of s in the first exponent and of the q_3 sum
for dd in range(1,7):
    first=sp.Rational(1,4)-sp.Rational(1,dd+1); q3=1-sp.Rational(dd+1,4)
    print(f"  (A1),(A2), d={dd}, M=s/4: coefficient of s in Step 1: {first}, in the q_3 sum (must be >0): {q3} ->",
          "possible for large s" if first<0 and q3>0 else "NOT possible with this method", f"; s/(4d)=s/{4*dd}, s/(2d(d+1))=s/{2*dd*(dd+1)}")
# powers of eta: N=eta^(-10/s), B=N^(8 tau) (30.x) or N^(6 tau) (20.3); with B^15 N^(10d) <= eta^(-1/50): B<=eta^(-1/750)
B=sp.Rational(1,750)
assert 4-15*B > sp.Rational(39,10) and 4-sp.Rational(1,5)-5*B > sp.Rational(37,10) and 3-sp.Rational(1,5)-4*B > sp.Rational(27,10)
assert 10+0 > 4                                    # eps^20 = eta^10
assert sp.Rational(39,10)-half == sp.Rational(34,10)  # eta^3.9/r <= r eta^3.4 with r>=eta^(1/4)
assert sp.Rational(39,10)-sp.Rational(31,10)-sp.Rational(1,4) == sp.Rational(55,100)
# Theta_h = N^(1/50): Theta_h^s = eta^(-1/5); x^-rho = Theta_h^(-rho/2) = N^(-rho/100) = eps^(20 rho/(100 s))
assert sp.Rational(10,50)==sp.Rational(1,5) and sp.Rational(20,100)==sp.Rational(1,5)
# 30.3: Theta=P^(-1/(2s)); Theta^(s-1) P = P^((s+1)/(2s)); x_Theta^-rho = P^(rho/(4s))
assert sp.simplify(1-(s-1)/(2*s)-(s+1)/(2*s))==0
# 30.5
for dd in range(1,9):
    c8=sp.Rational(1,20*7**dd); p=sp.Symbol('p')
    for r in (sp.Rational(1,8),sp.Rational(1,100)):
        for ss in (10**5,10**7):
            d1=r*c8/(4*(ss-1)); th=4*d1/r
            assert sp.simplify(th*(ss-1)-c8)==0 and th*r/2==2*d1 and d1<c8<sp.Rational(1,10) and 2*c8<sp.Rational(1,8)
    c5d=1/(8*3**dd*sp.log(8*sp.sqrt(5)))
    assert sp.simplify(2*3**dd*sp.log(8*sp.sqrt(5))*c5d)==sp.Rational(1,4)      # threshold: r_0=eta^(1/4)
    assert sp.simplify(sp.Rational(1,7**dd)*3**dd*sp.log(8*sp.sqrt(5))*c5d)==sp.Rational(1,8*7**dd) and sp.Rational(1,8*7**dd)>2*c8
print("powers of eta and the parameters of 30.3 and 30.5: right")
print("ALL TESTS PASSED")
