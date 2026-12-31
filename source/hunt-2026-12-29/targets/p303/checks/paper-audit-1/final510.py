# exact/ball check of the last lines of the proof of Prop. 5.10 from the rounded constants of Lemma 5.11 only
from flint import arb, fmpq, ctx
ctx.prec=100
q=lambda a,b=1: arb(fmpq(a,b))
logG=q(-53829,200000)-q(3,16)*q(4,9)+q(1,8)*q(8,81)-q(5791,100000)
print('log Gamma >=',logG.str(10),' >= -0.398043:', bool(logG>q(-398043,1000000)))
G2=(2*logG).exp(); print('Gamma^2 >=',G2.str(10),' >= 0.45109:',bool(G2>q(45109,100000)))
r=q(45109,100000)/(1-q(43254,100000)); print('1-lambda_2 >=',r.str(10),' >= 0.7949:',bool(r>q(7949,10000)))
o=1-q(-32642,100000).exp(); print('R_- <=',o.str(10),' <= 0.2785:',bool(o<q(2785,10000)))
print('-0.269145-1/12+1/81-0.05791 =',(q(-269145,1000000)-q(1,12)+q(1,81)-q(5791,100000)).str(10))
# is the monotonicity used in the right direction?  (1-l1)(1-l2)>=G2, l1>=0.43254 -> 1-l2 >= G2/(1-l1) >= G2/0.56746
