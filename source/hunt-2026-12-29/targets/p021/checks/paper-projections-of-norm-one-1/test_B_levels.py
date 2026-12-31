# Own proof of (B), weight form, with several levels of the weight Delta (Section 5.3 of AUDIT-PAPER-PROJECTIONS-OF-NORM-ONE-1.md), small parameters:
# checks |phi_i|+|psi_i|<=1 and looks at the weighted losses. nu0 = number of residue classes, K = ratio of the levels, N = factor in q.
import numpy as np
rng=np.random.default_rng(5)
G=2**14
def hilb(x):
    F=np.fft.fft(x);k=np.fft.fftfreq(G,1/G)
    return np.real(np.fft.ifft(-1j*np.sign(k)*F))
def run(n,K,N,nu0,theta=0.75,levels=4):
    lab=np.repeat(rng.integers(0,n,G//4),4)
    lev=np.zeros(G,int)
    for k in range(1,levels):                       # |Lambda_k| about K^{-k}/levels, unions of random short arcs
        m=max(1,int(G/4/levels*K**(-k)))
        idx=rng.choice(G//4,m,replace=False)
        for r in idx: lev[4*r:4*r+4]=k
    Delta=float(K)**lev
    B=[]
    for k in range(levels):
        b=np.where(lev>=k+nu0,float(K)**(theta*(lev-k)),0.0); B.append(b+1j*hilb(b))
    lossphi=0; psi_tot=0; mx=0
    gamma=1/(nu0*2**nu0)
    for i in range(n):
        A=(lab==i); ph_c=[]; ps_c=[]
        for c in range(nu0):
            ph=np.zeros(G,complex); pr=np.ones(G,complex)
            for k in range(c,levels,nu0):
                a=(A&(lev==k)).astype(float)
                if a.sum()==0: q=np.zeros(G,complex)
                else: q=N*(a+1j*hilb(a))
                p=np.sqrt(q)/np.sqrt(1+B[k]); w=p/(1+p)
                ph=ph+w**2*pr; pr=pr*(1-w)**2
            ph_c.append(ph); ps_c.append(pr)
        P=np.ones(G,complex)
        for ph in ph_c: P=P*(1-ph)
        phi=gamma*(1-P); psi=sum(ps_c)/nu0
        mx=max(mx,np.max(abs(phi)+abs(psi)))
        lossphi+=np.mean(A*abs(gamma-phi)*Delta)/gamma; psi_tot+=np.mean(abs(1-psi)*Delta)
    return mx,lossphi,psi_tot/n,np.mean(Delta),[int((lev==k).sum()) for k in range(levels)]
for n,K,N,nu0 in ((200,8,100,1),(200,8,100,2),(800,8,100,2),(200,8,1000,2),(200,8,100,3)):
    mx,l,ps,D,lv=run(n,K,N,nu0)
    print(f"n={n:4d} K={K} N={N:5d} classes={nu0}: sup(|phi|+|psi|)={mx:.4f}  sum int_Ai|gamma-phi_i|Delta/gamma={l:.3f}  sum int|1-psi_i|Delta/n={ps:.3f}  int Delta={D:.2f} levels={lv}")
