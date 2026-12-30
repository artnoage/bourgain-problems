# Check of the closing formula, of unitarity, of |kappa'| <= eta_f and of the energy inequality for an open port.
import numpy as np
rng=np.random.default_rng(1)
def strip_adj(L,W):
    N=L*W; A=np.zeros((N,N)); idx=lambda a,b:a*W+(b%W)
    for a in range(L):
        for b in range(W):
            i=idx(a,b)
            for (c,d) in ((a+1,b),(a,b+1)):
                if c<L:
                    j=idx(c,d)
                    if i!=j: A[i,j]=1;A[j,i]=1
    return A
L,W=7,5; N=L*W; A=strip_adj(L,W); E=0.3
worst=0; worst2=0; worst3=0; viol=0
for trial in range(200):
    V=rng.uniform(-2,2,N)
    ports=rng.choice(N,6,replace=False); sig=rng.uniform(0.01,1.5,6); x=ports[0]; sx=sig[0]
    f=rng.uniform(0,1,6)
    def S_of(Vc,plist,slist):
        G=np.linalg.inv(A+np.diag(Vc)-E*np.eye(N)); Y=np.zeros((N,len(plist)))
        for k,(p,s) in enumerate(zip(plist,slist)): Y[p,k]=np.sqrt(s)
        return np.eye(len(plist))+2j*Y.T@G@Y
    def Q(S,f): return 0.5*np.sum(np.abs(S)**2*(f[:,None]-f[None,:])**2)
    Vc=V.astype(complex); 
    for p,s in zip(ports[1:],sig[1:]): Vc[p]-=1j*s
    # open system
    Vo=Vc.copy(); Vo[x]=V[x]-1j*sx
    So=S_of(Vo,ports,sig); worst=max(worst,np.abs(So@So.conj().T-np.eye(6)).max())
    Qo=Q(So,f); Ma=np.sum(np.abs(So[0])**2*(f-f[0])**2)
    # site x removed
    keep=[i for i in range(N) if i!=x]; M=(A+np.diag(Vc)-E*np.eye(N))[np.ix_(keep,keep)]; Gx=np.linalg.inv(M); p=A[keep,x]
    zeta=E+p@Gx@p; field=Gx@p
    pos={i:k for k,i in enumerate(keep)}
    g=np.array([np.sqrt(s)*field[pos[q]] for q,s in zip(ports[1:],sig[1:])])
    fbar=np.sum(np.abs(g)**2*f[1:])/np.sum(np.abs(g)**2); ff=f[1:]-fbar   # |g|^2-weighted mean
    Y=np.zeros((N-1,5)); 
    for k,(q,s) in enumerate(zip(ports[1:],sig[1:])): Y[pos[q],k]=np.sqrt(s)
    Ainf=np.eye(5)+2j*Y.T@Gx@Y
    kap=np.sum(np.conj(Ainf)*np.outer(g*ff,g*ff)); etaf=np.sum(np.abs(g)**2*ff**2); eta=np.sum(np.abs(g)**2)
    worst3=max(worst3,abs(kap)/etaf, abs(zeta.imag-eta)/eta)
    Qinf=Q(Ainf,f[1:])
    v=rng.uniform(-3,3); Vcl=Vc.copy(); Vcl[x]=v; Scl=S_of(Vcl,ports[1:],sig[1:])
    worst2=max(worst2,abs(Q(Scl,f[1:])-(Qinf+4*np.imag(kap/(v-zeta)))))
    q=V[x]-1j*sx-zeta
    lhs=Qinf+4*np.imag(kap/q); 
    if lhs>Qo+1e-10: viol+=1
    assert Ma>=4*sx*etaf/abs(q)**2-1e-9
    fs=f.copy(); fs[0]=fbar; worst2=max(worst2,abs(Q(So,fs)-lhs)); worst3=max(worst3,0)
    # exact Cauchy closing: average over v of Q'(v) equals Psi(xi) <= Q_open
print("unitarity err",worst," closing formula err",worst2," max |kappa|/eta_f (<=1) and rel err of Im zeta=eta:",worst3," violations of open-port inequality",viol)
