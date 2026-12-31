from sympy import symbols, simplify, together
q1,q2,q3,p1,p2=symbols('q1 q2 q3 p1 p2')
R=lambda p:(q1-q3)*(q2-p)/((q2-q3)*(q1-p))
C=(q1-q2)*(p1-p2)/((q2-p1)*(p2-q1))
print('C=(R1-R2)/R1 :', simplify(together((R(p1)-R(p2))/R(p1)-C))==0)
prod=(q1-q2)/((q1-p1)*(q2-p1))*(p1-p2)/((p1-q1)*(p2-q1))*(q1-p1)**2
print('product of the three brackets = -C :', simplify(together(prod+C))==0)
