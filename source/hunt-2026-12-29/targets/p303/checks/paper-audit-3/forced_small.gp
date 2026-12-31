\\ second system (PARI/GP): exact check over Q(i) of the explicit coin with forced double eigenvalues
C = [9+9*I,-9+9*I,12+12*I,-12+12*I; 9+9*I,9-9*I,12+12*I,12-12*I; 16*I,-16+8*I,-12*I,12-6*I; 16+8*I,-16*I,-12-6*I,12*I]/30;
V = [0,-1,0,0; 1,0,0,0; 0,0,0,-1; 0,0,1,0];
print("unitary: ", C*conj(C)~ == matid(4), "   V conj(C) V^-1 = C: ", V*conj(C)*V^-1 == C);
\\ F = X Y det(1 - diag(wX,1/X,wY,1/Y) C)
M = matid(4) - matdiagonal([w*X,1/X,w*Y,1/Y])*C;
F = simplify(X*Y*matdet(M));
a = polcoeff(F,2,Y); b = polcoeff(F,1,Y); c = polcoeff(F,0,Y);
f = b^2-4*a*c;
co(k) = polcoeff(f,k,X);
a4 = co(0); a3 = co(1)/4; a2 = co(2)/6; a1 = co(3)/4; a0 = co(4);
g2 = a0*a4-4*a1*a3+3*a2^2; g3 = a0*a2*a4+2*a1*a2*a3-a2^3-a0*a3^2-a1^2*a4;
D = g2^3-27*g3^2;
print("degree of Disc: ", poldegree(D,w), "   order at w=0: ", valuation(D,w));
D1 = D/w^valuation(D,w);
g = gcd(D1, deriv(D1,w));
print("degree of gcd(D,D'): ", poldegree(g,w));
D2 = D1/polcoeff(D1,poldegree(D1,w),w);
print("is D/lead real: ", D2 == conj(D2));
print("number of zeros on the unit circle (numerical): ", #select(z->abs(abs(z)-1)<1e-20, polroots(D2)));
