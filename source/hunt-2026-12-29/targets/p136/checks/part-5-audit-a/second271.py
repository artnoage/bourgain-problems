# Exact test of the STRUCTURE used in my second proof of Lemma 27.1 (no angles, no reals):
# for resonant integer sextuples: (1) products of l(m_k-n_c) over rows and columns are equal for random l; (2) the nine differences lie on 1 or on 3 lines, never on 2;
# (3) three lines -> Latin square, and for each letter the three pairs have different k and different c and the sum of s_{k,c} is 0; (4) D_{c,k}=b(R_mu,R_nu)/s_{k,c}
from fractions import Fraction as F
import itertools, random
from collections import defaultdict
random.seed(5)
def par(u,v): return all(u[i]*v[j]==u[j]*v[i] for i in range(len(u)) for j in range(len(u)))
def run(d,N):
    B=list(itertools.product(range(-N,N+1),repeat=d)); D=defaultdict(list)
    for t in itertools.combinations_with_replacement(B,3):
        D[tuple(sum(x[i] for x in t) for i in range(d))+tuple(sum(x[i]*x[j] for x in t) for i in range(d) for j in range(i,d))].append(t)
    cnt=defaultdict(int)
    for v in D.values():
        for n,m in itertools.combinations(v,2):
            if set(n)&set(m): continue
            dif=[[tuple(m[k][r]-n[c][r] for r in range(d)) for c in range(3)] for k in range(3)]
            l=[random.randint(-50,50) for _ in range(d)]
            L=[[sum(a*b for a,b in zip(l,dif[k][c])) for c in range(3)] for k in range(3)]
            P={L[k][0]*L[k][1]*L[k][2] for k in range(3)}|{L[0][c]*L[1][c]*L[2][c] for c in range(3)}
            assert len(P)==1
            R=[]
            for k in range(3):
                for c in range(3):
                    if not any(par(dif[k][c],r) for r in R): R.append(dif[k][c])
            cnt[len(R)]+=1; assert len(R) in (1,3)
            G=[[F(random.randint(-9,9)) for _ in range(d)] for _ in range(d)]; G=[[G[i][j]+G[j][i] for j in range(d)] for i in range(d)]
            b=lambda u,w: sum(G[i][j]*u[i]*w[j] for i in range(d) for j in range(d))
            if len(R)==3:
                lam=[[next(q for q in range(3) if par(dif[k][c],R[q])) for c in range(3)] for k in range(3)]
                assert all(sorted(lam[k])==[0,1,2] for k in range(3)) and all(sorted(lam[k][c] for k in range(3))==[0,1,2] for c in range(3))
                def ratio(u,w): i=next(i for i in range(d) if w[i]); return F(u[i],w[i])
                s=[[ratio(dif[k][c],R[lam[k][c]]) for c in range(3)] for k in range(3)]
                C0={s[k][0]*s[k][1]*s[k][2] for k in range(3)}|{s[0][c]*s[1][c]*s[2][c] for c in range(3)}; assert len(C0)==1; C0=C0.pop()
                for q in range(3): assert sum(s[k][c] for k in range(3) for c in range(3) if lam[k][c]==q)==0
                for k in range(3):
                    for c in range(3):
                        i,j=[r for r in range(3) if r!=c]; mu,nu=[q for q in range(3) if q!=lam[k][c]]
                        assert b(dif[k][i],dif[k][j])*s[k][c]==C0*b(R[mu],R[nu])
            else:
                R0=R[0]; i0=next(i for i in range(d) if R0[i]); assert sum(F(dif[k][c][i0],R0[i0]) for k in range(3) for c in range(3))==0
    print('d',d,'box',N,'sextuples by number of lines:',dict(cnt),'all structural claims exact')
run(1,12); run(2,3); run(2,4); run(3,1)
