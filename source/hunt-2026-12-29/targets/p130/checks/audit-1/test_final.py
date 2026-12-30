"""(i) thresholds with the note's own form s*delta_n*K_{n+1} >= m_n; (ii) exact Monte-Carlo free check of (4.8)/(4.9) for omega = v
at moderate sizes; (iii) one-site example of Theorem 3 where everything is explicit."""
import math, random
from test_sec3 import checks, mseq
S=0.1
def X2note(m0,nmax=60):
    m=mseq(m0,nmax+1)
    return all(math.log2(S)-(n+5)+m[n+1]/2000>=math.log2(m[n]) for n in range(nmax))
lo=[m0 for m0 in range(1000,60001,100) if not X2note(m0) or checks(m0,60)]
print("(i) largest failing m0 on a grid of step 100:",max(lo)," -> everything holds for all tested m0 above; e.g. 40000:",checks(40000,60)==[] and X2note(40000))
# (ii) l=(1,-1), omega=v, boxes B_n of half width b0, sub-boxes of half width b1: exact probability by counting centres
print("(ii) P(|c1-c2|<chi) versus 4 chi/b_n for l=(1,-1), exact count")
for (e0,e1,ec) in ((4,9,7),(5,12,10),(6,12,8)):
    b0,b1,chi=2.0**-e0,2.0**-e1,2.0**-ec
    k=2**(e1-e0)
    for off in (0,0.3*b0,1.1*b0):
        cs=[-b0+b1*(2*i+1) for i in range(k)]
        hit=sum(1 for x in cs for y in cs if abs(x-(y+off))<chi)
        print("   b_n=2^-%d b_{n+1}=2^-%d chi=2^-%d offset %.3f b_n: P=%.5f  bound 4chi/b_n=%.5f"%(e0,e1,ec,off/b0,hit/k**2,4*chi/b0))
# (iii) one site: H = I(w y + eps cos th), w = v uniform in [-tau,tau]; exact torus B = (eps/w) cos(th)*(-1)
print("(iii) one site: log2 of measure where |B|>2^{-2m0}, versus -0.07 m0, with (H2) saturated")
for m0 in (40000,100000):
    for t in (m0,m0+500,2*m0):
        # (H2): 2 (eps/2)^s e^s 2^{-m0}/tau = 2^{-m0/2}
        le=1+10*(-1-0.1*math.log2(math.e)+m0/2-t)
        print("   m0=%d tau=2^-%d: log2 eps=%.0f  log2 P(|w|<eps 2^{2m0})=%.0f  allowed %.0f"%(m0,t,le,le+2*m0+t,-0.07*m0))
