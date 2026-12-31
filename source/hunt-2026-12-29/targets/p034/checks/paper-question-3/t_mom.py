"""(1) Lemma 6.2 / Lemma 6.3: exact-in-z, Monte-Carlo-in-u test of the coefficients of sigma and of the main integral.
(2) Section 7.4 end to end in finite groups, incl. gamma with 2 gamma in Gamma_1 (then the terms e_i=+1 and -1 add up)."""
import numpy as np, itertools, math
rng=np.random.default_rng(4)
psi=lambda u: u/np.maximum(1,np.abs(u))
print('(1) Lemma 6.2: max over |I0|<=2 and small n of 2^-|I0| |int|, times sqrt k; min_j int min(|S|,|S|^2)')
for k in (2,3,4,6,8,12,16,24):
    N=200000
    u=np.exp(2j*np.pi*rng.random((N,k)))
    eps=np.exp(2j*np.pi*np.outer(np.arange(1,k+1),np.arange(1,k+1))/k)
    S=u@eps.T/np.sqrt(k); P=psi(S)
    best=0
    for j in range(k):
        c=np.abs((np.conj(u)*P[:,[j]]).mean(0)).max()/2; best=max(best,c)
    for j in range(k):
        for jj in range(j+1,k):
            f=P[:,j]*np.conj(P[:,jj]); g=P[:,j]*P[:,jj]
            best=max(best,abs(f.mean())/4,abs(g.mean())/4)
            if jj==j+1:
                w=(np.conj(u).T@(f[:,None]*u))/N; best=max(best,np.abs(w).max()/4)
                w=(np.conj(u).T@(g[:,None]*np.conj(u)))/N; best=max(best,np.abs(w).max()/4)
    I=np.minimum(np.abs(S),np.abs(S)**2).mean(0)
    print('k=%2d  max coefficient %.4f  (x sqrt k: %.3f)   min_j int min = %.3f (needed >=1/4)'%(k,best,best*np.sqrt(k),I.min()))

print('(2) Section 7.4')
def group(mods): return np.array(list(itertools.product(*[range(n) for n in mods])))
def chars(X,g,mods): return np.exp(2j*np.pi*(X@(np.array(g)/np.array(mods))))
def test(name,mods,gam,G1,Hs,rng):
    X=group(mods); n=len(X); d=len(Hs[0])
    # check quasi-independence modulo Gamma_1
    G1set=set(map(tuple,G1))
    for e in itertools.product((-1,0,1),repeat=len(gam)):
        s=tuple(np.array(e)@np.array(gam)%np.array(mods))
        assert not(any(e) and s in G1set),name
    eps=[np.exp(2j*np.pi*rng.random(d)) for _ in gam]
    S=[sum(e*chars(X,h,mods) for e,h in zip(ee,H))/np.sqrt(d) for ee,H in zip(eps,Hs)]
    g=[chars(X,a,mods) for a in gam]
    mean=0; T=8; minPi=9; maxc=0; ints=[]
    ts=list(itertools.product(np.exp(2j*np.pi*np.arange(T)/T),repeat=len(gam)))
    for t in ts:
        Pi=np.ones(n)
        for ti,gi,Si in zip(t,g,S): Pi=Pi*(1+.5*np.real(ti*gi*psi(Si)))
        p=np.sqrt(d)*sum(ti*gi*Si for ti,gi,Si in zip(t,g,S))
        minPi=min(minPi,Pi.min()); ints.append(Pi.mean()); mean+=(p*Pi).mean()/len(ts)
        F=np.abs(np.fft.fftn(Pi.reshape(mods)))/n; F[(0,)*len(mods)]=0; maxc=max(maxc,F.max())
    want=np.sqrt(d)/4*sum(np.minimum(abs(s),abs(s)**2).mean() for s in S)
    print('%-34s d=%d |I|=%d: min Pi=%.3f, int Pi in [%.6f,%.6f], mean int p Pi=%.5f, formula %.5f (>= %.5f), max coeff %.3f'%(name,d,len(gam),minPi,min(ints),max(ints),mean.real,want,np.sqrt(d)*len(gam)/16,maxc))
    assert abs(mean-want)<1e-9 and minPi>=-1e-12 and max(abs(np.array(ints)-1))<1e-9
# F_2^n : Gamma_1 = first r coordinates, gamma = further unit vectors; 2 gamma = 0 in Gamma_1
def E(n,i,c=1): v=[0]*n; v[i]=c; return v
n=12; mods=(2,)*n; r=10; G1=[list(x)+[0]*(n-r) for x in itertools.product((0,1),repeat=r)]
H1=[E(n,i) for i in range(5)]; H2=[[ (a+b)%2 for a,b in zip(E(n,i),E(n,(i+1)%5+5))] for i in range(5)]
test('F_2^12, 2gamma=0',mods,[E(n,10),E(n,11)],G1,[H1,H2],rng)
# Z_4 x F_2^r with gamma of order 4, 2 gamma in Gamma_1
r=8; mods=(4,4)+(2,)*r; G1=[[2*a,2*b]+list(x) for a in (0,1) for b in (0,1) for x in itertools.product((0,1),repeat=r)]
nn=2+r
H1=[E(nn,2+i) for i in range(4)]; H2=[[(a+b) for a,b in zip(E(nn,2+i),E(nn,6+i))] for i in range(4)]
test('Z_4^2 x F_2^8, 2gamma in Gamma_1',mods,[E(nn,0),E(nn,1)],G1,[H1,H2],rng)
mods=(3,3)+(3,)*6; nn=8; G1=[[0,0]+list(x) for x in itertools.product((0,1,2),repeat=6)]
H1=[E(nn,2+i) for i in range(3)]; H2=[[(a+b)%3 for a,b in zip(E(nn,2+i),E(nn,5+i))] for i in range(3)]
test('Z_3^8',mods,[E(nn,0),E(nn,1)],G1,[H1,H2],rng)
mods=(8,)+(2,)*9; nn=10; G1=[[2*a]+list(x) for a in range(4) for x in itertools.product((0,1),repeat=9)]
H1=[E(nn,1+i) for i in range(8)]
test('Z_8 x F_2^9, one index',mods,[E(nn,0)],G1,[H1],rng)
