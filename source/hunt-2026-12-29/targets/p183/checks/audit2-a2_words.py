"""Audit: Lemma 3.2 and Proposition 3.3 tested as stated, for very small s (mpmath, thousands of digits).
For given tau, s and d we choose k, n exactly as in the proof and compare the word with exp(dX), exp(dY)."""
from mpmath import mp, mpf, matrix, log, ceil, eye, sqrt, power, floor, exp
import functools, sys
mp.dps = 60

def mul(P,Q): return (P[0]*Q[0]+P[1]*Q[2], P[0]*Q[1]+P[1]*Q[3], P[2]*Q[0]+P[3]*Q[2], P[2]*Q[1]+P[3]*Q[3])
def inv(P): return (P[3],-P[1],-P[2],P[0])
def comm(P,Q): return mul(mul(P,Q),mul(inv(P),inv(Q)))
@functools.lru_cache(None)
def split(k):
    if k%2==0: return (k//2,k//2) if k%4==2 else (k//2-1,k//2+1)
    a,b=(k-1)//2,(k+1)//2
    return (a,b) if a%2==0 else (b,a)
@functools.lru_cache(None)
def ck(k):
    if k==1: return 1
    i,j=split(k); return ck(i)*ck(j)*(1 if k%2==0 else 2)
@functools.lru_cache(None)
def ell(k):
    if k==1: return 1
    i,j=split(k); return 2*(ell(i)+ell(j))

def words(k,sig):
    memo={}
    one=mpf(1); zero=mpf(0)
    def get(k,t):
        if (k,t) in memo: return memo[(k,t)]
        if k==1: r=(one,sig,zero,one) if t=='X' else (one,zero,sig,one)
        elif k%2==0:
            i,j=split(k); r=comm(get(i,'X'),get(j,'Y'))
        else:
            i,j=split(k)
            r=comm(get(i,'H'),get(j,'X')) if t=='X' else comm(get(j,'Y'),get(i,'H'))
        memo[(k,t)]=r; return r
    return get(k,'X'),get(k,'Y')

def opn(P):
    a=P[0]**2+P[1]**2+P[2]**2+P[3]**2; d=P[0]*P[3]-P[1]*P[2]
    disc=a*a-4*d*d
    return sqrt((a+sqrt(disc if disc>0 else mpf(0)))/2)

worst={}
for tau in (mpf(1)/2, mpf(1)/4, mpf(1)/8):
    for es in (6,12,24,48,96,200):
        s=mpf(10)**(-es)
        dmax=power(s,4/tau); dminlog=-power(s,-tau/4)      # log of the smallest admissible d
        for frac in (0,0.02,0.1,0.3,0.7,1.0):
            # log d between log dmax and dminlog, but cap the depth for feasibility
            ld0=log(dmax); ld1=max(dminlog, ld0*40)
            if ld1>ld0: continue
            ld=ld0+(ld1-ld0)*mpf(frac)
            y=-ld/(-log(s))
            lo,hi=y/(1-tau/2),y/(1-tau)
            k=int(ceil(lo)); k+= (k%2==0)
            assert k<=hi, (tau,s,y,lo,hi)
            digits=int(-ld/log(10))+80; mp.dps=max(60,digits)
            s=mpf(10)**(-es); d=exp(ld)
            sst=exp((ld-log(mpf(ck(k))))/k)
            n=int(ceil(sst/s)); sig=n*s
            WX,WY=words(k,sig)
            ex=opn((WX[0]-1,WX[1]-d,WX[2],WX[3]-1))/d
            ey=opn((WY[0]-1,WY[1],WY[2]-d,WY[3]-1))/d
            length=n*ell(k); bound=80*power(s,-tau)*ld**2
            key=(str(tau),es)
            worst.setdefault(key,[0,0,0,0])
            w=worst[key]; e_=float(max(ex,ey)); w[0]=max(w[0],e_); w[1]=max(w[1],float(length/bound)); w[2]=max(w[2],k); w[3]=max(w[3],n)
            mp.dps=60
print("tau, s=10^-: worst relative error (needs <= c2=1/120=0.00833 for small s), worst length/bound, largest k, largest n")
for key,w in worst.items(): print(key, ["%.3g"%x for x in w])

# relative error E_k against k^3 sigma and k sigma for large k (Lemma 3.2(b))
mp.dps=60
mx=(0,0); mx3=(0,0)
for k in list(range(2,60))+[75,99,100,127,128,129,151,200,255,256,257,301,341,342,343]:
    sig=mpf(1)/(50*mpf(k)**3)
    mp.dps=int(k*(-float(log(sig,10))))+60; sig=mpf(1)/(50*mpf(k)**3)
    WX,WY=words(k,sig); lead=ck(k)*power(sig,k)
    if k%2==0:
        e=opn((WX[0]-1-lead,WX[1],WX[2],WX[3]-1+lead))/lead
    else:
        e=max(opn((WX[0]-1,WX[1]-lead,WX[2],WX[3]-1))/lead, opn((WY[0]-1,WY[1],WY[2]-lead,WY[3]-1))/lead)
    mx=max(mx,(float(e/(k*sig)),k)); mx3=max(mx3,(float(e/(k**3*sig)),k)); mp.dps=60
print("max of |E_k|/(k sigma):",mx,"   max of |E_k|/(k^3 sigma):",mx3)
