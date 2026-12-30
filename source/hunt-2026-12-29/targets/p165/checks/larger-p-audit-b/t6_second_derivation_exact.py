# Exact (Gaussian rational) check of the coupling step in my second derivation of (2.5):
# for N'>=4N :  [Q_N,a] w_{N'} = Q_N [P_{<=3N'/8}, a] w_{N'} ;  for N<=R/2 : [Q_N,a] w_> = Q_N [P_{<=3R/4}, a] w_> ; same with b, conj(w).
s=open('t1_identities_exact.py').read(); s=s[:s.index("ok=0")]
exec(s)
N0=2; R=16; Ns=[2,4,8,16]; cnt=0
for trial in range(4):
    w=rnd(40); a=rnd(30,real=True); b=rnd(30)
    com=lambda S,c,f: add(S(mul(c,f)),mul(c,S(f)),C(-1))
    wbig=add(w,P(R,w),C(-1))
    tot=wbig
    for M in Ns: tot=add(tot,Q(M,w,N0))
    assert same(tot,w)
    for N in Ns:
        q=lambda f: Q(N,f,N0)
        for M in Ns:
            if M>=4*N:
                pt=lambda f: P(Fr(3*M,8),f)
                for c,f in ((a,Q(M,w,N0)),(b,conj(Q(M,w,N0)))):
                    assert not pt(f) and same(com(q,c,f),q(com(pt,c,f))); cnt+=1
        if N<=R//2:
            pt=lambda f: P(Fr(3*R,4),f)
            for c,f in ((a,wbig),(b,conj(wbig))):
                assert not pt(f) and same(com(q,c,f),q(com(pt,c,f))); cnt+=1
print('coupling identity of the second derivation: exact in',cnt,'cases')
# covering used in "the limit is in Y_p": every [s,s+tau/2] in [-T,T] lies in some [t_j,t_j+tau], t_j=j tau/2, -T<=t_j<=T-tau
import random
for T in (1,2,3):
    for m in (1,2,3,7):
        tau=Fr(1,m); J=[Fr(j)*tau/2 for j in range(-2*T*m,2*T*m-1)]
        assert J[0]==-T and J[-1]==T-tau
        for _ in range(3000):
            s=-T+Fr(random.randint(0,10**6),10**6)*(2*T-tau/2)
            assert any(t<=s and s+tau/2<=t+tau for t in J)
        for s in J+[T-tau/2,-T,T-Fr(3,4)*tau]:
            if -T<=s<=T-tau/2: assert any(t<=s and s+tau/2<=t+tau for t in J)
print('covering by the intervals [t_j,t_j+tau]: ok')
