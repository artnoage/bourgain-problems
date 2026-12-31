#!/usr/bin/env python3
"""Family computed by hand (report, Section 6): sigma in Gamma of order 2, H = ker(sigma), nu = p * uniform on H + (1-p) * uniform on G-H, p >= 1/2.
n=|S'|, m = number of cosets of {0,sigma} which meet S'.   Theta(S') = log n if p n <= m,  p log(m/p)+(1-p) log((n-m)/(1-p)) if p n > m.
(1) comparison with Theta* from the rank function;  (2) for p n > m: ||Pi_T a||^2 - int int k conj(a) a <= p min(r1,1) + (1-p) min(r2,1) <= gamma/log 2."""
src=open('given_nu.py').read().replace("\nmain()\n","\n"); exec(compile(src,'g','exec'))
rng=random.Random(5); bad=0; cnt=0; two=0; worst=mp.mpf(-9); worst2=mp.mpf(-9)
for mod in [(2,2),(4,),(6,),(2,4),(8,),(2,5),(12,),(2,6)]:
    G=Group(mod); n=G.n; sig=[c for c in range(1,n) if G.add[c][c]==0]
    for _ in range(40):
        s=rng.choice(sig); p=Fr(rng.randrange(50,99),100); half=Fr(n,2); H=[x for x in range(n) if G.e[s][x]==0]; nu=[p/half if x in H else (1-p)/half for x in range(n)]
        S1=set(rng.sample(range(n),rng.randrange(1,n+1))); cl=lambda S:{frozenset((c,G.add[c][s])) for c in S}
        def th(S):
            N=len(S); m=len(cl(S)); return (mp.log(N),1) if p*N<=m else (F(p)*mp.log(F(m/p))+F(1-p)*mp.log(F((N-m)/(1-p))),2)
        t,case=th(S1); cnt+=1; two+=case==2; d=abs(t-theta(chain(G,S1,nu))); bad+= d>mp.mpf(10)**-40
        if case==1: continue
        T0={0}|{rng.randrange(n) for _ in range(rng.choice((1,2)))}; S={G.add[a][b] for a in S1 for b in T0}; T=[c for c in range(n) if all(G.add[a][c] in S for a in S1)]
        U=cl(S1); U2=[c for c in U if c<=S1]; V=cl(S); V2=[c for c in V if c<=S]; gam=th(S)[0]-t
        r1=Fr(len(V),len(U))-1; r2=Fr(len(V2),len(U2))-1; bound=p*min(r1,1)+(1-p)*min(r2,1)
        # k from the formula
        nf=np.array([float(v) for v in nu]); inH=np.array([x in H for x in range(n)]); ch=lambda c:np.array([G.cr[G.e[c][x]] for x in range(n)])
        D1=sum(np.outer(ch(min(c)),ch(min(c)).conj()) for c in U); D2=sum(np.outer(ch(min(c)),ch(min(c)).conj()) for c in U2)
        k=np.zeros((n,n)); a=np.ix_(inH,inH); b=np.ix_(~inH,~inH); k[a]=np.abs(D1[a])**2/len(U)/float(p); k[b]=np.abs(D2[b])**2/len(U2)/float(1-p)
        assert np.allclose(k@nf,1) and np.allclose(k,k.T)
        A=np.array([ch(c) for c in T]).T*np.sqrt(nf)[:,None]; u,sv,_=np.linalg.svd(A,full_matrices=False); u=u[:,sv>1e-9]; B=np.sqrt(np.outer(nf,nf))*(u@u.conj().T)-np.outer(nf,nf)*k
        mu=max(0,-np.linalg.eigvalsh((B+B.conj().T)/2)[0])+1e-12; best=-9
        for tr in range(40):
            z=np.exp(2j*np.pi*nprng.random(n)) if tr%2 else nprng.choice([1,-1,1j,-1j],size=n)
            for _ in range(400):
                y=B@z+mu*z; z2=y/np.maximum(np.abs(y),1e-300)
                if np.abs(z2-z).max()<1e-13: break
                z=z2
            best=max(best,float(np.real(np.vdot(z,B@z))))
        assert best<=float(bound)+1e-11 and float(bound)<=float(gam)/math.log(2)+1e-12
        if bound>0: worst=max(worst,best/float(bound)); worst2=max(worst2,best/float(gam))
print("sets",cnt,"with two levels",two,"formula for Theta wrong in",bad,"cases; largest (||Pi a||^2-I)/(int min(r,1)) =",mp.nstr(worst,6),", /gamma =",mp.nstr(worst2,6))
