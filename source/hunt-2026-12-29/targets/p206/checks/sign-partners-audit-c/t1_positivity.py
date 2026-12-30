# T1: constant of Lemma 2.3 as used in 5.8(3): does it stay bounded below when N_1 -> infinity (L fixed)?
# On a coset t_0+Z/N_1 the fast variables are frozen, so the test is one-dimensional: smallest eigenvalue of the
# compression of diag(theta(t_0+i/N_1)) to {v : v^(s)=0 if s mod P in R and |s|>L}.
import numpy as np
from numpy.linalg import eigvalsh
rng=np.random.default_rng(1)
def dist_to_arcs(t,arcs):
    d=np.full_like(t,1.0)
    for (a,b) in arcs:
        c=(a+b)/2; h=(b-a)/2
        x=np.abs((t-c+0.5)%1-0.5)-h
        d=np.minimum(d,np.maximum(x,0))
    return d
def theta(t,arcs,w=0.01):
    d=dist_to_arcs(t,arcs); return np.minimum(1,(d/w))**2
def lam(P,R,L,N1,arcs,t0):
    i=np.arange(N1); th=theta((t0+i/N1)%1,arcs)
    s=((i+N1//2)%N1)-N1//2
    allowed=(~np.isin(s%P,R))|(np.abs(s)<=L)
    S=s[allowed]
    # matrix <e_s, theta e_s'> = theta^(s-s')
    thh=np.fft.fft(th)/N1
    M=thh[(S[:,None]-S[None,:])%N1]
    return eigvalsh(M)[0]
def nu(P,arcs,K=4000):
    t=(np.arange(K)+0.5)/K/P
    c=np.zeros(K,int)
    for j in range(P): c+= (dist_to_arcs((t+j/P)%1,arcs)<=0)
    return c.max()
for P,Rset,name in [(27,list(range(11,17)),'R^- (6 el.)'),(27,[r%27 for r in range(-3,4)],'R^0 (7 el.)')]:
  for trial in range(3):
    # nu=3 arcs of length 0.9/P at random places
    cs=np.sort(rng.random(3)); arcs=[(c-0.45/P,c+0.45/P) for c in cs]
    n=nu(P,arcs)
    for L in (0,6):
      row=[]
      for N1 in (27,81,243,729,2187):
        row.append(min(lam(P,np.array(Rset),L,N1,arcs,t0) for t0 in rng.random(4)/N1))
      print(P,name,'nu=',n,'L=',L,' min eig for N1=27,81,243,729,2187:',' '.join('%.3e'%x for x in row))
# the same with too few conditions: R={0}, zero arc of length 1.04/P, so nu=2 > |R|=1
P=27
for L in (0,):
  row=[]
  for N1 in (81,243,729,2187):
    row.append(lam(P,np.array([0]),L,N1,[(-0.02/P,1.02/P)],0.3/N1))
  print('|R|=1, nu=2 (hypothesis violated), zero arc of length 1.04/P:',' '.join('%.3e'%x for x in row))
