"""Step D(1),(2), pure arithmetic, m = 1,2,3 old fast variables, N_j = N_1^j, N_1 >= 16(L+1), exact integers.
(i) (n,k) -> n+N.k injective on |n|,|k|<=L ; (ii) if n+N.k = nt+N.kt with |nt|,|kt|<=L and (n,k)!=(nt,kt) then |(n,k)| >= N_1/4-L :
all n' of the low box are inverted over the whole box |(n,k)| < N_1/4-L ; (iii) |N.d| >= N_1/2 for 0<|d|<=N_1/4 ; (iv) smallest |(n,k)| of a real collision."""
import numpy as np, itertools
def box(B,m): r=np.arange(-B,B+1); return np.stack(np.meshgrid(*[r]*(m+1),indexing='ij'),-1).reshape(-1,m+1)
for m,N1,L in ((1,81,4),(1,243,14),(1,729,44),(2,81,4),(2,243,14),(3,81,4)):
    N=np.array([1]+[N1**j for j in range(1,m+1)],dtype=np.int64); low=box(L,m); s=low@N; assert len(np.unique(s))==len(s)
    B=int(np.ceil(N1/4-L))-1; B2=B if (2*B+1)**(m+1)<6e7 else L*2; big=box(B2,m); v=big@N; hit=np.isin(v,s); inl=(np.abs(big).max(1)<=L); assert (hit==inl).all()
    D=N1//4 if m<3 else 20; d=box(D,m-1) if m>1 else np.arange(-D,D+1)[:,None]; Nd=np.abs(d@N[1:]); nz=np.abs(d).max(1)>0; assert (2*Nd[nz]>=N1).all()
    # real collisions: k-kt = d != 0, n = nt - N.d ; minimise max(|n|,|k|)
    best=min(max(abs(int(nt)-int(N[1:]@np.array(dd))),max(abs(int(a)+int(b)) for a,b in zip(kt,dd))) for nt in (-L,0,L) for kt in itertools.product((-L,0,L),repeat=m) for dd in itertools.product(range(-2,3),repeat=m) if any(dd))
    print(f'm={m} N1={N1} L={L}: injective, no collision for |(n,k)|<={B2} (bound N1/4-L={N1/4-L}); min |N.d|/N1 = {Nd[nz].min()/N1:.3f}; smallest real collision found at |(n,k)|={best}')
