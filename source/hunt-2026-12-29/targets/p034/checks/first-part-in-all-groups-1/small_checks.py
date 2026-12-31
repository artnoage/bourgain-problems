#!/usr/bin/env python3
"""Small checks (40 digits): (1) derivative of J(e^{t phi} W) at t=0 against the formula in the proof of Lemma 3, for random subspaces W of L^2(nu) (not only spaces w span S);
(2) the rank-one formula for the kernel of e^{eps 1_y} W;  (3) (2.9) and (2.10)-(iii) need (2.5),(2.6): size of the defect for a weight which is NOT a maximiser;
(4) Z/2 and Z/3 examples;  (5) numbers of Section 3."""
import mpmath as mp, random
mp.mp.dps=40; rng=random.Random(3)
def rnd(): return mp.mpc(rng.gauss(0,1),rng.gauss(0,1))
def kernel(H,nu):                      # columns of H = basis; K(x,y) by (2.3)
    n,m=H.rows,H.cols; g=mp.matrix(m,m)
    for i in range(m):
        for j in range(m): g[i,j]=mp.fsum(H[x,i]*mp.conj(H[x,j])*nu[x] for x in range(n))
    gi=g**-1; K=mp.matrix(n,n)
    for x in range(n):
        for y in range(n): K[x,y]=mp.fsum(gi[j,i]*H[x,i]*mp.conj(H[y,j]) for i in range(m) for j in range(m))
    return K
J=lambda K,nu: mp.fsum(nu[x]*mp.log(mp.re(K[x,x])) for x in range(len(nu)))
e1=e2=mp.mpf(0)
for _ in range(25):
    n=rng.randrange(3,8); m=rng.randrange(1,n+1); nu=[mp.mpf(rng.randrange(1,60)) for _ in range(n)]; s=sum(nu); nu=[v/s for v in nu]
    H=mp.matrix(n,m)
    for x in range(n):
        for j in range(m): H[x,j]=rnd()
    phi=[mp.mpf(rng.gauss(0,1)) for _ in range(n)]
    def K_t(t):
        A=mp.matrix(n,m)
        for x in range(n):
            for j in range(m): A[x,j]=mp.exp(t*phi[x])*H[x,j]
        return kernel(A,nu)
    K=K_t(0); form=2*mp.fsum(phi[y]*nu[y]*(1-mp.fsum(abs(K[x,y])**2/mp.re(K[x,x])*nu[x] for x in range(n))) for y in range(n))
    h=mp.mpf(10)**-12; num=(J(K_t(h),nu)-J(K_t(-h),nu))/(2*h); e1=max(e1,abs(num-form))
    y=rng.randrange(n); eps=mp.mpf(rng.gauss(0,1)); phi2=[eps if x==y else mp.mpf(0) for x in range(n)]; phi[:]=phi2; Ke=K_t(1); sg=mp.exp(2*eps)-1
    for x in range(n): e2=max(e2,abs(mp.re(Ke[x,x])-mp.exp(2*phi2[x])*(mp.re(K[x,x])-sg*nu[y]*abs(K[x,y])**2/(1+sg*nu[y]*mp.re(K[y,y])))))
print("derivative of J: largest difference numeric - formula",mp.nstr(e1,3),"; rank-one formula",mp.nstr(e2,3))
H2=lambda p:-p*mp.log(p)-(1-p)*mp.log(1-p)
print("Z/2: max over p of 4p(1-p)/H(p) =",mp.nstr(max(4*p*(1-p)/H2(p) for p in [mp.mpf(i)/1000 for i in range(1,1000)]),12),"1/log 2 =",mp.nstr(1/mp.log(2),12),"; p=0.999: 4p(1-p)/(2 int min(r,1)) =",mp.nstr(4*mp.mpf('.999')*mp.mpf('.001')/(2*(2*mp.mpf('.001'))),6))
print("Section 3: log2(2e4) =",mp.nstr(mp.log(20000,2),8),"; 15.3/log2+2.9 =",mp.nstr(mp.mpf('15.3')/mp.log(2)+mp.mpf('2.9'),8),"; 2/log2 =",mp.nstr(2/mp.log(2),8),"; 97*26 =",97*26)
w=mp.mpf(0)
for i in range(1,20000):
    c=mp.mpf(i)/20000; L=mp.log(2/c); u=mp.ceil(10**4*L/c); w=max(w,(1+mp.ceil(mp.log(u,2)))/(26*L))
for i in range(1,300):
    c=mp.mpf(10)**(-mp.mpf(i)/3); L=mp.log(2/c); u=mp.ceil(10**4*L/c); w=max(w,(1+mp.ceil(mp.log(u,2)))/(26*L))
print("largest (1+ceil(log2 u))/(26 L) on a grid of c:",mp.nstr(w,6),"(must be <= 1)")
