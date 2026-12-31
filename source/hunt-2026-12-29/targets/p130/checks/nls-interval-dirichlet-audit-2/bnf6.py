# Exact Birkhoff normal form of degree 6 of the Dirichlet problem, directly in the variables q_j.
# H = sum j^2 |q_j|^2 + sum_p f_p/(p+1) * mean |u|^{2p+2},  u = sqrt2 sum q_j sin(jx).
# Independent of the text: no variables u_n, no conservation of momentum is used, only sine integrals.
import sys, itertools
from fractions import Fraction as Fr
from collections import defaultdict
from functools import lru_cache
J=[int(x) for x in sys.argv[1].split(',')]; f1=Fr(sys.argv[2]); f2=Fr(sys.argv[3])
@lru_cache(None)
def S(js):            # mean over (0,2pi) of prod sin(j x)
    cnt={0:1}
    for j in js:
        new=defaultdict(int)
        for s,c in cnt.items(): new[s+j]+=c; new[s-j]-=c
        cnt=new
    n=len(js); assert n%2==0
    return Fr(cnt.get(0,0), 2**n)*(-1)**(n//2)
nmax=3*max(J)
# quartic: Q = f1/2 * 4 * sum S(a,b,c,d) q_a q_b qbar_c qbar_d (ordered)
def key(p,m): return (tuple(sorted(p)),tuple(sorted(m)))
# derivatives of Q and F' (F = -i F', F' = sum over non-resonant monomials Q_lambda / D ), restricted to external modes in J
dQp=[defaultdict(Fr) for _ in range(nmax+1)]  # d/d qbar_n Q : q_a q_b qbar_c
dQm=[defaultdict(Fr) for _ in range(nmax+1)]  # d/d q_n Q    : q_a qbar_c qbar_d
dFp=[defaultdict(Fr) for _ in range(nmax+1)]
dFm=[defaultdict(Fr) for _ in range(nmax+1)]
for a,b,c in itertools.product(J,repeat=3):
    for n in range(1,nmax+1):
        s=S(tuple(sorted((a,b,c,n))))
        if s==0: continue
        co=2*(f1/2)*4*s
        # monomial q_a q_b qbar_c qbar_n ; two positions for n
        dQp[n][key((a,b),(c,))]+=co
        dQm[n][key((c,),(a,b))]+=co
        D=n*n+c*c-a*a-b*b     # sum j^2 kappa_j, kappa = #bar - #unbarred
        if D!=0:
            dFp[n][key((a,b),(c,))]+=co/D
            dFm[n][key((c,),(a,b))]+=co/(-D)
        else: assert sorted((a,b))==sorted((c,n)), "non trivial quartic resonance"
def mul(A,B,out,fac):
    for (p,m),x in A.items():
        for (p2,m2),y in B.items():
            k=key(p+p2,m+m2)
            if k[0]==k[1]: out[k[0]]+=fac*x*y     # keep only functions of the actions
res=defaultdict(Fr)
# Q_nonres and Q_res: 1/2{Q_nr,F} + {Q_res,F}; {Q_res,F} has no action terms (checked)
dQnrp=[defaultdict(Fr) for _ in range(nmax+1)]; dQnrm=[defaultdict(Fr) for _ in range(nmax+1)]
dQrp=[defaultdict(Fr) for _ in range(nmax+1)]; dQrm=[defaultdict(Fr) for _ in range(nmax+1)]
for n in range(1,nmax+1):
    for k,x in dQp[n].items():
        r= sorted(k[0])==sorted(k[1]+(n,))
        (dQrp if r else dQnrp)[n][k]+=x
    for k,x in dQm[n].items():
        r= sorted(k[0]+(n,))==sorted(k[1])
        (dQrm if r else dQnrm)[n][k]+=x
chk=defaultdict(Fr)
for n in range(1,nmax+1):
    # {G,F} = -i sum (dG/dq dF/dqbar - dG/dqbar dF/dq), F=-iF'  => {G,F} = - sum( ... with F')
    mul(dQnrm[n],dFp[n],res,Fr(-1,2)); mul(dQnrp[n],dFm[n],res,Fr(1,2))
    mul(dQrm[n],dFp[n],chk,Fr(-1)); mul(dQrp[n],dFm[n],chk,Fr(1))
assert all(v==0 for v in chk.values())
# sextic part of P
if f2!=0:
    for t in itertools.combinations_with_replacement(J,3):
        mult=1
        # number of ordered (a,b,c) with multiset t, squared
        nord=len(set(itertools.permutations(t)))
        res[t]+=f2/3*8*S(tuple(sorted(t+t)))*nord*nord
# prediction of the text: e0 + beta-terms + Z + b6 + terms with k != 0, kappa = 0 (mirrored pairs)
b=f1; pred=defaultdict(Fr)
def m3(t):   # coefficient of I_t in m^3
    return len(set(itertools.permutations(t)))
for t in itertools.combinations_with_replacement(J,3):
    v=Fr(0); a,bb,c=t
    v+=2*f2*m3(t)
    # m * sum I^2 : coefficient of I_t
    cnt=0
    for i in range(3):
        rest=[t[x] for x in range(3) if x!=i]
    distinct=set(t)
    for l in distinct:
        r=list(t)
        if r.count(l)>=2:
            cnt+=1
    v+=-Fr(3,2)*f2*cnt
    if len(distinct)==1:
        v+=Fr(1,3)*f2; v+=-b*b/32/Fr(a*a)
    elif len(distinct)==2:
        l=[x for x in distinct if t.count(x)==2][0]; j=[x for x in distinct if t.count(x)==1][0]
        v+=-b*b/8*(Fr(1,(j-l)**2)+Fr(1,(j+l)**2))
    pred[t]=v
bad=[];mir=[]
for t in sorted(set(res)|set(pred)):
    d=res[t]-pred[t]
    if d!=0:
        a,bb,c=t
        if a+bb==c: mir.append((t,d))
        else: bad.append((t,res[t],pred[t]))
print("J=",J,"f1=",f1,"f2=",f2,": action monomials:",len(pred)," deviations not of the form a+b=c:",bad)
print("  monomials I_a I_b I_c with a+b=c (mirrored pairs, k!=0, kappa=0), difference:",[(t,str(d)) for t,d in mir])
