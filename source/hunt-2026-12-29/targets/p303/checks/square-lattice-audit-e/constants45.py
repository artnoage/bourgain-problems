"""constants of 4.5 from own period integrals (lead.py), extrapolated to eps -> 0 (quadratic extrapolation from eps=0.01,0.02,0.04), against the numbers printed in the text; and c, det_2, det_3"""
import numpy as np, math
from lead import Sij
es=[0.01,0.02,0.04]; S=[Sij(e).real/e**3 for e in es]
L=[np.prod([es[j]/(es[j]-es[i]) for j in range(3) if j!=i]) for i in range(3)]; S0=sum(l*s for l,s in zip(L,S))
p=9.90673011043018559e-5; ka=-3.7603513596622867; ref={(0,2):p,(1,2):-3.1122910536024272e-4,(2,2):7.1387254383912167e-3,(0,3):ka*p,(1,3):-math.pi*ka*p,(2,3):2.1865173771302536e-2,(3,3):3.6376942321429365e-2}
for k,v in ref.items(): print('S_%d%d own %.9e  text %.9e  rel.diff %.1e'%(*k,S0[k],v,abs(S0[k]/v-1)))
z=[(0,0),(0,1),(1,1),(0,4),(1,4),(2,4),(3,4),(4,4)]; print('zeros of (4.5): max |S| over', z, '= %.1e'%max(abs(s[k]) for s in S for k in z), ' (for eps=0.01,0.02,0.04, divided by eps^3)')
k=S0[0,3]/S0[0,2]; c=S0[3,3]-2*k*S0[2,3]+k*k*S0[2,2]; print('kappa %.9f  c own %.9f  text 0.3017617219'%(k,c)); 
rng=np.random.default_rng(5)
for _ in range(3):
    x=rng.normal()+1j*rng.normal(); n2=rng.random()+.2; h=x+math.pi*n2; s=ref; P=p
    G=np.zeros((3,3),complex); G[0,1]=-P*h; G[0,2]=-ka*P*h; G[1,1]=2*(s[1,2]*x).real+s[2,2]*n2; G[1,2]=s[1,3]*x+s[2,3]*n2; G[2,2]=s[3,3]*n2
    G[1,0]=G[0,1].conjugate(); G[2,0]=G[0,2].conjugate(); G[2,1]=G[1,2].conjugate(); cc=s[3,3]-2*ka*s[2,3]+ka*ka*s[2,2]
    print('det_2/(-p^2|h|^2) = %.12f   det_3/(-p^2|h|^2|nu|^2c) = %.12f'%((np.linalg.det(G[:2,:2])/(-P*P*abs(h)**2)).real,(np.linalg.det(G)/(-P*P*abs(h)**2*n2*cc)).real))
