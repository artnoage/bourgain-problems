"""Lemma 2.3 for the weight theta_D of toy II and the sign S^D: L FIXED, N1 growing; and N1 fixed, L growing."""
import numpy as np, sys
from scipy.linalg import cho_factor, cho_solve
P=27
def step(x): x=np.clip(x,0,1); a=np.where(x>0,np.exp(-1/np.maximum(x,1e-300)),0); b=np.where(x<1,np.exp(-1/np.maximum(1-x,1e-300)),0); return a/(a+b)
def plateau(d,r1,r2): return 1-step((np.abs(d)-r1)/(r2-r1))
cd=lambda x: x-np.round(x)
def run(N1,L,pat,Q,A=4):
    T=A*N1; t=np.arange(T)/T; fr=np.fft.fftfreq(T,1/T).astype(int); iota=.4/54; lo,hi=(13-.8+.04)/54,(14-.04)/54; th=np.ones(T)
    for ce in (0,.5): th*=1-plateau(cd(t-ce),1.1*iota,1.1*iota+.35/54)
    for ce in ((lo+hi)/2,(lo+hi)/2+.5): th*=1-plateau(cd(t-ce),(hi-lo)/2,(hi-lo)/2+.35/54)
    r=np.mod(fr,P); g=np.where(8*np.minimum(r,P-r)<=P,-1,1); low=np.abs(fr)<=L; S=g.copy()
    for k in (0,1,2,-1): S[(fr[low]+N1*k)%T]=pat[k%2]
    V=np.where(S==(-1 if Q else 1))[0]; h=np.fft.fft(th)/T; M=h[(V[:,None]-V[None,:])%T]; cf=cho_factor(M,lower=True,overwrite_a=True,check_finite=False)
    d=np.random.default_rng(0).normal(size=len(V))+0j
    for _ in range(60): d=cho_solve(cf,d,check_finite=False); ev=1/np.linalg.norm(d); d=d*ev
    return ev
print('L fixed = 14, N1 = 81*3^j:')
for pat,Q in (((1,1),False),((-1,-1),True),((1,-1),False)):
    print('  pattern',pat,'Q' if Q else 'H',['%d: %.3e'%(N1,run(N1,14,pat,Q)) for N1 in (81,243,729,2187)],flush=True)
print('N1 fixed = 729, L growing:')
for pat,Q in (((1,1),False),((-1,-1),True)): print('  pattern',pat,'Q' if Q else 'H',['%d: %.3e'%(L,run(729,L,pat,Q)) for L in (0,7,14,28,44)],flush=True)
