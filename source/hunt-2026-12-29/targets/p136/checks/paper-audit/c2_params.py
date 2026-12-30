# all inequalities between powers of kappa that are used in Sections 6-10; exponents as rationals.
# X <= Y for m large  <=>  exp(X) > exp(Y)  (strict, so that constants C, C_B, c_1,... are absorbed)
from fractions import Fraction as F
worst={}
def need(name,lhs,rhs):      # kappa^lhs << kappa^rhs
    d=lhs-rhs
    worst[name]=min(worst.get(name,(10**9,None)),(d,(B,th)))
    assert d>0,(name,B,th,d)
for B in list(range(2,40))+[100,1000]:
  for th in (F(1,80),F(1,60),F(1,40)):
    Ms=20*B; beta=50*B; M0=2*Ms+1; M1=300*B
    mu=F(1,10)+14*th; eps=th; nu=beta+16*th+8; sm=mu/2
    ns=nu+sm; cs=F(Ms); rQ2=ns-cs
    need("mu>=k^1/2",F(1,2),mu); need("mu<=k^1/4",mu,F(1,4))
    need("nu<=k^(b+8)",nu,F(beta+8)); need("nu>=k^(b+9)",F(beta+9),nu)
    need("nu<=k^20",nu,F(20)); need("rQ2<=k^20 c*",rQ2,20+cs); need("nu sqrt mu<=rQ2",ns,rQ2)
    need("c*^2<=mu",2*cs,mu); need("nu sqrtmu>=k^(b+10)",F(beta+10),ns)
    need("W2",32*th,F(1,100)); 
    need("W4",F(40*B),F(1,10)+(16*B+14)*th+8*(B+1)+46)
    need("8.3: Q<=k^9",(rQ2-cs)/2,F(9)); need("8.3: q",rQ2,sm)
    need("8.4b dir",F(M1-1),F(2*M0)); need("(8.8)a",F(-M0),-F(M1,3)); need("(8.8)b",F(M1,3)-M0-1,rQ2)
    need("8.4c lower",F(0),F(2*Ms-M0)); 
    need("9.2 t1",F(M1,3)-M0-1,ns); need("9.2 t2",F(M1-1,2)-M0,ns); need("9.2 t3",F(M1-2),ns)
    need("8.5: mu/k",F(0),1*F(1)*(mu-1)); need("8.5: sqrtmu/k",F(0),sm-1)
    need("step2: rQ2/mu<=rQ",rQ2-mu,rQ2/2)
    need("8.2 xi^2<=Delta",2*(mu+nu-1),mu+nu)
    need("10.1: k^20/3",rQ2/3,F(6))
    need("N0",F(1)+ns, F(0)); 
    # time: sigma_1 <= 12 N0 l/rho  <= kappa^-(beta+M1+13)
    need("time",F(beta+M1+13),1+ns+M1)
    M=80*(beta+M1+13)+3
    assert M==28000*B+1043
for k,v in worst.items(): print(f"{k:22s} smallest margin {float(v[0]):9.4f} at (B,theta)={v[1][0]},{v[1][1]}")
