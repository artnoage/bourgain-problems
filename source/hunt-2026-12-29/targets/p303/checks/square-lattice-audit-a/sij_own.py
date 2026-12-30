"""Own rigorous computation (Arb balls) of S_ij = coefficient of eps^3 |sigma|^{-1}, summed over both sides, in conj(g_i) g_j.
Difference to the author's program: the regular part of the J_j is not computed from Beta sums but taken from the monodromy argument
(J_0, J_2, J_1+pi are odd under three turns, so their regular part vanishes); formula S(f,g)=sum_al conj(f_al) g_{-1-al} (1-exp(-2 pi i al)).
T_j = int t^j P^{-1/2} dt, P = sigma+eps t-4t^3-t^4, expanded in eps and in t^4."""
from flint import acb, arb, fmpq, ctx
ctx.prec=300
Q=fmpq
def gam(x): return acb(arb(x)).gamma()
def beta(a,b): return gam(a)*gam(b)*acb(arb(a+b)).rgamma()
def ephi(x): return acb(arb(x)).exp_pi_i()
def poch_binom(n):               # binom(-1/2,n)
    r=Q(1)
    for i in range(n): r=r*(Q(-1,2)-i)/(i+1)
    return r
def binom(n,k):
    r=Q(1)
    for i in range(k): r=r*(n-i)/(i+1)
    return r
def cusp(p,q):
    """f.p. int_R t^p (1-4t^3+i0)^{-q} dt; substitution 4|t|^3 = x on the three pieces t<0, 0<t<t0, t>t0"""
    a=Q(p+1,3); four=(acb(4).log()*acb(arb(-a))).exp()
    left=beta(a,q-a)*(-1)**p; mid=beta(a,1-q); right=ephi(-q)*beta(q-a,1-q)
    return (left+mid+right)*four/3
W=14                             # weight bound: keep terms sigma^{al} eps^k with 6 al+4k <= W
def T(j):
    """dict {(al,k): coefficient of sigma^al eps^k}, singular part"""
    d={}
    for k in range(0,5):
        for m in range(0,8):
            n=k+m; q=Q(1,2)+n; p=j+k+4*m; al=Q(p+1,3)-q
            if 6*al+4*k>W: continue
            c=acb(arb(poch_binom(n)*binom(n,k)*(-1)**m))*cusp(p,q)
            d[(al,k)]=d.get((al,k),acb(0))+c
    return d
KMAX=3
def mul(A,B):
    R={}
    for (a,k),u in A.items():
        for (b,l),v in B.items():
            if k+l<=KMAX and 6*(a+b)+4*(k+l)<=W: R[(a+b,k+l)]=R.get((a+b,k+l),acb(0))+u*v
    return R
def lin(*t):
    R={}
    for s,A in t:
        for q,v in A.items(): R[q]=R.get(q,acb(0))+s*v
    return R
def inv(A):
    a0=A[(Q(-1,6),0)]; X={(a+Q(1,6),k):v/a0 for (a,k),v in A.items() if (a,k)!=(Q(-1,6),0)}
    one={(Q(0),0):acb(1)}; R=dict(one); P=dict(one)
    for _ in range(16):          # every term of X has weight >=1... (weights 6al+4k: X has weights >=2)
        P=mul(P,{q:-v for q,v in X.items()}); R=lin((1,R),(1,P))
    return {(a+Q(1,6),k):v/a0 for (a,k),v in R.items()}
def S(f,g,k):
    t=acb(0)
    for (a,k1),u in f.items():
        v=g.get((-1-a,k-k1))
        if v is not None: t+=u.conjugate()*v*(1-ephi(-2*a))
    return t
if __name__=="__main__":
    T0,T1,T2=T(0),T(1),T(2); pi=arb.pi(); one={(Q(0),0):acb(1)}
    # J_1' = J_1+pi (odd part), J_1 = T0+T1' - pi
    J0=T0; J1p=lin((1,T0),(1,T1)); J1=lin((1,J1p),(-pi,one)); J2=lin((1,T0),(2,T1),(1,T2))
    eps={(Q(0),1):acb(1)}; J3=lin((3,J1),(-2,J0),(acb(1)/4,mul(eps,J0)))       # J_3=(u/2)J_1+(v/4)J_0, u=6, v=-8+eps
    g0=inv(J0); g1=mul(J1,g0); r=mul(J2,g0); g2=lin((1,J2),(-1,mul(J1,g1))); g3=lin((1,J3),(-1,mul(J1,r)))
    F={'0':g0,'1':g1,'2':g2,'3':g3,'r':r}
    for k in (1,2): print("order",k,"max |S|:",max(float(S(F[i],F[j],k).abs_upper()) for i in F for j in F))
    SS={i+j:S(F[i],F[j],3) for i in F for j in F}
    for q in ('00','01','02','03','0r','11','12','13','1r','22','23','2r','33','3r','rr'): print("S"+q,SS[q].str(25))
    p=SS['02']; ka=SS['03']/p; print("S12+pi p",(SS['12']+pi*p).str(5)," S13+pi S03",(SS['13']+pi*SS['03']).str(5)); print("kappa",ka.str(25))
    c=SS['33']-2*ka*SS['23']+ka*ka*SS['22']; print("c",c.str(25))
    q=SS['22']+2*pi**2*p; print("q=S22+2pi^2 p",q.str(25),"; S33-4q",(SS['33']-4*q).str(5),"; S23-(2q-pi^2 kappa p)",(SS['23']-2*q+pi**2*ka*p).str(5),"; c-(2-kappa)^2 q",(c-(2-ka)**2*q).str(5))
