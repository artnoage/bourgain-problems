# Exact checks of the algebraic identities and rational numbers used in INDEPENDENT-PROOF-TRIANGULAR.md (sympy + fractions only).
# S_ (sympy) and Sn stand for the series F of Section 8, S0 for G_0, Yc for y(x,w).
from sympy import *
from fractions import Fraction as Fr
ok=lambda name,b: print(('ok   ' if b else 'FAIL ')+name)
# ---- section 2
r0,r1,r2,c=symbols('r0 r1 r2 c',real=True)
e1=r0**2+r1**2+r2**2; e2=r0**2*r1**2+r1**2*r2**2+r0**2*r2**2; pr=r0*r1*r2
S=(1-e1)**2-4*e2+8*pr*c
q2=(1+r2**2-r0**2-r1**2)/2
ok('(2.2) 4s^2=S', expand(4*(q2**2-(r0**2*r1**2+r2**2-2*pr*c))-S)==0)
ok('(2.3) S(r,0)', expand(S.subs(c,1)-(1+r0+r1+r2)*(1+r0-r1-r2)*(1-r0+r1-r2)*(1-r0-r1+r2))==0)
ok('      S(r,pi)', expand(S.subs(c,-1)-(1-r0-r1-r2)*(1-r0+r1+r2)*(1+r0-r1+r2)*(1+r0+r1-r2))==0)
# ---- section 3
K,L,a0,a1,a2=symbols('K lambda a0 a1 a2',real=True)   # a_j = sigma_j
V=a0+a1+a2; E2=a0*a1+a1*a2+a0*a2; E3=a0*a1*a2
rr=[L**2+a**2 for a in (a0,a1,a2)]
f1=sum(rr); f2=rr[0]*rr[1]+rr[1]*rr[2]+rr[0]*rr[2]
P=expand((L+I*a0)*(L+I*a1)*(L+I*a2)*(K-I*V)); reP=expand((P+P.subs(I,-I))/2) if False else expand(re(P))
S3=(1-f1)**2-4*f2+8*reP
rhs=(K-L)**2*((K-L)*(K+3*L)+4*E2)
d=expand(S3-rhs); d=expand(rem(Poly(d,K),Poly(K**2+V**2-1,K)).as_expr())
ok('(3.4) S=(K-l)^2[(K-l)(K+3l)+4 eps2]  (mod K^2+V^2=1)', simplify(d)==0)
# ---- section 6 coordinates
s1,s2=symbols('s1 s2',positive=True); s0=-s1*s2/(s1+s2)
W=(s1**2+s1*s2+s2**2)/(s1+s2); qq=-s0*s1*s2
R=[L**2+s**2 for s in (s0,s1,s2)]
g1=sum(R); g2=R[0]*R[1]+R[1]*R[2]+R[0]*R[2]; g3=R[0]*R[1]*R[2]
ok('(6.2) V', simplify(s0+s1+s2-W)==0)
ok('      e1', simplify(g1-(W**2+3*L**2))==0)
ok('      e2', simplify(g2-(2*W*(L**2*W+qq)+3*L**4))==0)
ok('      g^2', simplify(g3-(L**6+(L**2*W+qq)**2))==0)
ok('(6.3) e2^2-4V^2g^2', simplify(g2**2-4*W**2*g3-(9*L**8+8*L**6*W**2+12*L**4*W*qq))==0)
A0,A1,A2=symbols('A0 A1 A2',positive=True)
E=1/(A0*A1*A2)**2; h1=1/A0**2+1/A1**2+1/A2**2; h2=E*(A0**2+A1**2+A2**2)
ok('(6.3) 4e1g^2-e2^2', simplify(4*h1*E-h2**2-E**2*(A0+A1+A2)*(-A0+A1+A2)*(A0-A1+A2)*(A0+A1-A2))==0)
# ---- section 7
x=symbols('x')
ok('Sec. 7, x=sin^2', expand((4*x-3)*(1-3*x)**2-4*x*(2-3*x)**2+3*(x-1)**2)==0)
# ---- section 8
x0,x1,x2,w,X,s=symbols('x0 x1 x2 w X s')
v=Matrix([2,1,1])/sqrt(6); C=eye(3)-2*v*v.T
u=[(1+t)/(1-t) for t in (x0,x1,x2)]; Sig=(4*u[0]+u[1]+u[2])/6
G=(eye(3)-diag(x0,x1,x2)*C).inv()
ok('(8.1)', all(simplify(G[i,j]-((u[i]+1)/2*(1 if i==j else 0)-v[i]*v[j]/2*(u[i]-1)*(u[j]+1)/Sig))==0 for i in range(3) for j in range(3)))
S_,S0,T=symbols('S S0 T')
S00=1; S01=1; S11=4-3*S_; S12=3*S_-2; S1=3-2*S0
ok('8.2 linear relations', all(expand(t)==0 for t in [Rational(2,3)*(S00-S_)-Rational(1,6)*(S11-S_), Rational(2,3)*S00+Rational(1,3)*S01-1, Rational(2,3)*S01+Rational(1,6)*(S11+S12)-1, Rational(2,3)*S0+Rational(1,3)*S1-1]))
f=(S_-1)/2
SS=[[S00,S01,S01],[S01,S11,S12],[S01,S12,S11]]; Si=[S0,S1,S1]
M=[[ (1 if i==j else 0)-simplify(v[i]*v[j]/2)*(SS[i][j]+Si[i]-Si[j]-S_) for j in range(3)] for i in range(3)]
pred=[[1+2*f/3,f/3+(1-S0)/2,f/3+(1-S0)/2],[f/3-(1-S0)/2,1+2*f/3,-f/3],[f/3-(1-S0)/2,-f/3,1+2*f/3]]
ok('(8.3) M', all(expand(M[i][j]-pred[i][j])==0 for i in range(3) for j in range(3)))
q=x*(3+x)**2-w*(1+3*x)**2
p=w/x; U=(1+x)/(1-x); Ainn=4*U*(1+p)+2*(1-p)
ok('(8.4) inner average', simplify((2*(1-p))**2/(Ainn**2-64*U**2*p)-(1-x)**2*(x-w)/q)==0)
ok('(8.6) d_w y', simplify((-1/(x-w)+(1+3*x)**2/q)/2-4*x*(x**2-1)/((x-w)*q))==0)
Q=expand(q-(x-w)*diff(q,x))
ok('      q-(x-w)q\'', expand(Q-(-2*x**3+(12*w-6)*x**2+(12*w-18*w**2)*x+8*w-6*w**2))==0)
op=lambda g: 2*(x-w)*q*diff(g,x)+g*Q
g=((3*w-1)*x+w-3)/(3*w*(1-w)); ok('(8.7) certificate', simplify(op(g)-8*(1+x)*(x**2-1))==0)
ok('(8.8) partial fractions', simplify((1-x)**2/(x*(1+x))-(1+1/x-4/(1+x)))==0)
sx=(x-w)/((1-w)*(1+x)); XX=-4*w/(1-w)**2
ok('8.4 substitution', simplify(sx**2*(3-2*sx)**2-2*XX*sx - (diff(sx,x)*(x-w)/(1-w))**2*q/(x-w))==0)
uu=s*(3-2*s); et2=uu**2-2*X*s
ok('8.4 dlog', simplify(2*(uu*diff(et2,s)/2-diff(uu,s)*et2)/(uu**2-et2)-3*(1-2*s))==0)
g=-((1+w)*x+3-5*w)/(4*w*(1-w)); ok('(8.12) certificate', simplify(op(g)-2*(3*(1-w)*(x**2-1)-6*(1+w)*x*(x-1)-q))==0)
# coefficients
N=60
Pn=[Fr(1),Fr(1,3)]
for n in range(1,N): Pn.append((Pn[n]/3+n*Pn[n-1])/(n+1))
Sn=[Fr(1)]+[Pn[n]**2-Pn[n-1]**2 for n in range(1,N+1)]; Tn=[Fr(0)]+[(Pn[n]-Pn[n-1])**2 for n in range(1,N+1)]
# ODE (8.11): theta^2 S + 2w/(1-w^2) theta S + 8w/(9(1-w)^2) S=0, times (1-w)^2(1+w)
co={0:1,1:-1,2:-1,3:1}
okk=True
for n in range(0,N+1):
    t=sum(c_*Fr((n-j)**2)*Sn[n-j] for j,c_ in co.items() if n-j>=0)
    t+=sum(c_*Fr(n-j)*Sn[n-j] for j,c_ in {1:2,2:-2}.items() if n-j>=0)
    t+=sum(c_*Sn[n-j] for j,c_ in {1:Fr(8,9),2:Fr(8,9)}.items() if n-j>=0)
    okk&=(t==0)
