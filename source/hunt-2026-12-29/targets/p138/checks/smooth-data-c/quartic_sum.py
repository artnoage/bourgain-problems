"""Absolute quartic sum in [P,(3.4)] with the new weights (r=4, s_n=1, A factored out):
S4(N) = sum over (a,+),(b,+),(c,-),(d,-), a+b=c+d, {a,b}!={c,d}, |modes|<=N of |Psi|/|D| * prod W(<n>)^{-1/2}
compared with the same sum with |W(a)|+|W(b)|+|W(c)|+|W(d)| in place of |Psi| (no cancellation)."""
import numpy as np, math, sys
M,kap,al=[float(x) for x in sys.argv[1:4]]
def L(t): return M*t+kap*((1+t)**(1+al)-1)/(1+al)
def run(N):
    n=np.arange(-N,N+1); lw=L(np.log(np.maximum(1,abs(n)))) ; W=np.exp(lw); S=np.exp(-lw/2)
    tot=tot0=0.
    for ia in range(2*N+1):
        a=n[ia]
        c=n[None,:]; b=n[:,None]
        d=a+b-c
        ok=(abs(d)<=N)&(c!=a)&(d!=a)
        # restrict to b,c with non negligible weight product
        di=np.clip(d+N,0,2*N)
        D=2*np.abs((a-c)*(a-d)).astype(float)
        with np.errstate(divide='ignore',invalid='ignore'):
            pr=S[ia]*S[:,None]*S[None,:]*S[di]
            psi=np.abs(W[ia]+W[:,None]-W[None,:]-W[di]); psi0=W[ia]+W[:,None]+W[None,:]+W[di]
            t=np.where(ok,pr*psi/D,0.); t0=np.where(ok,pr*psi0/D,0.)
        tot+=t.sum(); tot0+=t0.sum()
    return tot,tot0
for N in (16,32,64,128,256,512):
    s,s0=run(N); print('N=%4d  S4=%.5f   without cancellation %.4f'%(N,s,s0),flush=True)
