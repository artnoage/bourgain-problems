# scalar recursion of the majorants (norms) of Section 4.6 with the exact functions V_delta, P_delta, in high precision
from mpmath import mp, mpf, sqrt, log
mp.prec=120
s=mpf(1)/1000
def X(x): return (1-sqrt(1-4*x))/2 if x>mpf(2)**-50 else x+x*x
def P(f,d):
    F=2*f/d            # [X_F] <= 2/d f
    assert F<=s*d/4
    V=s*d*X(F/(s*d)); r=V/(s*d)
    assert r<=mpf(1)/2
    return 16/d*r/(1-r)
two=mpf(2)
for m0 in (1660*10**4,2*10**7,10**6,6*10**5):
    for n in range(0,5):
        m=4**n*m0; d=two**(-n-13); eps=2*two**(-mpf(m)/100)
        y=eps; tot=2*eps; okall=True; S=mpf(0)
        for i in range(200):
            f=mpf(3)**s*two**(mpf(39)/10*m*s)*y
            if f>s*d*d/8: okall=False; break
            e=2*P(f,d)*tot
            if e>two**(-mpf(6)/1000*(i+1)*m)*eps: okall=False
            tot+=e; S+=e; y=e
        print(m0,n,"(4.13)ok",okall,"sum e_i<=eps:",S<=eps,"log2 e_199 =",mp.nstr(log(y,2)/m,8),"* m  (needs <= -1.21)")