ok('(8.11) ODE for sum F_n w^n, coefficients n<=%d'%N, okk)
# hypergeometric form
from math import factorial as F, comb
hyp=[Fr(0)]*(N+1)
for m in range(0,N+1):
    cm=Fr(F(3*m),F(m)**3*27**m)*(-4)**m
    for j in range(0,N+1-m): hyp[m+j]+=cm*(comb(2*m+j-1,j) if m>0 else (1 if j==0 else 0))
ok('(8.10) F = sum (3n)!/n!^3 (Xi/27)^n, n<=%d'%N, hyp==Sn)
# (8.12) theta T=(1+w)/(1-w) theta S+4w/(3(1-w)^2) S, times (1-w)^2
okk=True
for n in range(N+1):
    l=sum(c_*Fr(n-j)*Tn[n-j] for j,c_ in {0:1,1:-2,2:1}.items() if n>=j)
    rr_=sum(c_*Fr(n-j)*Sn[n-j] for j,c_ in {0:1,2:-1}.items() if n>=j)+(Fr(4,3)*Sn[n-1] if n>=1 else 0)
    okk&=(l==rr_)
ok('(8.12) relation T,F, n<=%d'%N, okk)
# table and sums
fn=[None]+[Sn[n]/2 for n in range(1,N+1)]
tn=lambda n:(fn[n]+Fr(4,9)*fn[n-1])**2
sn=lambda n:Fr(1,2)*(Fr(2,3)*fn[n]+Tn[n]+Fr(4,27)*Tn[n-1])**2+(fn[n]/3+Fr(2,27)*Tn[n-1])**2
for n in range(1,9): print('   n=%d f_n=%s=%.6f  T_n=%s=%.6f'%(n,fn[n],float(fn[n]),Tn[n],float(Tn[n])), ('t_n=%.6f s_n=%.6f'%(float(tn(n)),float(sn(n))) if n>1 else ''))
A=sum(tn(n) for n in range(2,9)); B=sum(sn(n) for n in range(2,9)); print('   sums n=2..8:',float(A),float(B))
ok('sum t < 0.0172, sum s < 0.0279', A<Fr(172,10000) and B<Fr(279,10000))
y=[Fr(1)]+[abs(Pn[n]-Pn[n-1]) for n in range(1,N+1)]; Y=[Fr(1)]+[Pn[n]+Pn[n-1] for n in range(1,N+1)]
c1,c2=Fr(524,1000),Fr(1185,1000)
ok('y_7,y_8,Y_7,Y_8 bounds (cubed)', y[7]**3*49<=c1**3 and y[8]*4<=c1 and Y[7]**3*7<=c2**3 and Y[8]*2<=c2)
print('   y7,y8,Y7,Y8 =',y[7],y[8],Y[7],Y[8])
F_=c1*c2/2; G9=c1**2/Fr(208,100); G8=c1**2/2*Fr(9,8)   # 9^(1/3)>2.08
ok('2.08^3<9', Fr(208,100)**3<9)
tail_t=F_**2/8; tail_s=(Fr(1,2)*(Fr(2,3)*F_+G9+Fr(4,27)*G8)**2+(F_/3+Fr(2,27)*G8)**2)/8
print('   tails:',float(tail_t),float(tail_s),' totals:',float(A+tail_t),float(B+tail_s),' 10/243=',10/243)
ok('totals < 10/243', A+tail_t<Fr(10,243) and B+tail_s<Fr(10,243))

