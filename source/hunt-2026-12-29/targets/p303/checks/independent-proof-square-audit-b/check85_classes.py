"""Do the eight coins of 8.5 belong to the classes of Lemma 4.2 as claimed?  Exact arithmetic (sympy); a=b=1, ahat=bhat=1/sqrt2."""
from sympy import *
R=Rational; I_=I; s2=sqrt(2)
def K33_A(p,q,x,y,eta): Kp=Matrix([[p,x+I_*y],[x-I_*y,q]]); return simplify((eta.T*Kp*eta)[0])
def show(name,Kp,k,K33,X0,v0,case):
    p,q=Kp[0,0],Kp[1,1]; x,y=re(Kp[0,1]),im(Kp[0,1]); r0=Matrix([X0,-v0])/s2 if X0 is not None else None
    detQ=simplify(p*q-x**2); detKp=simplify(Kp.det()); adj=Matrix([[q,-Kp[0,1]],[-Kp[1,0],p]])
    out=[name,"p,q,x,y=",p,q,x,y,"detQ=",detQ,"detK'=",detKp]
    P=lambda r: simplify(expand(K33*detKp-((k-r).H*adj*(k-r))[0]))
    if case in "AB":
        gr=simplify(re((adj*(k-r0))[0])),simplify(re((adj*(k-r0))[1])); out+=["P(r0)=",P(r0),"grad=",gr]
        cal=Matrix(3,3,lambda i,j: 0); cal[:2,:2]=Kp; cal[:2,2]=k-r0; cal[2,:2]=(k-r0).H; cal[2,2]=K33; out+=["rank calK(r0)=",cal.applyfunc(simplify).rank()]
    if case=="C":
        m=(adj*k).applyfunc(lambda z: simplify(re(expand_complex(z)))); cp=simplify(expand(K33*detKp-(k.H*adj*k)[0]-p*m[0]**2/x**2-2*m[0]*m[1]/x)); out+=["m=",list(m),"v0=m1/(ahat x)=",simplify(m[0]*s2/x),"c'=",cp,"p c' sign",sign(p*cp)]
    print(*out)
e=Matrix([s2*R(1,2),-s2*R(1,3)])
for n,(p,q,x,y) in {"SS+":(1,1,R(5,4),R(1,2)),"SS-":(1,-1,R(3,4),R(1,2)),"EE+":(1,1,R(3,5),R(2,5)),"EE-":(1,1,R(3,5),R(6,5))}.items():
    Kp=Matrix([[p,x+I_*y],[x-I_*y,q]]); X0,v0=R(1,2),R(1,3); r0=Matrix([X0,-v0])/s2; k=(I_*Kp*e+r0).applyfunc(simplify); show(n,Kp,k,K33_A(p,q,x,y,e),X0,v0,"A")
for n,(m_,K33) in {"B>":(R(1,5)+I_/7,R(1)),"B<":(R(1,5)+I_/2,-R(1,2))}.items():
    z=Matrix([1,R(1,2)+I_]); Kp=(z*z.H).applyfunc(simplify); X0,v0=R(1,3),R(1,2); r0=Matrix([X0,-v0])/s2; mu=s2*m_; k=(mu*z+r0).applyfunc(simplify); show(n,Kp,k,K33,X0,v0,"B"); print("    lambda K33 - |mu|^2 =",simplify(K33-abs(mu)**2))
for n,c in {"C+":R(5,8),"C-":-R(5,8)}.items():
    Kp=Matrix([[1,1+I_/2],[1-I_/2,0]]); k=Matrix([R(3,20)+7*I_/10,-R(1,6)+I_])/(2*s2); show(n,Kp,k,(1-16*c)/20,None,None,"C")
