default(parisize,"800M");
[Y,X,w];
a=3/5;b=4/5;t=1/2;x1=1/3;x2=-2/5;y1=3/4;y2=5/7;T0=-1/6;
T=[0,I*t,x1+I*y1;-I*t,0,x2+I*y2;x1-I*y1,x2-I*y2,T0];
\\ C = phi phi^* + sum over the orthonormal basis; build from vectors
s2=1; \\ all vectors multiplied by sqrt2, compensate by 1/2
ph=[a,a,b,b]~; f1=[1,-1,0,0]~; f2=[0,0,1,-1]~; f0=[b,b,-a,-a]~;
F=matconcat([f1,f2,f0]);
V=(T+I)*(T-I)^(-1);
C=(ph*ph~+F*V*F~)/2;
print("C C^* = 1: ",C*conj(C~)==matid(4), "   C ph = ph: ",C*ph==ph);
D4=matdiagonal([w*X,1/X,w*Y,1/Y]);
P=simplify(X*Y*matdet(1-D4*C));
f=simplify(polcoeff(P,1,Y)^2-4*polcoeff(P,2,Y)*polcoeff(P,0,Y));
print("degree in X of the quartic: ",poldegree(f,X));
D=simplify(matdet(polsylvestermatrix(f,deriv(f,X)))/polcoeff(f,4,X));
v0=valuation(D,w); R=D/w^v0; m=0; while(subst(R,w,1)==0,R=R\(w-1);m++);
print("order at w=0: ",v0,"  order at w=1: ",m,"  remaining degree ",poldegree(R,w));
print("gcd(R,R') degree: ",poldegree(gcd(R,deriv(R,w)),w));
quit
