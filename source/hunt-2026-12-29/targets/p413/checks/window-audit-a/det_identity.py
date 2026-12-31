# determinants of finite pieces of the chain operator = +- q^{#(p,q)-pairs} * entry of the cocycle product (exact rational arithmetic)
import random
from fractions import Fraction as Fr
import sympy as sp
def rnd(): 
    z=0
    while z==0: z=Fr(random.randint(-30,30),random.randint(1,9))
    return z
def det(M): return sp.Matrix([[sp.Rational(x.numerator,x.denominator) for x in r] for r in M]).det()
random.seed(5)
ok=True
for trial in range(12):
    N=random.randint(2,5); q=rnd()
    dp={n:rnd() for n in range(0,N+2)}; dm={n:q-dp[n] for n in dp}; s={n:rnd() for n in dp}
    # product A(N)...A(1)
    P=[[Fr(1),Fr(0)],[Fr(0),Fr(1)]]
    for n in range(1,N+1):
        p=dp[n]*dm[n]/q; A=[[1+s[n]*p,p],[s[n],Fr(1)]]
        P=[[sum(A[i][k]*P[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    # pieces: left end: (1,0) means J_0=0 -> first site d_1 ; (0,1) means a_1=0 -> first sites p_1,q_1 preceded by J_0 free: sites p_0,q_0 kept, d_1 kept? see below
    # choice of start vector e and end functional: J_N=0 -> last site d_N;  a_{N+1}=0 -> last sites p_N,q_N
    for left in ('J0','a1'):
        for right in ('JN','aN+1'):
            sites=[]
            for n in range(1,N+1):
                if not(left=='a1' and n==1): sites.append(('d',n))
                if not(right=='JN' and n==N): sites+= [('p',n),('q',n)]
            idx={x:i for i,x in enumerate(sites)}
            M=[[Fr(0)]*len(sites) for _ in sites]
            for (t,n),i in idx.items():
                M[i][i]={'d':-s[n],'p':dp[n],'q':dm[n]}[t]
                if t=='d':
                    for y in (('p',n),('q',n),('p',n-1),('q',n-1)):
                        if y in idx: M[i][idx[y]]=Fr(1); M[idx[y]][i]=Fr(1)
            D=det(M)
            j=0 if left=='J0' else 1          # start vector (1,0) if J_0=0, (0,1) if a_1=0
            i=1 if right=='JN' else 0         # J_N = second component, a_{N+1} = first component
            ent=P[i][j]; npq=sum(1 for t,n in sites if t=='p')
            ratio=D/(sp.Rational(ent.numerator,ent.denominator)*sp.Rational(q.numerator,q.denominator)**npq) if ent!=0 else None
            if ratio is None or abs(ratio)!=1: ok=False; print("FAIL",N,left,right,ratio)
print("determinant identity |det| = |q|^{number of (p,q) pairs} * |entry of A_N| for the four pieces:",ok)
