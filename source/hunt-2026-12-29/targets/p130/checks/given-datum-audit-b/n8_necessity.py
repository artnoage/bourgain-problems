# Check of the small lemma in Section 2, group (a), of AUDIT-GIVEN-DATUM-B.md:
# pair with |a|^2=I <= M=|b|^2, N=I+M, t=Delta/A with t*X>=0 and 1<=|t|<=11 (N/I)^(1/2)
# ==> sup_time | |a(time)|^2/I - 1 | >= 1/32.   Exact rotation formula, random initial data.
import numpy as np
rng=np.random.default_rng(5); n=4_000_000
r=10**rng.uniform(-14,0,n); M=np.ones(n); I=r*M; N=I+M
ph=rng.uniform(0,2*np.pi,n); X=2*np.sqrt(I*M)*np.cos(ph)/N; Y=2*np.sqrt(I*M)*np.sin(ph)/N
S=-(M-I)/N
hi=11*np.sqrt(N/I); t=np.exp(rng.uniform(0,1,n)*np.log(hi)); 
t[:1000]=1; t[1000:n//4]=hi[1000:n//4]
t*=np.where(X>=0,1,-1)
c=1/np.sqrt(1+t*t)
p=np.sqrt(Y*Y+(t*X-S)**2*c*c)
# amplitude of S(time)-S(0): R(1+|cos phi0|)>=R=p*c ; use only the lower bound R
rel=N*p*c/2/I
print('min over samples of (N/2)|p|(A/Omega)/I =',rel.min(),'  1/32 =',1/32)
print('p^2*N/I >= 1 ?',(p*p*N/I).min())
