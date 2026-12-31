# Lemma S.3 by exhaustive enumeration for small modes and r=4,5 with the maximal slope function L'=C_*(1+t)^al (scaled numbers):
# check e^{E/2} <= C^r prod <o_i>^{M0/8} with the explicit constant of the second derivation, for ALL (c,o_1,..,o_{r-2}) with |.|<=B and all n.
import math, itertools
def L(t,Cs,al): return Cs*((1+t)**(al+1)-1)/(al+1)
def explicit(r,lo,M0,Cs,b):
    T=(4*Cs*b/M0)**(b/(1-b)) if b>0 else 1.0
    return Cs*(4/math.e*r+1)+M0/4*(1+math.log(r)+lo)+Cs*(1-b)*T*math.log(r)**(1/(1-b))
for (M0,Cs,b) in [(8,8,0.0),(8,16,0.5),(8,8,0.9),(100,300,0.7)]:
    worst=0;cnt=0;supC=-1e9
    for r,B in ((4,60),(5,24)):
        for c in range(1,B+1):
            Lc=L(math.log(max(1,c)),Cs,b)
            for os in itertools.combinations_with_replacement(range(0,c+1),r-2):
                tot=c+sum(os)
                o=max(1,max(os)); so=sum(math.log(max(1,x)) for x in os)
                n=tot   # E is increasing in |n|, so the largest admissible |n| is the worst case
                E=L(math.log(max(1,n)),Cs,b)-Lc
                cnt+=1
                e=explicit(r,math.log(o),M0,Cs,b)
                worst=max(worst,E/e); supC=max(supC,(E-M0/4*so)/r)
    print(f"M0={M0} C_*={Cs} al={b}: {cnt} configurations, max E/bound={worst:.3f}, max (E-(M0/4) sum log<o_i>)/r={supC:.3f}")
