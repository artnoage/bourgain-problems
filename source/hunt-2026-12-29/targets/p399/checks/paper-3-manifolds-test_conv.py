"""Second derivation of (7.12): sup_xi | int e^{-|t|/2} e^{i(T F(t) - xi t)} dt |, F = (1/2) log(2 cosh t - 2 gamma), uniformly in gamma = +-cos(omega).
FFT on a fine grid; T^{1/4}*sup must stay bounded for all gamma in [-0.9,0.9]."""
import numpy as np
def sup(T,g,L=40.0):
    n=2**22; t=(np.arange(n)-n//2)*(2*L/n)
    F=.5*np.log(2*np.cosh(t)-2*g)
    f=np.exp(-np.abs(t)/2+1j*T*F)
    return np.abs(np.fft.fft(f)).max()*(2*L/n)
gs=[-.9,-.5,-.1,-.01,0,.001,.003,.01,.03,.1,.3,.5,.9]
print("gamma      "+" ".join(f"{g:7.3f}" for g in gs))
for T in [1e2,1e3,1e4,3e4,1e5]:
    print(f"T={T:8.0f} "+" ".join(f"{sup(T,g)*T**.25:7.3f}" for g in gs))
# optimum over gamma near T^{-1/2}
for T in [1e3,1e4,1e5]:
    print(f"T={T:8.0f} max over gamma=c T^(-1/2), c in [.1,20]:", round(max(sup(T,c*T**-.5) for c in np.exp(np.linspace(np.log(.1),np.log(20),25)))*T**.25,3))
