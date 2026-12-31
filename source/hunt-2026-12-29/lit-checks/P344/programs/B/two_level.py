# Simple-case tests for the interval case and the gap case at SUPERcritical exponents, where power growth of K is real
# (full lattice: K ~ N^{alpha}, alpha=d(a-1)-2>0 for a>1+2/d). Exact rational arithmetic on exponents (base: log M).
# (i) full lattice in (two-depths): K_Q/K_*=2^{-alpha*depth}, H=2^{k_0}. The inequality forces alpha=0 only if 2*beta_*>1.
# (ii) two-level lattice N1 (coarse), gap of scales, N2 (fine), s2=scale of the clusters: true size of the constant (order of magnitude by hand:
#      N2^alpha*max(s2*N1^alpha, N1^{-d(a-1)})) against the bound at the end of the gap case.
from fractions import Fraction as F
print('(i) exponent of 2^{j_*} in the second term of (two-depths), full lattice, with C\'=1:  4d*C\' - alpha*d*(3*2^J+1)*beta^J')
for d,a in((3,F(9,5)),(3,F(5,3)),(4,F(8,5)),(4,F(3,2)),(5,F(3,2)),(5,F(7,5))):
    al=d*(a-1)-2; be=min(F(1),1/(d*(a-1)))
    print(f' d={d} a={a} alpha={al} 2beta={2*be}:',[float(4*d-al*d*(3*2**J+1)*be**J) for J in(1,5,20)],'(never negative for a>=1+2/d with this alpha)')
bad=0;cnt=0;tested=0;mn=None
for d in range(3,8):
    lo=1+F(2,d); hi=min(F(2),1+F(2,d-1))
    for i in range(1,12):
        a=lo+(hi-lo)*F(i,12)
        if a>=2: continue
        al=d*(a-1)-2; Amax=min(F(2),1+F(2,d-1),a/(2-a))
        for jj in range(1,6):
            A=a+(Amax-a)*F(jj,6); be=(a-1)/(A-1); c=(a-1)/(a*(3-a))
            for n1 in range(1,10):                       # N1=M^{h}, N2=M^{1-h}
                h=F(n1,10)
                for sg in range(1,30):                   # s2=M^{-h-g}, gap of length g>0 (needs s2<<1/N1)
                    g=F(sg,10); s2=-(h+g); cnt+=1
                    true=al*(1-h)+max(s2+al*h,-d*(a-1)*h)
                    # width s of the gap case: s=s2 up to constants, r_1~sqrt(s2) lies in the gap only if h<(h+g)/2; Omega=N1^{-1}
                    if h>=(h+g)/2: continue
                    Kbar=al*(1-h); bound=al*h+be*Kbar+(1-be)*max(F(0),-a*c*h+Kbar)
                    tested+=1; m=bound-true; mn=m if mn is None else min(mn,m)
                    if m<0: bad+=1
print('(ii) two-level lattice: generated',cnt,' tested (sqrt(s) in the gap):',tested,' violations of the gap-case bound:',bad,' smallest margin (power of M):',float(mn))
