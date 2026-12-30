# Explicit check of ALL conditions "m_0 large" of Section 4 (4.3-4.7) for a given m_0 and n=0..NMAX.
# Everything in log2 (exact integers m_n, floats for logs with big margins printed).
import math
from fractions import Fraction
s=0.1
cs=sum(math.exp(-s*math.lgamma(q+1)) for q in range(1,400))
c1=s/(4*cs); c2=c1/8
C43=3*(2*cs/s)*8*2+3*16*8*4      # constant of (4.8), second inequality, read off from the proof of Lemma 4.3
print("c_s=",cs," c_1=",c1," c_2=",c2," C(4.8)=",C43)
lg=math.log2
def run(m0,NMAX=300,verbose=True):
    m=[m0]
    for n in range(NMAX+2):
        m.append(-((-5*m[-1])//4))
    worst={}
    def rec(name,margin,n):     # margin>=0 means the condition holds; in log2 units
        if name not in worst or margin<worst[name][0]: worst[name]=(margin,n)
    for n in range(NMAX+1):
        a,b=m[n],m[n+1]
        # basic
        rec("m_{n+1}<=5/4 m_n+1",float(Fraction(5,4)*a+1-b),n); rec("m_n-m_0>=n m_0/4",(m[n]-m0)-n*m0/4,n)
        rec("(4.9)b",sum(m[:n])-(4*(m[n]-m0)-4*n),n)
        lchi=0.099*b                      # log2 chi_{n+1}^{-s}
        ldel=-(n+5)                       # log2 delta_n
        rec("(4.17) F<=2^-0.27m",-0.27*a-(s*lg(3)+lchi-0.4*a),n)
        rec("F<=c2 delta^2",lg(c2)+2*ldel+0.27*a,n)
        rec("(4.18) E",-0.27*a-(lg(C43)-3*ldel+s*lg(3)+lchi+lg(3)-0.4*a),n)
        rec("Lemma 4.4a",(-0.99*b-lg(12))-(lg(1.5)+b/2000-b),n)
        rec("(4.20) 2*2^-0.1(diff)<=1",0.1*(b-a)-1,n)
        # tail: e^{-s delta K} <= 2^{-0.27m}: use m_n <= s delta_n K_{n+1}
        rec("tail m_n<=s delta_n K_{n+1}",(lg(s)+ldel+b/2000)-lg(a),n)
        # true requirement with 8 delta: 0.27 m ln2 <= 8 s delta K
        rec("tail true requirement",(lg(8*s)+ldel+b/2000)-lg(0.27*a*math.log(2)),n)
        rec("(4.22) exponent 0.99*m_{n+1}>=1.2375m_n",float(Fraction(99,100)*b-Fraction(12375,10000)*a),n)
        # conditional expectation: rho^{-s}(8*2^{m_n}chi_{n+1}+2*2^{-0.27m}) <= 2^{-0.11m}
        t1=0.5*(b-a)+3+a-0.99*b; t2=0.5*(b-a)+1-0.27*a
        tot=max(t1,t2)+lg(1+2**(-abs(t1-t2)))
        rec("E(r_{n+1}|F_n)<=2^-0.11m r_n",-0.11*a-tot,n)
        rec("(0.44->0.43)",0.01*(m[n]-m0)-0.44*n,n)
        # section 4.7
        rec("(8/delta)2^-0.27m<=f_n",-0.25*a-(3-ldel-0.27*a),n)
        rec("c_s f_n<=s delta_n/2",lg(s/2)+ldel-(lg(cs)-0.25*a),n)
        rec("f_n/delta_n small (log2 of C f/delta <= -n-3)", -(n+3)-(lg(2*cs/s)-0.25*a-ldel),n)
    # sums
    S13=sum(2.0**(-3*x) for x in m[:50] if 3*x<1000); 
    rec("sum 2^-3m_k<=1/4",0.25-S13,0)
    S03=sum(2.0**(-0.03*x) for x in m[1:] if 0.03*x<1000); rec("sum_{n>=1}2^-0.03m_n<=1",1-S03,0)
    rec("2 sum f_i<=2^-0.2m0",-0.2*m0-(2-0.25*m0),0)
    rec("(c) 2*2^-4m_1<=2*2^-5m0",4*m[1]-5*m0,0)
    bad=[k for k,v in worst.items() if v[0]<0]
    if verbose:
        for k,v in worst.items(): print(f"  {k:55s} worst margin {v[0]:.4g} at n={v[1]}")
    return bad
for m0 in (40000,):
    print("m0=",m0); print(" violated:",run(m0))
# smallest m0 for which everything holds (scan)
for m0 in list(range(1000,60001,1000)):
    b=run(m0,200,False)
    if not b: print("all conditions hold from about m0=",m0); break
    else: last=(m0,b)
print("last failing:",last)
