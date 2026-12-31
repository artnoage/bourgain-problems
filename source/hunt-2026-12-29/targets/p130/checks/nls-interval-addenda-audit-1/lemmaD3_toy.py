# Toy illustration of Lemma D.3 for the first generating function F_(1) (cubic term), odd points, Gaussian mixture.
# displacement of u_n in first order: G^D_n = sum_{a+a'-c=n, n not in {a,a'}} u_a u_a' conj(u_c)/(n^2+c^2-a^2-a'^2)
# compare with S* A^{1/2} tau_n a_n^{1/2}, tau_n from (D.9), S*=max(1,max_l s_l l^{-0.1}) (this is the factor A^{-eps} in varpi^2=4A^{1-eps});
# the ratio must be bounded by a constant which depends on L only (not on s).
import numpy as np
rng=np.random.default_rng(3)
N=48; A=1.0                       # A scales out: G^D ~ A^{3/2}, A^{1/2} tau a^{1/2} ~ A^{3/2}
modes=np.arange(-N,N+1)
def run(L,trials=300,extreme=False,EXPO=(-4,-3,2)):
    j=np.arange(1,N+1); abar=np.exp(-L(np.log(j)))
    best=0; bestold=0; arg=None
    for t in range(trials):
        S=rng.gamma(2.0,1.0,N); U=1-rng.random(N); i=np.floor(-np.log2(U)); s=S*2.0**(-i); V=np.where(U*2.0**i<=.5,1.0,U*2.0**i)
        if extreme:                # make single s_j extremely small or large
            k=rng.integers(0,N,6); s[k]*=10.0**rng.choice(EXPO,6)
        q=np.sqrt(abar*s*V)*np.exp(2j*np.pi*rng.random(N))
        u=np.zeros(2*N+1,complex); u[N+1:]=q/(np.sqrt(2)*1j); u[:N]=-u[N+1:][::-1]
        ss=np.concatenate([[np.nan],s])
        for n in range(1,N//2+1):
            tau=0
            for d in range(-N//2,N//2+1):
                if d==-n: continue
                tau+=max(1,abs(d))**-10.*(1+2*np.sqrt(ss[abs(n+d)]/ss[n]))
            tau/=n
            aa,ap=np.meshgrid(modes,modes,indexing='ij'); c=aa+ap-n
            ok=(np.abs(c)<=N)&(aa!=n)&(ap!=n)
            D=(n*n+c*c-aa*aa-ap*ap)[ok]
            g=np.sum(u[aa[ok]+N]*u[ap[ok]+N]*np.conj(u[c[ok]+N])/D)
            Ss=max(1,np.max(s*np.arange(1,N+1)**-.1)); g=g/Ss
            r=abs(g)/(tau*np.sqrt(abar[n-1]*s[n-1])/np.sqrt(2)); r0=abs(g)/(np.sqrt(abar[n-1]*s[n-1])/np.sqrt(2)/n)
            if r>best: best,arg=r,n
            bestold=max(bestold,r0)
    return best,arg,bestold
for name,L in (('L=6t',lambda t:6*t),('L=9t',lambda t:9*t),("L'=6(1+t)^.5",lambda t:4*((1+t)**1.5-1))):
    b=run(L); print('%-14s s from the mixture            : max displacement/(S* tau_n a_n^1/2) = %8.2f (at n=%d);  with 1/n in place of tau_n: %10.3g'%(name,*b))
    for E in ((-4,-3,2),(-8,-6,-4,4,6),(-14,-12,-10,8,10,12)):
        b=run(L,extreme=True,EXPO=E); print('%-14s s_j*10^e, e in %-16s : max displacement/(S* tau_n a_n^1/2) = %8.2f (at n=%d);  with 1/n in place of tau_n: %10.3g'%(name,str(E)[:16],*b))
