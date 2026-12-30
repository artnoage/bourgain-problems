"""Exhaustive check of the correlation claims (i),(ii) for (C1),(C2),(C3): every point is (a v + b s)/K."""
for K in (5,7,11,13,17,19):
    n=0; eq=0
    for j1 in range(1,K):
        for j2 in range(1,K):
            inv=pow(j2,-1,K)
            P=[(j,0) for j in range(1,K)]+[((j1-j*inv*j1)%K,(j*inv)%K) for j in range(1,K) if j!=j2]
            assert len(P)==2*K-3
            assert all(a!=0 for a,b in P)            # (i)
            # the point with index j=j2 of the second line is s/K, the one with j=0 is j1 v/K
            assert ((j1-j2*inv*j1)%K,(j2*inv)%K)==(0,1)
            for i in range(len(P)):
                for k in range(i):
                    n+=1
                    da=(P[i][0]-P[k][0])%K; db=(P[i][1]-P[k][1])%K
                    if da==0:
                        eq+=1; assert db!=0          # (ii): constant difference db*s/K with db != 0
    print(K,'pairs',n,'with equal coefficient of v',eq)
