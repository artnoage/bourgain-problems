# Exactly solvable pair (Section 4.4 of D): which detuning is needed so that the
# small component |a|^2 = I changes by a relative amount <= delta, if |b|^2 = M >> I ?
# S(t) - S(0) for the rotation of (X,Y,S) about n = (A,0,Delta)/Omega;  t = Delta/A.
import numpy as np
rng=np.random.default_rng(1)
def rel_change(I,M,phase,t):
    N=I+M
    ab=np.sqrt(I*M)*np.exp(1j*phase)      # a*conj(b)
    X,Y=2*ab.real/N,2*ab.imag/N
    onepS=2*I/N                           # 1+S, kept separately (no cancellation)
    S=-1+onepS
    c=1/np.sqrt(1+t*t)                    # A/Omega
    # |p|^2 = Y^2 + (tX-S)^2/(1+t^2)
    p=np.sqrt(Y*Y+(t*X-S)**2*c*c)
    # S(t)=const+|p| c cos(phi+..): component of the initial vector along the maximal direction
    # deviation from the initial value: |p| c (1+|cos phi0|), cos phi0 = (S - (n.v) n3)/(|p| c)
    nv=(X+t*S)*c
    cosphi=(S-nv*t*c)/(p*c)
    amp=p*c*(1+np.abs(cosphi))
    return N*amp/2/I
delta=0.1
print(' I/M        t_needed(max over phases)   t_needed*delta*sqrt(I/M)')
for k in range(0,13,2):
    I,M=10.0**(-k),1.0
    ph=np.linspace(0,2*np.pi,721)
    ts=np.logspace(-2,np.log10(1e3*np.sqrt(M/I)/delta),6000)
    bad=np.zeros_like(ts,bool)
    for q in ph[::4]:
        bad|=rel_change(I,M,q,ts)>delta
    tn=ts[bad].max()
    print(f'{I/M:8.0e}   {tn:12.4e}   {tn*delta*np.sqrt(I/M):8.4f}')
