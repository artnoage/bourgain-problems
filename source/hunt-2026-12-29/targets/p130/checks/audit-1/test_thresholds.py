"""All 'm_0 large' requirements of Sections 3, 4 with the explicit constants of the audit, in log2 units.
Each is  L(n) <= R(n).  Checked: n=0 for every integer m_0 in [40000, 60000]; the gain per step of R is compared with that of L,
which gives all n (m_{n+1}-m_n >= m_0/4 >= 10^4)."""
import math
s=0.1; lg=math.log2
cs=sum(math.exp(-s*math.lgamma(q+1)) for q in range(1,400))
bs=math.exp(s/2)-1; bs/=math.exp(s)            # beta_*^s
beta=bs**(1/s)
c1=s/(128*cs)
Cnu = math.exp(s)/bs + 4*32/bs*1.0001           # nu_n <= Cnu 2^n 2^{-s m_{n+1}} (parts 1+2; part 3 is < 1e-4 of part 2)
C11 = 1024*cs/s
def up(m): return -((-5*m)//4)
def reqs(m,n):
    M=up(m)
    d=2.0**(-n-5)
    out={}
    out['(3.3) 2^{-m0/4}<=beta_*']=(-m/4, lg(beta))
    out['(4.3)']=(1+M/2000+lg(Cnu)+n-0.1*M, -0.099*M)
    out['(4.4)']=(1+0.099*M-0.4*m, -0.27*m)
    out['[F]<=c1 delta^2']=(-0.27*m, lg(c1)-2*(n+5))
    out['(4.5)']=(lg(C11)+3*(n+5)+1+0.099*M+lg(3)-0.4*m, -0.27*m)     # [F]<=2chi^{-s}r_n, sup<..> <= 3*2^{-0.4 m_n}
    out['(4.7)']=(1-0.1*(M-m), 0.0)
    out['X_2: s delta K >= m']=(lg(m)-lg(s)+(n+5), M/2000)
    out['average 0.11']=((M-m)/2+lg(4*2**(m-0.99*M+0.2375*m)*2**0+2*2**(-0.0325*m))-0.2375*m, -0.11*m)
    out['f_n']=(lg(16)+(n+5)-0.27*m, -0.25*m)
    out['c_s f_n <= s delta/4']=(lg(cs)-0.25*m, lg(s/4)-(n+5))
    out['sum 0.44n<=0.01(m_n-m_0)']=(0.44, 0.01*(M-m))
    return out
bad={}
for m0 in range(40000,60001):
    for k,(L,R) in reqs(m0,0).items():
        if L>R: bad.setdefault(k,[]).append(m0)
print("violations at n=0, 40000<=m_0<=60000:", {k:(len(v),max(v)) for k,v in bad.items()})
m=40000
r0=reqs(m,0); r1=reqs(up(m),1)
print("%-28s %14s %14s %12s %12s"%("requirement","L(0)","R(0)","gain of R-L","margin n=0"))
for k in r0:
    L0,R0=r0[k]; L1,R1=r1[k]
    print("%-28s %14.2f %14.2f %12.2f %12.2f"%(k,L0,R0,(R1-L1)-(R0-L0),R0-L0))
ok=True
for m0 in (40000,40001,40002,40003,45678,60000):
    mm=m0; prev=None
    for n in range(0,400):
        q=reqs(mm,n) if n<40 else None
        if q is None: break
        mar={k:R-L for k,(L,R) in q.items()}
        if min(mar.values())<0: ok=False
        if prev and any(mar[k]<prev[k]-1e-6*abs(prev[k]) for k in mar if k not in('average 0.11','(3.3) 2^{-m0/4}<=beta_*')): print("margin decreases",m0,n,[k for k in mar if mar[k]<prev[k]])
        prev=mar; mm=up(mm)
print("all requirements for n<40:",ok)
# sharpness of Lemmas 4 and 5
sig=0.7; w0=0.3; a=(0.5*w0**s*math.exp(-s*sig))**(1/s)
lhs=w0**(-s)*math.exp(s*sig)*sum((a**s*math.exp(s*sig)/w0**s)**q for q in range(200)); print("Lemma 4, l=1, w=w0+a xi: lhs/rhs =",lhs/(2*w0**(-s)*math.exp(s*sig)))
b,chi=0.01,0.001; print("Lemma 5, w=v/2: P/(2chi/b) =",(4*chi/(2*b))/(2*chi/b))
