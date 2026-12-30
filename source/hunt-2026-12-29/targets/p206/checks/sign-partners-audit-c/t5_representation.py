# T5: exact integer checks for 5.8(1),(2) and for the sums in Section 7.
import itertools, math
from fractions import Fraction as Fr
def smallest(N1,m,D):
    # min |N.d| over d in Z^m, 0<|d|<=D, N_j=N1^j, exact by recursion: minimal |x + N_j d_j + ...|: brute force for m<=3
    best=None; r=range(-D,D+1)
    if m==1: return N1
    N=[N1**j for j in range(1,m+1)]
    for d in itertools.product(*([r]*(m-1))):
        s=sum(a*b for a,b in zip(N,d))
        # best last coordinate
        for e in {max(-D,min(D,-(s//N[-1])+x)) for x in (-1,0,1)}:
            if any(d) or e:
                v=abs(s+N[-1]*e); best=v if best is None else min(best,v)
    return best
for N1,m in ((27,1),(27,2),(27,3),(81,2),(81,3),(243,2)):
    D=N1//4; v=smallest(N1,m,D); print('N_1=%d m=%d: min|N.d|, 0<|d|<=N_1/4, is %d >= N_1/2=%.1f: %s'%(N1,m,v,N1/2,2*v>=N1))
def reps(N1,m,L):
    seen={}; N=[N1**j for j in range(1,m+1)]
    for v in itertools.product(range(-L,L+1),repeat=m+1):
        n=v[0]+sum(a*b for a,b in zip(N,v[1:]))
        if n in seen: return False
        seen[n]=v
    return True
for N1,m in ((81,1),(81,2),(81,3),(243,2)):
    L=N1//16-1; print('N_1=%d m=%d L=%d: representations n+N.k with |n|,|k|<=L unique: %s'%(N1,m,L,reps(N1,m,L)))
# smallest |(n,k)| of a "bad" representation of a number that also has a representation of size <=L
for N1,m,L in ((81,1,4),(81,2,4),(243,1,14)):
    N=[N1**j for j in range(1,m+1)]; low=set()
    for v in itertools.product(range(-L,L+1),repeat=m+1): low.add(v[0]+sum(a*b for a,b in zip(N,v[1:])))
    S=0
    while True:                      # is there (n,k) with L<|(n,k)|=S landing in low ?
        S+=1
        if S<=L: continue
        hit=False
        for k in itertools.product(range(-S,S+1),repeat=m):
            s=sum(a*b for a,b in zip(N,k)); mk=max(map(abs,k))
            ns=range(-S,S+1) if mk==S else (-S,S)
            if any((s+n) in low for n in ns): hit=True; break
        if hit: break
    print('N_1=%d m=%d L=%d: smallest |(n,k)|>L landing on a small representation: %d  (claim >= N_1/4-L = %.2f)'%(N1,m,L,S,N1/4-L))
# Section 7: 2^{l_i} <= 2^{R0+4}(i+1)^2 and the sum of l_i 2^{-l_i}
for R0 in (8,16,24,32):
    ok=True; s=Fr(0); 
    for i in range(1,4000):
        cl=(i).bit_length()  # ceil(log2(i+1))
        assert 2**cl>=i+1>2**(cl-1)
        l=R0+2*cl+2; ok&= 2**l<=2**(R0+4)*(i+1)**2 and Fr(l,2**l)<=Fr(1)*Fr(l,2**(R0+2)*(i+1)**2); s+=Fr(l,2**l)
    tail=sum((R0+4+2*math.log2(i+1))/(i+1)**2 for i in range(1,200000))*2.0**(-R0-2)
    print('R_0=%d: inequalities ok: %s; sum_{i<4000} l_i 2^{-l_i} = %.3e; right-hand side of the text = %.3e'%(R0,ok,float(s),tail))
