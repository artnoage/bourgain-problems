# Preliminary step (7.3) for small N, exact: freezing the mass (2.1), F_{-1}, order-6 part of the new Hamiltonian.
# Test: for f(y)=y (integrable) the coefficient of every resonant u^(k), |k|=6, k.n^2=0, must vanish after the step.
import itertools, random
from fractions import Fraction as F
from collections import defaultdict
from math import factorial
from series import Frame, product, bracket
import sys
def integral_series(modes,r):
    # (1/2pi) int |u|^{2r} as {(k,m):coef}
    L=len(modes); R=defaultdict(F)
    comps=[a for a in itertools.product(range(r+1),repeat=L) if sum(a)==r]
    bym=defaultdict(list)
    for a in comps: bym[sum(x*n for x,n in zip(a,modes))].append(a)
    for mom,lst in bym.items():
        for a in lst:
            for b in lst:
                fa=1
                for x in a+b: fa*=factorial(x)
                k=tuple(x-y for x,y in zip(a,b)); m=tuple(min(x,y) for x,y in zip(a,b))
                R[(k,m)]+=F(factorial(r)**2,fa)
    return dict(R)
def elem_in_power(t,s):
    # e_t from power sums s[1..t] (each a series dict); Newton: t e_t = sum_{j=1}^t (-1)^{j-1} e_{t-j} s_j
    raise NotImplementedError
def freeze(modes,P,kappa):
    # replace sum over S of prod_{n in S} I_n by Newton polynomials with s_1=kappa-sum_W I_n
    L=len(modes); fr=Frame(modes,set(),{}, {}, {})
    zero=(0,)*L
    groups=defaultdict(lambda: defaultdict(set)); coef={}
    for (k,m),c in P.items():
        S=tuple(j for j in range(L) if k[j]==0 and m[j]==1)
        m0=tuple(0 if j in S else m[j] for j in range(L))
        key=(k,m0,len(S))
        groups[key]['S'].add(S)
        coef.setdefault(key,c)
        assert coef[key]==c, 'coefficient depends on S'
    R=defaultdict(F)
    from math import comb
    for (k,m0,t),d in groups.items():
        W=[j for j in range(L) if k[j]!=0 or m0[j]!=0]
        assert len(d['S'])==comb(L-len(W),t), 'S does not run through all subsets'
        def psum(j):
            X=defaultdict(F)
            if j==1:
                X[(zero,zero)]+=kappa
                for w in W: X[(zero,tuple(1 if i==w else 0 for i in range(L)))]-=1
            else:
                for i0 in range(L):
                    if i0 in W: continue
                    X[(zero,tuple(j if i==i0 else 0 for i in range(L)))]+=1
            return {a:b for a,b in X.items() if b!=0}
        e=[{(zero,zero):F(1)}]
        for q in range(1,t+1):
            A=defaultdict(F)
            for j in range(1,q+1):
                for a,c in product(fr,e[q-j],psum(j)).items(): A[a]+=c*F((-1)**(j-1),q)
            e.append({a:b for a,b in A.items() if b!=0})
        for a,c in product(fr,{(k,m0):coef[(k,m0,t)]},e[t]).items(): R[a]+=c
    return {a:b for a,b in R.items() if b!=0}
def ev(P,u):
    s=0
    for (k,m),c in P.items():
        t=complex(c)
        for j in range(len(u)):
            t*=abs(u[j])**(2*m[j])*(u[j]**k[j] if k[j]>=0 else u[j].conjugate()**(-k[j]))
        s+=t
    return s
def run(N,coefs):
    # f(y)=sum coefs[p] y^p ; potential int_0^y f = sum coefs[p] y^{p+1}/(p+1)
    modes=list(range(-N,N+1)); L=len(modes); fr=Frame(modes,set(),{}, {}, {})
    random.seed(5)
    u=[complex(random.uniform(-.3,.3),random.uniform(-.3,.3)) for _ in modes]
    M=sum(abs(z)**2 for z in u)
    kap=F(M).limit_denominator(10**14)
    tot=defaultdict(F); full=0
    for p,c in coefs.items():
        S=integral_series(modes,p+1)
        full+=float(c)/(p+1)*ev(S,u)
        for a,b in freeze(modes,S,kap).items(): tot[a]+=c*b/(p+1)
    print('N=',N,'f=',coefs,' identity H=H^kappa on M=kappa: error',abs(ev(tot,u)-full))
    bad=[a for a in tot if any(a[0][j]==0 and a[1][j]==1 for j in range(L)) and tot[a]!=0]
    print('  monomials with (k_n,m_n)=(0,1):',len(bad), ' degrees:',sorted({sum(map(abs,a[0]))+2*sum(a[1]) for a in tot}))
    zero=(0,)*L
    # use kappa -> 0 part for the clean test of the cubic case (b_kappa=b)
    deg=lambda a: sum(map(abs,a[0]))+2*sum(a[1])
    P4={a:c for a,c in tot.items() if deg(a)==4}
    P6={a:c for a,c in tot.items() if deg(a)==6}
    k0=[ (a,c) for a,c in P4.items() if a[0]==zero]
    print('  quartic k=0 part:',[(a[1],float(c)) for a,c in k0][:3],'...')
    Q={a:c for a,c in P4.items() if a[0]!=zero}; I2={a:c for a,c in P4.items() if a[0]==zero}
    kn2=lambda k: sum(x*n*n for x,n in zip(k,modes))
    assert all(abs(kn2(a[0]))>=2 for a in Q)
    # F = i * G with G real coefficients q_k/(k.n^2); {A,F} = i{A,G}; bracket() returns {A,G}/i, so {A,F} = i*i*bracket = -bracket
    G={a:c/kn2(a[0]) for a,c in Q.items()}
    h={(zero,tuple(1 if i==j else 0 for i in range(L))):F(modes[j]**2) for j in range(L)}
    hb=bracket(fr,h,G)
    chk={a:-c for a,c in hb.items()}
    assert all(chk.get(a,0)==-Q[a] for a in Q) and len(chk)==len(Q); print('  {h,F}=-Q verified exactly')
    R6=defaultdict(F)
    for a,c in bracket(fr,I2,G).items(): R6[a]-=c
    for a,c in bracket(fr,Q,G).items(): R6[a]-=c/2
    for a,c in P6.items(): R6[a]+=c
    R6={a:c for a,c in R6.items() if c!=0}
    res=[(a,c) for a,c in R6.items() if a[0]!=zero and kn2(a[0])==0]
    allres=[k for k in itertools.product(range(-3,4),repeat=L) if sum(map(abs,k))==6 and sum(k)==0 and sum(x*n for x,n in zip(k,modes))==0 and kn2(k)==0]
    print('  resonant k with |k|=6:',len(allres),' resonant terms left at order 6:',[(a,float(c)) for a,c in res][:4])
    Z={a:c for a,c in R6.items() if a[0]==zero}
    lin=[(a[1],float(c)) for a,c in Z.items() if any(x==1 for x in a[1])]
    print('  k=0 part at order 6: ',len(Z),'terms, of which with a factor I_n^1:',len(lin))
    # decay of the mixed derivatives: coefficient*max(<l>,<n>)
    return modes,R6
if __name__=="__main__":
  for N in (1,2,3): run(N,{1:F(1)})
  run(2,{1:F(1),2:F(1)}); run(3,{1:F(1),2:F(1)})
