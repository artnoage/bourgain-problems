"""PART OF THE PROOF (Section 4.5 of the note: p /= 0 and c /= 0). Needs python-flint (tested with 0.9.0).
Ball arithmetic (Arb via python-flint) for the constants S_ij. P = sigma + eps t - 4 t^3 - t^4, y = 1+t, J_j = int y^j (P+i0)^(-1/2) dy.
J_j = sigma^(-1/6) sum a[n,k] sigma^(n/6) (eps sigma^(-2/3))^k, coefficients = finite sums of Gamma values. S_ij = coefficient of eps^3/|sigma| in conj(g_i)g_j, sum over sigma>0 and sigma<0."""
from flint import acb, arb, fmpq, ctx
from math import comb, factorial
ctx.prec=256
NN=8; KK=3; I=acb(0,1); pi=arb.pi()
q_=lambda a,b=1: fmpq(a,b)
G=lambda x: acb(arb(x)).gamma(); RG=lambda x: acb(arb(x)).rgamma(); PSI=lambda x: acb(arb(x)).digamma()
E=lambda x: acb(arb(x)).exp_pi_i()          # exp(i pi x)
P4=lambda x: acb((arb(4).log()*arb(x)).exp())
def binh(n):                                   # binom(-1/2,n)
    r=fmpq(1)
    for i in range(n): r=r*(fmpq(-1,2)-i)/(i+1)
    return r
B=lambda a,b: G(a)*G(b)*RG(a+b)
def c(p,q):
    a=q_(p+1,3); return ((-1)**p*B(a,q-a)+B(a,1-q)+E(-q)*B(q-a,1-q))/3*P4(-a)
def add1(d,k,v): d[k]=d.get(k,acb(0))+v
def sing(j):
    d={}
    for i in range(j+1):
        for q in range(NN+KK+2):
            for k in range(min(q,KK)+1):
                m=q-k; p=i+k+4*m; e=q_(p+1,3)-q_(1,2)-q; n=6*(e+q_(2*k,3))+1; assert n.q==1; n=int(n.p)
                if n<=NN: add1(d,(n,k),acb(arb(binh(q)*comb(j,i)*comb(q,k)*(-1)**m))*c(p,q_(1,2)+q))
    return d
def K(i,q):
    s=(-1)**i; x=i+1-3*q; four=4*q; assert four.q==1; four=int(four.p); w=P4(i-four+1)
    A=s*w*G(x)*G(1-q)*RG(q_(i-four+2)); n=i+1-four
    if n<0: CD=E(-q)*w*G(q_(-n))*(G(x)*RG(q)+s*G(1-q)*RG(1-x))
    else:                                       # pole of Gamma(-n-e) times zero of the bracket
        CD=E(-q)*w*acb(-(-1)**n)/factorial(n)*(G(x)*PSI(x)*RG(q)+s*G(1-q)*PSI(1-x)*RG(1-x))
    return A+CD
def reg(j,k,m):
    q=q_(1,2)+k+m; return acb(arb(binh(k+m)*comb(k+m,k)))*sum((comb(j,i)*K(i+k,q) for i in range(j+1)),acb(0))
def J(j):
    d=sing(j)
    for k in range(KK+1):
        for m in range(3):
            n=6*m+4*k+1
            if n<=NN: add1(d,(n,k),reg(j,k,m))
    return d
def mul(x,y):
    r={}
    for (a,b),u in x.items():
        for (e,f),v in y.items():
            if a+e<=NN and b+f<=KK: add1(r,(a+e,b+f),u*v)
    return r
def inv(x):
    x0=x[(0,0)]; h={k:-u/x0 for k,u in x.items() if k!=(0,0)}; r={(0,0):acb(1)}; p=r
    for _ in range(NN+KK+1): p=mul(p,h); r={k:r.get(k,acb(0))+p.get(k,acb(0)) for k in set(r)|set(p)}
    return {k:u/x0 for k,u in r.items()}
def add(x,y,s): return {k:x.get(k,acb(0))+s*y.get(k,acb(0)) for k in set(x)|set(y)}
sh=lambda d,n: {(a+n,b):u for (a,b),u in d.items()}
def coef(x,y,k):
    t=acb(0)
    for (a,b),u in x.items():
        for (e,f),v in y.items():
            if b+f==k and a+e==4*k-6:
                for sg in (0,1): t+=(u*E(sg*(q_(a,6)-q_(2*b,3)))).conjugate()*v*E(sg*(q_(e,6)-q_(2*f,3)))
    return t
if __name__=="__main__":
    JJ=[J(j) for j in range(4)]; g0=inv(JJ[0]); g1=mul(JJ[1],g0); r=mul(JJ[2],g0)
    F={'0':sh(g0,1),'1':g1,'2':sh(add(JJ[2],mul(JJ[1],g1),-1),-1),'3':sh(add(JJ[3],mul(JJ[1],r),-1),-1),'r':r}
    for k in (0,1,2):
        print("order",k,"all contain 0:",all(coef(F[i],F[j],k).contains(0) for i in F for j in F),"max radius",max(float(coef(F[i],F[j],k).abs_upper()) for i in F for j in F))
    S={(i,j):coef(F[i],F[j],3) for i in F for j in F}
    for (i,j),v in S.items():
        if i<=j: print("S"+i+j,v.str(20))
    p=S['0','2']; ka=S['0','3']/p; print("S12/p+pi",(S['1','2']/p+pi).str(5),"kappa",ka.str(20),"S13/S12-kappa",(S['1','3']/S['1','2']-ka).str(5))
    print("c",(S['3','3']-2*ka*S['2','3']+ka**2*S['2','2']).str(20))
    print("a00 of J0",JJ[0][(0,0)].str(15), "remaining lowest coefficients of J_j:",[JJ[j].get((-1,k),acb(0)).str(5) for j in range(4) for k in range(3)])
