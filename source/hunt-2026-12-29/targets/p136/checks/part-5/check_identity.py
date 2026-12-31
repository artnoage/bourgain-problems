# Lemma 27.1: exact test.  Points n_c = T(u w^c), m_k = T(w^k), w = exp(2 pi i/3), u a unit of Q(w)
# (every configuration of the lemma over Q is of this form after centring, up to the numbering).
# T: Q(w) -> Q^d is Q-linear, b a random symmetric (also indefinite) bilinear form.  All numbers are exact rationals.
from fractions import Fraction as Fr
import random
def mul(x,y):  # (a+b w)(c+d w), w^2 = -1-w
    a,b=x; c,d=y; return (a*c-b*d, a*d+b*c-b*d)
def conj(x):   # conj(w) = w^2 = -1-w
    a,b=x; return (a-b,-b)
def inv(x):
    a,b=x; N=a*a-a*b+b*b; c=conj(x); return (c[0]/N,c[1]/N)
random.seed(5)
w=[(Fr(1),Fr(0)),(Fr(0),Fr(1)),(Fr(-1),Fr(-1))]
count=0; partial=0; reflections=0
for d in (1,2,3,4):
    for trial in range(300):
        z=(Fr(random.randint(-6,6)),Fr(random.randint(-6,6)))
        if z==(0,0): continue
        u=mul(z,inv(conj(z)))                      # |u| = 1
        T=[(Fr(random.randint(-9,9),random.randint(1,4)),Fr(random.randint(-9,9),random.randint(1,4))) for _ in range(d)]
        h=[Fr(random.randint(-5,5)) for _ in range(d)]
        ap=lambda x:[T[a][0]*x[0]+T[a][1]*x[1]+h[a] for a in range(d)]
        refl=random.random()<0.5
        n=[ap(mul(u,conj(w[c]) if refl else w[c])) for c in range(3)]
        m=[ap(w[k]) for k in range(3)]
        for a in range(d):
            assert sum(x[a] for x in n)==sum(x[a] for x in m)
            for b in range(d): assert sum(x[a]*x[b] for x in n)==sum(x[a]*x[b] for x in m)
        B=[[Fr(0)]*d for _ in range(d)]
        for i in range(d):
            for j in range(i+1): B[i][j]=B[j][i]=Fr(random.randint(-7,7),random.randint(1,5))
        form=lambda x,y:sum(B[i][j]*x[i]*y[j] for i in range(d) for j in range(d))
        sub=lambda x,y:[s-t for s,t in zip(x,y)]
        D={}
        for c in range(3):
            i,j=[e for e in range(3) if e!=c]
            for k in range(3): D[c,k]=form(sub(n[i],m[k]),sub(n[j],m[k]))
        if any(v==0 for v in D.values()): continue
        assert sum(1/v for v in D.values())==0
        cs=(lambda c:(-c)%3) if refl else (lambda c:c)
        for r in range(3): assert sum(1/D[cs(c),(r-c)%3] for c in range(3))==0; partial+=1
        count+=1; reflections+=refl
print('sum of the nine reciprocals = 0 in',count,'exact examples (d = 1,2,3,4),',reflections,'of them with a reflection; partial sums (c+k fixed) = 0 in',partial,'cases')
