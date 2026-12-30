"""f1test.py for fibres I_4 over the circle with four non-real nodes (n = 4): expected v' = +-(v +- 2r) in N-phases, r' = +-(r +- 2v) in G-phases."""
import f1test as f
from f1test import *
import i4
if __name__=='__main__':
    import sys
    rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2]); n=0; cnt=Counter(); tried=0
    while n<N and tried<4000:
        tried+=1; s=i4.solve(rng)
        if s is None: continue
        C,th,ta,tb,marg=s
        if ta=='real' and tb=='real' or marg<0.1: continue
        K=cl.Coin(C); w1=np.exp(1j*th); D=disc_poly(K.q)      # level of the coin normalised to det C = 1, see i4.py
        rts=np.roots(D[4:21][::-1]); far=sorted(abs(rts-w1))[4]
        if far<0.05: continue
        ty=[K.phase_type(w1*np.exp(1j*s_*0.005))[0] for s_ in (-1,1)]
        try: cr,cv,err,D0,D1=test(K,w1,min(0.03,far),ty[0])
        except (ValueError,TypeError) as ex: print('fail',ex); continue
        n+=1; cnt[(tuple(ty),ta+'/'+tb,tuple(abs(cr).round().astype(int).tolist()),tuple(abs(cv).round().astype(int).tolist()))]+=1
        if n<=6: print(ty,ta,tb,'r after = %s, v after = %s (r,v) before, err %.1e; delta_0 before %s after %s'%(cr,cv,err,D0,D1),flush=True)
    print('(types, factors, |r after|, |v after|):',dict(cnt),'tried',tried)
