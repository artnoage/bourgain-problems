# Theorem S(d): psi(n)=sum_l lam_l (1-cos(2 pi n/2^l)), lam_l=sqrt(log(l+2)).
# (C) with N0=0 for random J-bit N; psi(2^j)<=C lam_j; variance of Q_s. Floating point, evidence only.
import random, math
random.seed(5)
lam=lambda l: math.sqrt(math.log(l+2))
def frac(n,l): # n/2^l mod 1 as float
    m=n & ((1<<l)-1)
    return (m>>(l-53))/2.0**53 if l>53 else m/2.0**l
def psi(n,w=lam):
    n=abs(n); B=n.bit_length()+40
    return math.fsum(w(l)*(1-math.cos(2*math.pi*frac(n,l))) for l in range(1,B+1))
print('J, k: median and max over 20 random J-bit N of max_{l<=k}|psi(Nl)/M-1| with M=sum_{l<=J}lam_l; times sqrt(J)')
for J in (50,200,800,3200):
    M=sum(lam(l) for l in range(1,J+1))
    for k in (4,8):
        r=sorted(max(abs(psi(N*l)/M-1) for l in range(1,k+1)) for N in [random.getrandbits(J)|(1<<(J-1)) for _ in range(20)])
        print(J,k,'%.4f %.4f   %.2f'%(r[10],r[-1],r[10]*math.sqrt(J)))
print('psi(2^j)/lam_j :',['%.3f'%(psi(1<<j)/lam(j)) for j in (1,2,5,10,50,200,1000)])
# (2.11) is tested in misc.py with 60 digits: in double precision the quotient by 2^{i-j} only shows rounding errors.
print('variance of Q_s under mu_u divided by (1+u)lam_{2s}/s:')
for u in (.3,1,3):
    out=[]
    for s in (8,16,32,64):
        p={j:psi(1<<j) for j in range(s+1,2*s+1)}
        V=0
        for i in range(s+1,2*s+1):
            for j in range(s+1,2*s+1):
                d=0.0 if i==j else psi((1<<max(i,j))-(1<<min(i,j)))
                V+=math.exp(-u*d)-math.exp(-u*(p[i]+p[j]))
        V/=s*s
        mean=sum(math.exp(-u*p[j]) for j in p)/s
        out.append('s=%d: %.3f (mean %.4f, sd %.4f, s^-1/4 %.3f)'%(s,V/((1+u)*lam(2*s)/s),mean,math.sqrt(V),s**-.25))
    print(u,' '.join(out))
