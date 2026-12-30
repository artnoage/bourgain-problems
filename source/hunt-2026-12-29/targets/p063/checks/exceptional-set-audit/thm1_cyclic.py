# Theorem 1 in the cyclic model Z_M: Lambda(f,g,h)=E_{y,z} w(y) f(z+b(y)) g(z) h(z-y), norms: normalized L^2, freq side counting.
# N_{B,W}(a) by alternating maximisation (LOWER bounds); test |Lambda|<= sqrt3 ( sum_l ||h_l||^2 )^.5 ( sum_k |fhat|^2 sum_l N_l(floor(k/W_l))^2 )^.5
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
M=128; ar=np.arange(M)
fr=np.where(ar<M//2,ar,ar-M)                 # signed frequencies
FT=lambda u:np.fft.fft(u)/M                  # hat u(k)=E u(x)e(-kx/M)
IFT=lambda U:np.fft.ifft(U)*M
nrm=lambda u:np.sqrt(np.mean(abs(u)**2))
class Form:
    def __init__(s,w,b):
        s.w=w;s.b=b
        z,y=np.meshgrid(ar,ar,indexing='ij')
        s.i1=(z+b[y])%M; s.i2=(z-y)%M           # for g-update
        s.i3=(z-b[y])%M; s.i4=(z-b[y]-y)%M      # for f-update
        s.i5=(z+y+b[y])%M; s.i6=(z+y)%M         # for h-update (z plays x)
    def gdual(s,f,h): return (s.w[None,:]*f[s.i1]*h[s.i2]).mean(1)
    def fdual(s,g,h): return (s.w[None,:]*g[s.i3]*h[s.i4]).mean(1)
    def hdual(s,f,g): return (s.w[None,:]*f[s.i5]*g[s.i6]).mean(1)
def proj(u,mask): return IFT(FT(u)*mask)
def maximise(F,mf,mh,starts=4,iters=60):
    best=0;arg=None
    for _ in range(starts):
        f=proj(rng.normal(size=M)+1j*rng.normal(size=M),mf); h=proj(rng.normal(size=M)+1j*rng.normal(size=M),mh)
        f/=nrm(f);h/=nrm(h); v=0
        for it in range(iters):
            g=np.conj(F.gdual(f,h)); ng=nrm(g)
            if ng<1e-14: break
            g/=ng
            f=proj(np.conj(F.fdual(g,h)),mf); f/=max(nrm(f),1e-300)
            h=proj(np.conj(F.hdual(f,g)),mh); vn=nrm(h); h/=max(vn,1e-300)
            if vn<v*(1+1e-7) and it>15: v=vn;break
            v=vn
        if v>best: best=v;arg=(f,g,h)
    return best,arg
def test(name,w,b,N=4):
    F=Form(w,b)
    blocks=[];l=int(np.log2(N))
    while 2**(l+1)<=M//2:
        B=(abs(fr)>=2**l)&(abs(fr)<2**(l+1)); blocks.append((B,2**(l+1))); l+=1
    mh=np.zeros(M);
    for B,W in blocks: mh=mh+B
    S=np.zeros(M)
    for B,W in blocks:
        for a in range(M//W):
            mf=np.zeros(M); mf[a*W:(a+1)*W]=1
            v,_=maximise(F,mf,B*1.0,starts=3,iters=60)
            S[a*W:(a+1)*W]+=v*v
    v,(f,g,h)=maximise(F,np.ones(M),mh,starts=6,iters=200)
    rhs=np.sqrt((abs(FT(f))**2*S).sum())
    print(f'{name:28s} tail(N={N})>={v:.4f}  l2-sum(f)={rhs:.4f}  sup_kappa={np.sqrt(S.max()):.4f}  ratio tail/l2={v/rhs:.3f}  tail/sup={v/np.sqrt(S.max()):.3f} (Thm 1: <=1.732)  |w|={nrm(w):.3f}')
one=np.ones(M)
test('b=0, w=1_{[0,1/2)}',(ar<M//2)*1.0,0*ar)
test('b random, w=1',one,rng.integers(0,M,M))
test('b random, w random',rng.normal(size=M),rng.integers(0,M,M))
test('b=y (slope)',one,ar.copy())
test('b step 8, w=1',one,rng.integers(0,M,8)[ar//16])
test('b small random {0,1}',one,rng.integers(0,2,M))
q=16;p=8
test('squares/comb q=16,p=8',one,((ar%p)**2%p))
test('rare q=16,p=8',one,((ar%p)==0)*4)
