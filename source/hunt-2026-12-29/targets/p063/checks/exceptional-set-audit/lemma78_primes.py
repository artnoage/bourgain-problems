# Lemma 7 / Lemma 8 on the circle Z_M (M a multiple of q*p*p'*D).  gamma(y)=Gamma(q y), Gamma from squares mod p, character t=k/r (k=r t).
# beta_{l-1}=b_c on the cell c (n cells). resonant: q b_c in Z ; spread: q b_c = v_c/p' mod 1 , v_c=c^2 mod p'.
# N_l computed from below by alternating maximisation (random starts and the test functions of Lemma 8).
import numpy as np, sys
rng=np.random.default_rng(5)
def run(p,pp,mode,t=1,D=2,starts=3,iters=60,verbose=True):
    n=pp; q=2*n; M=q*p*pp*D; pq=p*q
    ar=np.arange(M)
    V=(np.arange(p)**2)%p
    lam=np.exp(2j*np.pi*t*V/p); mu=lam.mean(); Gam=lam-mu
    sig=np.sqrt((abs(Gam)**2).mean())
    eta=max(abs((lam[(np.arange(p)+j)%p]*lam.conj()).mean()-abs(mu)**2) for j in range(1,p))
    gy=Gam[(ar*pq//M)%p]                     # Gamma(q y)
    vc=(np.arange(n)**2)%pp
    if mode=='resonant': b=(vc*(M//q))%M      # q b in Z
    else: b=(vc*(M//(q*pp))+ (vc*7%n)*(M//q))%M   # q b = v/p' mod 1
    cells=ar*n//M
    # kappa_l(1): sup_theta measure{ |q b - theta|<=1/p }
    ph=(b*q%M)/M; kap=0
    for th in np.concatenate([ph,ph+1/p,ph-1/p,ph+.5/p]):
        d=abs((ph-th+.5)%1-.5); v=(d<=1/p+1e-12).mean()
        if v>kap+1e-12: kap=v; theta=th
    ups=4*np.sqrt(n/q)+np.sqrt(eta+3*kap)   # Lemma 7 (|w|=1)
    main=np.sqrt(eta+3*kap)
    G=[np.fft.fft(np.where(cells==c,gy,0)) for c in range(n)]
    nrm=lambda u:np.sqrt((abs(u)**2).mean())
    # T(f,g)(x)=E_y gy f(x+y+b) g(x+y): correlation: sum_c  corr(K_c , F_c), F_c(u)=f(u+b_c)g(u)
    def T(f,g):
        S=np.zeros(M,complex)
        for c in range(n): S+=np.fft.fft(np.roll(f,-b[c])*g)*np.roll(G[c][::-1],1)
        return np.fft.ifft(S)/M
    def dual_g(f,h):    # g(z) coefficient: E_y gy(y) f(z+b)h(z-y)= sum_c f(z+b_c) (K_c*h)(z)
        H=np.fft.fft(h); s=np.zeros(M,complex)
        for c in range(n): s+=np.roll(f,-b[c])*np.fft.ifft(G[c]*H)/M
        return s
    def dual_f(g,h):
        H=np.fft.fft(h); s=np.zeros(M,complex)
        for c in range(n): s+=np.roll(g*np.fft.ifft(G[c]*H)/M,b[c])
        return s
    def climb(f,h):
        v=0
        for it in range(iters):
            g=dual_g(f,h).conj(); g/=nrm(g)
            f=dual_f(g,h).conj(); f/=nrm(f)
            h=T(f,g).conj(); vn=nrm(h); h/=vn
            if vn<v*(1+1e-6) and it>10: v=vn;break
            v=vn
        return v
    # Lemma 8 test functions, theta = best arc
    best=0;val8=0
    DD=D*pp
    qz=(ar*q%M)/M
    for D8 in [1,2,4]:
        if DD%D8: continue
        g=(qz<1/(D8*p)-1e-12)*1.0; f=(abs((qz-theta+.5)%1-.5)<=2/p+1e-12)*1.0
        h=gy[(-ar)%M].conj()
        val=abs((dual_g(f,h)*g).mean())/(nrm(f)*nrm(g)*nrm(h)); val8=max(val8,val)
        best=max(best,climb(f+0j,h+0j))
    for _ in range(starts):
        best=max(best,climb(rng.normal(size=M)+1j*rng.normal(size=M),rng.normal(size=M)+1j*rng.normal(size=M)))
    print(f"p={p:3d} p'={pp:3d} {mode:9s} t={t:<4} M={M:7d} sigma={sig:.3f} eta={eta:.3f} (eta*sqrt p/log^2 p={eta*p**.5/np.log(p)**2:.2f}) kappa={kap:.3f} | N_l>= {best:.4f} (Lemma 8 functions give {val8:.4f}) | sqrt(eta+3kappa)={main:.3f}, Lemma 7 bound {ups:.3f} | ok={best<=ups} main_ok={best<=main}",flush=True)
if __name__=='__main__':
    for p,pp in [(3,3),(5,5),(7,7),(11,11),(13,11),(17,17),(23,23),(31,29)]:
        for mode in ['resonant','spread']:
            run(p,pp,mode,1,D=2 if p<20 else 1)
    for t in [.5,1.5,2,3,5.5]:
        for mode in ['resonant','spread']: run(13,13,mode,t,D=2)
