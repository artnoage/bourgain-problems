# (5.5): norm of c -> int e^{iT log|x-y|} c(y)|dy| between two orthogonal circles near the two crossing points (theta=0, case (4)),
# and between non-crossing arcs; compare with h^{1/4} (h=2/T).
import numpy as np
def normT(x,y,wx,wy,T):
    K=np.exp(1j*T*np.log(np.abs(x[:,None]-y[None,:])))*np.sqrt(wx)[:,None]*np.sqrt(wy)[None,:]
    return np.linalg.norm(K,2) if len(x)<1500 else np.sqrt(np.max(np.linalg.eigvalsh(K@K.conj().T)))
prev=None
for T in [50,100,200,400,800,1600,3200]:
    n=int(max(400,1.1*T))
    s=np.linspace(-0.35,0.35,n); w=np.full(n,s[1]-s[0])
    x=np.exp(1j*(np.pi/4+s))             # C1: unit circle around the crossing point e^{i pi/4}
    y=np.sqrt(2)+np.exp(1j*(5*np.pi/4+s)) # C2: orthogonal circle, centre sqrt2, near e^{-i pi/4}
    a=normT(x,y,w,w,T); h=2/T
    out=[a, a/h**0.25, a**2/(h**0.5*np.log(2/h))]
    # shifted circle C_z, z=h^{1/2}
    xz=(1+h**0.5)*x; az=normT(xz,y,w,w,T)
    print(f'T={T} h={h:.2e} ||T||={a:.4f}  /h^1/4={out[1]:.3f}  ||T||^2/(h^1/2 log(2/h))={out[2]:.3f}  shifted: {az/h**0.25:.3f}',('rate=%.3f'%(np.log(prev/a)/np.log(2)) if prev else ''))
    prev=a
