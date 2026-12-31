# (i) exact arithmetic: the explicit isomorphism u: l_oo^{q-1} -> h_q = {x in l_oo^q : sum x_i = 0}
# (ii) 6.4: E_A in L^1(G), G = Z_N, A = complement of a subgroup of index q: isomorphism with l_1^{|A|} obtained by duality
from fractions import Fraction as F
import numpy as np
def rowsum(M): return max(sum(abs(x) for x in r) for r in M)
def mul(A,B): return [[sum(a*b for a,b in zip(r,c)) for c in zip(*B)] for r in A]
worst=0
for q in list(range(3,41))+[60,100]:
    al=1+F(2,q-1); n=q-1
    U=[[(1 if i==j else 0)-al*F(1,n) for j in range(n)] for i in range(n)]+[[F(2,n)]*n]          # q x (q-1)
    V=[[(1 if i==j else 0) for j in range(n)]+[al/2] for i in range(n)]                         # (q-1) x q, inverse on h_q
    assert all(sum(U[i][j] for i in range(q))==0 for j in range(n))
    I=mul(V,U); assert all(I[i][j]==(1 if i==j else 0) for i in range(n) for j in range(n))
    a,b=rowsum(U),rowsum(V)          # norm of U exactly; rowsum(V) is an upper bound for the norm of the restriction to h_q
    assert a<=2+F(2,q-1) and b<=F(3,2)+F(1,q-1) and a*b<=6
    worst=max(worst,a*b)
print("explicit isomorphism l_oo^{q-1} -> h_q, exact arithmetic, q=3..40,60,100: V U = 1, sum = 0, max ||U|| ||V|| =",worst,"; q=100:",float(a*b))
# (ii)
for q in (3,4,8,16):
    for N in (q*8,q*32,q*64):
        h=N//q   # E_A = functions on Z_N with sum 0 over every coset of the subgroup of order q (= hZ_N)
        idx=np.array([[(r+h*i)%N for i in range(q)] for r in range(h)])
        al=1+2/(q-1); n=q-1
        U=np.vstack([np.eye(n)-al/n*np.ones((n,n)),2/n*np.ones((1,n))]); V=np.hstack([np.eye(n),al/2*np.ones((n,1))])
        PH=np.zeros((N,N))
        for r in range(h): PH[np.ix_(idx[r],idx[r])]=1/q
        P=np.eye(N)-PH
        BU=np.zeros((N,h*n)); BV=np.zeros((h*n,N))
        for r in range(h):
            BU[np.ix_(idx[r],range(r*n,r*n+n))]=U; BV[np.ix_(range(r*n,r*n+n),idx[r])]=V
        # F = E_A with sup norm = BU(l_oo). dual pairing <f,g> = mean f g. E (L^1) -> l_1 : f -> BU^T f ; inverse: P^T BV^T
        T=BU.T; S=P@BV.T
        assert np.allclose(T@S,np.eye(h*n)) and np.allclose(S@(T@P),P)
        # norms l_1 -> l_1 = maximal column sums; T restricted to E is bounded by the norm of T on l_1^N
        nT=np.abs(T).sum(0).max(); nS=np.abs(S).sum(0).max(); nP=np.abs(P).sum(0).max()
        print(f"q={q:3d} |G|={N:5d}: ||P_A|| on L^1 = {nP:.4f} (2-2/q = {2-2/q:.4f}); d(E, l_1^n) <= {nT*nS:.3f} <= ||P|| ||U|| ||V|| = {nP*(1+al)*(1+al/2):.3f}")
