# Numerical check of (3.4) in the proof of Prop. 3.3 for T f = (f(phi1)+ e^{i a(zeta)} f(phi2))/2 with measure preserving phi1, phi2
# (here a(zeta) is a real function so that u is not constant; q = conj(u)^2 is used exactly, so c = c_0 = 1/2).
import numpy as np
rng = np.random.default_rng(1)
M = 2**16
t = (np.arange(M)+0.5)/M                      # zeta = e^{2 pi i t}
def ev(alpha, n, x):                          # v_alpha(e^{2 pi i x})
    L = len(alpha); x = np.mod(x,1.0)
    return np.exp(2j*np.pi*n*x)*alpha[np.minimum((x*L).astype(int),L-1)]
def blaschke_arg(t, a):                       # argument/2pi of z*(z-a)/(1-conj(a)z)
    z = np.exp(2j*np.pi*t); w = z*(z-a)/(1-np.conj(a)*z); return np.angle(w)/(2*np.pi)
p1 = t.copy(); p2 = blaschke_arg(t, 0.5+0.2j)
ph = np.exp(1j*np.sin(2*np.pi*t)*2)           # phase of the second atom
k = 2; n = 40
print("L    max_{j,l} rms |c_jl - c delta_jl|   max rms |e_lti'|   sqrt(1/L)")
for L in [16,64,256,1024]:
    C = np.zeros((2*k,2*k)); Emax = np.zeros((2*k,3,3)); R=60
    for _ in range(R):
        al = np.exp(2j*np.pi*rng.random(L))
        v1 = ev(al,n,p1); v2 = ev(al,n,p2)
        I = [0.5*v1**j+0.5*ph*v2**j for j in range(1,2*k+1)]
        J = [0.5*np.conj(v1)**l+0.5*np.conj(ph)*np.conj(v2)**l for l in range(1,2*k+1)]   # mu' = conj(u)^2 mu
        for j in range(2*k):
            for l in range(2*k):
                C[j,l] += abs(np.mean(I[j]*J[l])-(0.5 if j==l else 0))**2/R
        for l in range(2*k):
            for tt in range(3):
                for ii in (-1,0,1):
                    val = np.mean(np.exp(-2j*np.pi*tt*t)*(0.5*np.exp(2j*np.pi*ii*p1)*v1**(l+1)+0.5*ph*np.exp(2j*np.pi*ii*p2)*v2**(l+1)))
                    Emax[l,tt,ii+1] += abs(val)**2/R
    print(f"{L:5d}   {np.sqrt(C.max()):.4f}                      {np.sqrt(Emax.max()):.4f}           {L**-0.5:.4f}")
