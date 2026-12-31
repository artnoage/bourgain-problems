import numpy as np, math
E=np.load('oct.npy'); a=E[:,0]; b=E[:,1]
c=1/np.conj(b)**2; q=a/np.conj(b); p=-np.conj(a)/np.conj(b)
print('min |c|',np.abs(c).min(),'max |c|',np.abs(c).max(),'max|q|',np.abs(q).max(),'min|q|',np.abs(q).min())
# (3.5): |c| ~ e^{-d(o,go)}, o=0 in the disc (i.e. (0,1) in H^3): cosh^2(d/2)=|a|^2
d=2*np.arccosh(np.abs(a))
print('(3.5) range of |c| e^d :', (np.abs(c)*np.exp(d)).min(), (np.abs(c)*np.exp(d)).max())
# (a)
print('(a) max dist(q,Lambda)/|c| :', ((np.abs(q)-1)/np.abs(c)).max())
# counting growth: number with |c|>=T
for T in [1e-1,1e-2,1e-3,1e-4]:
    print('#{|c|>=%g} * T ='%T, (np.abs(c)>=T).sum()*T)
A0=8.0
for tau in [1e-1,3e-2,1e-2,3e-3,1e-3]:
    S=(np.abs(c)>=tau/A0)&(np.abs(c)<=A0*tau)
    if tau/A0<1.0/(60/1e-4): pass
    qs=np.sort(np.angle(q[S])); gaps=np.diff(np.concatenate([qs,[qs[0]+2*math.pi]])).max()
    # local counting
    mx=0
    for r in [tau,4*tau,16*tau,64*tau]:
        if r>1: continue
        idx=np.searchsorted(qs,qs+2*r)
        m=(idx-np.arange(len(qs))).max()
        mx=max(mx,m*tau/r)
    print('tau=%g #S=%d #S*tau=%.3f largest gap of q in S / tau=%.3f  max local count*tau/r=%.2f'%(tau,S.sum(),S.sum()*tau,gaps/tau,mx))
