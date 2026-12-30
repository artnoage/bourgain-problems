# Brute-force test of the combinatorial Lemma 6.2 (outside my part, cheap). Random and extremal data (b_k,e_k,r_k) for x and y.
# Checks n' <= 37(G+L_N)+12(j0+A)+|W0| with A=max(b_1-j0, bhat_1-j0), as extracted from the proof, and the individual counting claims.
import random
random.seed(1)
def data(j0,j1,mode):
    K=[]; b=j0+random.choice([0,0,1,2,random.randint(0,max(0,(j1-j0)//8))]); prevb=None
    r=random.randint(0,b) if mode!=2 else random.choice([0,b])
    while True:
        L=random.choice([1,2,3,5,8,random.randint(1,max(1,(j1-j0)//2))])
        e=min(j1,b+L); K.append((b,e,r))
        if e>=j1: break
        nb=e+1+random.choice([0,0,0,1,2])
        if nb>j1: break
        # r_k in (b_{k-1}, b_k]
        lo=b+1; hi=nb
        if mode==0: r=random.randint(lo,hi)
        elif mode==1: r=lo
        else: r=random.choice([lo,hi,random.randint(lo,hi)])
        b=nb
    return K
def types(K,j0,j1):
    t=['N']*(j1-j0)   # step j -> (j,j+1), index j-j0
    n=len(K)
    for k,(b,e,r) in enumerate(K):
        end=min(e,K[k+1][2]) if k+1<n else e
        for j in range(b,end): t[j-j0]=('S',k)
        if k>=1 and r<=K[k-1][1]:
            for j in range(r,K[k-1][1]+1): 
                assert t[j-j0]=='N',(K,k,j)
                t[j-j0]=('D',k)
    return t
worst=0; cnt=0
for trial in range(300000):
    n=random.choice([20,40,80,160]); j0=random.randint(1,max(1,n//16)); j1=n-j0; r0=random.choice([0,1,2,j0])
    r0=min(r0,j0)
    Kx=data(j0,j1,random.randint(0,2)); Ky=data(j0,j1,random.randint(0,2))
    tx=types(Kx,j0,j1); tyh=types(Ky,j0,j1)
    # reflect: y-step (j,j+1) in block levels corresponds to yhat-step (n-j-1,n-j)
    ty=[tyh[(n-j-1)-j0] for j in range(j0,j1)]
    # windows: maximal intervals between end points of the constant-type intervals of x and of y
    cuts={j0,j1}
    def ends(t):
        s=set()
        for i in range(1,len(t)):
            if t[i]!=t[i-1]: s.add(j0+i)
        return s
    cuts|=ends(tx)|ends(ty)
    c=sorted(cuts); G=0;LN=0;bad=0;W0=0
    for i,i2 in zip(c[:-1],c[1:]):
        w=i2-i; a=tx[i-j0]; bb=ty[i-j0]
        if a=='N' or bb=='N': LN+=w; continue
        if a[0]=='D' or bb[0]=='D': G+=w; continue
        k=a[1]; l=bb[1]; rk=Kx[k][2]; rl=Ky[l][2]
        cand=[0]
        if rk>=r0: cand.append(w-(i-rk))
        if rl>=r0: cand.append(w-(n-rl-i2))
        g=max(cand)/4
        if g>=w/8: G+=w
        else:
            bad+=w
            if rk<r0 and rl<r0:
                assert W0==0 and k==0 and l==0; W0=w
    A=max(Kx[0][0]-j0,Ky[0][0]-j0)
    np_=j1-j0
    assert np_==G+LN+bad
    lhs=np_-W0; rhs=37*(G+LN)+12*(j0+A)
    assert lhs<=rhs,(n,j0,r0,Kx,Ky,G,LN,bad,W0)
    # sharpness: how large can (bad-W0)/(G+LN+j0+A) be?
    worst=max(worst,(bad-W0)/(G+LN+j0+A)); cnt+=1
print('trials',cnt,' no violation; largest (bad-|W0|)/(G+L_N+j0+A) =',round(worst,3))
