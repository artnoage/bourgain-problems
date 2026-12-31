# exact symbolic verification of the algebraic identities of Sections 3.1, 4.1, 4.2, 4.4
from sympy import symbols, simplify, together, I, sqrt, conjugate, Rational, factor, expand, diff
q,p,c,q1,p1,c1,z,w=symbols('q p c q1 p1 c1 z w')
g=lambda x: q-c/(x-p)
h=lambda x: q1-c1/(x-p1)
Z=lambda e: simplify(together(e))==0
# (3.1)
print('3.1 diff', Z(g(z)-g(w)-c*(z-w)/((z-p)*(w-p))), 'deriv', Z(diff(g(z),z)-c/(z-p)**2))
# (3.2)
ginv=lambda x: p-c/(x-q)
print('3.2', Z(ginv(g(z))-z))
# (3.3)
Q=q-c/(q1-p); P=p1-c1/(p-q1); CC=c*c1/(q1-p)**2
print('3.3', Z(g(h(z))-(Q-CC/(z-P))))
# (4.2),(4.3)
A,B,PP,a,b=symbols('A B PP a b')
M=lambda x: A-B/(x-PP)
dM=lambda x: B/(x-PP)**2
print('4.2', Z(diff(M(z),z)-dM(z)), Z(M(z)-M(w)-B*(z-w)/((z-PP)*(w-PP))))
print('4.3a', Z((M(z)-M(w))**2-dM(z)*dM(w)*(z-w)**2))
print('4.3b', Z((M(z)-M(w))/((M(z)-M(a))*(M(w)-M(a)))-(z-w)/((z-a)*(w-a))/dM(a)))
# M of the contact lemma
e=symbols('e')
print('M contact', Z(e*(z-a)/(z-b)-(e-e*(a-b)/(z-b))))
# (4.13)
X,X1,X2,y=symbols('X X1 X2 y')
M1=lambda t:(X-X1)*(t-X2)/((t-X1)*(X-X2))
print('4.13a', Z(M1(y)-1-(y-X)*(X2-X1)/((y-X1)*(X-X2))))
print('4.13b', Z(diff(M1(y),y)/(M1(y)-1)-(X-X1)/((y-X)*(y-X1))))
# quotient of the two conditions (4.11)
yt=symbols('yt')
print('step0', Z(((X-X1)*(y-yt)/((y-X)*(y-X1)))/((X-X2)*(y-yt)/((y-X)*(y-X2)))-M1(y)))
# last step: Theta_n for ztilde1, ztilde2
t1,t2,pg=symbols('t1 t2 pg')
Mn1=lambda t:(z-t1)*(t-t2)/((t-t1)*(z-t2))
r=((z-t1)/((z-pg)*(t1-pg)))/((z-t2)/((z-pg)*(t2-pg)))
print('last step', Z(r-Mn1(pg)))
r=(z-t1)/((pg-z)*(pg-t1))
print('last step 4.13', Z(diff(Mn1(w),w).subs(w,pg)/(Mn1(pg)-1)-r))
