# the "N large / q large" conditions are simultaneously satisfiable (log-scale check), A=1, eps'=1/40, a'=1/100 as sample values
from math import log
A=1; A1=2*A+4; ep=1/40; beta=1-4*ep; sig=1-7*ep; kap=ep/8; ap=0.01
# (6.1) and Phi(q)<q with L=log q ; D=D(b(q)) ~ (2A1*6L)^6
def lD(L): return 6*log(2*A1*6*L)
def lD1(L): return (log(10)+lD(L))/sig
L=5.0
while not (log(5)+lD1(L)+0.01<=L/3 and log(6)+lD1(L)<L): L+=1
print("(6.1) and Phi(q)<q hold from about log q =",L, "; there log Phi(q) =",round(log(6)+lD1(L),1))
# n <= q^{1/4}: 6 b^{eps'} D D1
L2=L
while not (log(6)+ep*(6*L2+log(2))+lD(L2)+lD1(L2)<=L2/4): L2+=1
print("(6.3) from about log q =",L2)
# Prop. E: D^{31} <= N^{kappa}, D=(log N)^40 ; deg P <= D^6 log lambda
x=1e3
while not (31*40*log(x)<=kap*x): x*=1.01
print("last step of Prop. E from about log N = %.3g"%x)
q=2*A1*x; print(" there q(N)=%.3g, D^sigma/2 vs C q^3: log10 ratio %.1f"%(q,(6*sig-3)*log(q)/log(10)))
# order of the chain q -> Phi(q): length
Lq=log(q); k=0
while Lq>L2: Lq=log(6)+lD1(Lq); k+=1
print("inner chain length from q(N) down to the threshold:",k)