# symbolic form of two hand computations in 8.4 and 8.6
a_=Function('a')(w); th=lambda h_: w*diff(h_,w)
ode=lambda h_: th(th(h_))+2*w/(1-w**2)*th(h_)+8*w/(9*(1-w)**2)*h_
ok('8.6 ODE for a  = -(1+w) * (8.11) for (1-w)a', simplify((w**2-1)*th(th(a_))+2*w**2*th(a_)+w**2*a_+w*(1+w)/(9*(1-w))*a_+(1+w)*ode((1-w)*a_))==0)
ka=(1-w)/(1+w); Xi=-4*w/(1-w)**2; tX=lambda h_: ka*th(h_)
ok('8.4 theta_Xi = (1-w)/(1+w) theta_w', simplify(Xi/diff(Xi,w)-w*ka)==0)
hg=tX(tX(a_))-Xi*(tX(tX(a_))+tX(a_)+Rational(2,9)*a_)
ok('(8.11) from the equation in Xi', simplify(hg-ode(a_))==0)
import math
up=lambda q_: Fr(math.ceil(q_*10**6),10**6)
print('   t_n rounded up:',[float(up(tn(n))) for n in range(2,9)],float(sum(up(tn(n)) for n in range(2,9))))
print('   s_n rounded up:',[float(up(sn(n))) for n in range(2,9)],float(sum(up(sn(n)) for n in range(2,9))))
c3=Fr(3105,10000); T1,T2=Fr(1321,10000),Fr(1545,10000)
ok('constants for n>=9', c1*c2/2<=c3 and c1**2<=Fr(2746,10000) and Fr(2746,10000)/Fr(208,100)<=T1 and Fr(2746,10000)/2*Fr(9,8)<=T2
   and Fr(2,3)*c3<=Fr(2070,10000) and Fr(4,27)*T2<=Fr(229,10000) and c3/3<=Fr(1035,10000) and Fr(2,27)*T2<=Fr(115,10000)
   and Fr(1,2)*(Fr(2070+1321+229,10000))**2+Fr(1150,10000)**2<=Fr(788,10000) and c3**2/8<=Fr(121,10000) and Fr(788,10000)/8<=Fr(99,10000))
ok('final comparison', Fr(24,729)+4*Fr(378,10000)<Fr(185,1000)<Fr(197,1000)<Fr(144,729) and Fr(144,729)+4*Fr(293,10000)<Fr(315,1000)<Fr(362,1000)<Fr(264,729))
