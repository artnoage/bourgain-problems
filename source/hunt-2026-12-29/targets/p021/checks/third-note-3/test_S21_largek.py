# Exact minimal norm of a projection of W = l^inf(leaves) + l^inf(nodes) onto Z(kappa,k)  (Supplement 1, (S2.1)).
# By the averaging in the proof Q commutes with all G_J.  Then Q(1,0) = (1,0)-multiple etc.:
#   Q(h_J,0) = x_J/kappa (kappa h_J, delta_J),  Q(0,delta_J) = y_J (kappa h_J, delta_J),  y_J = 1-x_J,
# and by further averaging over the group (transitive on each level) x_J = x_{|J|}.  Q(1,0) = (1,0).
# Row of a leaf w:  sum over leaves w' of |K(w,w')| + kappa * sum_n |y_n|,
#   K(w,w') = 2^-k [1 + sum_{n<i} x_n 2^n - x_i 2^i ]  if the common prefix has length i<k (2^{k-i-1} such w'),
#   K(w,w)  = 2^-k [1 + sum_{n<k} x_n 2^n].
# Row of a node J:  |x_n|/kappa + |y_n|.
# LP in x_n, exact minimum.
import numpy as np
from scipy.optimize import linprog
import sys
def minnorm(kappa,k):
    # variables: x_0..x_{k-1}, a_0..a_k (abs of leaf-kernel blocks), b_n (|x_n|), c_n (|y_n|), t
    nx=k; na=k+1; nb=k; nc=k; N=nx+na+nb+nc+1
    X=lambda n:n; A=lambda i:nx+i; B=lambda n:nx+na+n; Cc=lambda n:nx+na+nb+n; T=N-1
    Aub=[];bub=[]
    def add(row,b): Aub.append(row); bub.append(b)
    # block i<k: 2^{k-i-1} * 2^-k * | 1 + sum_{n<i} x_n 2^n - x_i 2^i | = | 2^{-i-1} + sum_{n<i} x_n 2^{n-i-1} - x_i/2 |
    for i in range(k+1):
        r=np.zeros(N)
        if i<k:
            c0=2.0**(-i-1)
            for n in range(i): r[X(n)]=2.0**(n-i-1)
            r[X(i)]=-0.5
        else:
            c0=2.0**(-k)
            for n in range(k): r[X(n)]=2.0**(n-k)
        r1=r.copy(); r1[A(i)]=-1; add(r1,-c0)
        r2=-r; r2[A(i)]=-1; add(r2,c0)
    for n in range(k):
        r=np.zeros(N); r[X(n)]=1; r[B(n)]=-1; add(r,0)
        r=np.zeros(N); r[X(n)]=-1; r[B(n)]=-1; add(r,0)
        r=np.zeros(N); r[X(n)]=-1; r[Cc(n)]=-1; add(r,-1)
        r=np.zeros(N); r[X(n)]=1; r[Cc(n)]=-1; add(r,1)
        r=np.zeros(N); r[B(n)]=1/kappa; r[Cc(n)]=1; r[T]=-1; add(r,0)
    r=np.zeros(N)
    for i in range(k+1): r[A(i)]=1
    for n in range(k): r[Cc(n)]=kappa
    r[T]=-1; add(r,0)
    c=np.zeros(N); c[T]=1
    bounds=[(None,None)]*nx+[(0,None)]*(N-nx)
    s=linprog(c,A_ub=np.array(Aub),b_ub=np.array(bub),bounds=bounds,method='highs')
    return s.fun, s.x[:k]
print('kappa      k   exact minimum   bound k*kappa/(1+k*kappa^2)   kappa^-1/2')
for q in (4,6,9,12,16,20,25,30):
    kappa=1.0/q; k=int(np.ceil(kappa**-1.5-1e-9))
    v,x=minnorm(kappa,k)
    print('1/%-3d  %5d   %.4f          %.4f                        %.3f    x_0..: %s'%(q,k,v,k*kappa/(1+k*kappa**2),kappa**-0.5,np.round(x[[0,k//2,k-1]],4)))
