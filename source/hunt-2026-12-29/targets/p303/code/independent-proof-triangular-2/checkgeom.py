# (4.1), (4.2) and Lemma 5.1(c); P stands for x and q for y of the text
import sympy as sp
P0,P1,q0,q1=sp.symbols('P0 P1 q0 q1')
P=[P0,P1,-P0-P1]; q=[q0,q1,-q0-q1]   # q=Q'
B=sp.Matrix(3,3,lambda i,j: sp.Rational(1,3)+P[(-i-j)%3]+q[(j-i)%3])
print('row/col sums',[sp.simplify(sum(B[i,j] for j in range(3))) for i in range(3)],[sp.simplify(sum(B[i,j] for i in range(3))) for j in range(3)])
x=(P[0]**2+P[1]**2+P[2]**2)/2; y=(q[0]**2+q[1]**2+q[2]**2)/2
f=sp.Rational(1,27)-sp.Rational(2,3)*(x+y)+4*(P[0]*P[1]*P[2]+q[0]*q[1]*q[2])-(x-y)**2
for a,b in ((0,1),(0,2),(1,2)):
    L=[B[a,j]*B[b,j] for j in range(3)]
    print(sp.expand(4*L[0]*L[1]-(L[2]-L[0]-L[1])**2-f))
    L=[B[j,a]*B[j,b] for j in range(3)]
    print(sp.expand(4*L[0]*L[1]-(L[2]-L[0]-L[1])**2-f))
# coordinates of B back
S=B[0,0]+B[1,1]+B[2,2]
print('P back',[sp.simplify(B[j,j]-S/3-P[j]) for j in range(3)])
print('Q back',sp.simplify((S-1)/3-q[0]),sp.simplify((B[0,1]+B[1,2]+B[2,0]-1)/3-q[1]),sp.simplify((B[0,2]+B[1,0]+B[2,1]-1)/3-q[2]))
eta=B[0,1]-B[1,0]
print('eta',sp.simplify(eta-(B[1,2]-B[2,1])),sp.simplify(eta-(B[2,0]-B[0,2])),sp.simplify(eta-(q[1]-q[2])))
# 8 pi3 cos delta relation : 64 B00B11B22 - (eta^2-(1-S)^2+4e2)^2 = 16 f
e2=B[0,0]*B[1,1]+B[0,0]*B[2,2]+B[1,1]*B[2,2]
print('64.. -16 f :',sp.expand(64*B[0,0]*B[1,1]*B[2,2]-(eta**2-(1-S)**2+4*e2)**2-16*f))
