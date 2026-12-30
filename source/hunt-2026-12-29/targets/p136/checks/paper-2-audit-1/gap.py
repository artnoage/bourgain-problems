import numpy as np, importlib, sys
exec(open('section5.py').read().split("random.seed(3)")[0])
for m in (1,2,4,8,12,16,24,32,40):
    P=permanent(m)
    modes=[44*j+n for j in range(m+1) for n in range(44) if n not in switch]+[44*m+n for n in switch]
    pos={n:i for i,n in enumerate(modes)}
    G=np.zeros((len(modes),)*2)
    for k in P:
        it=[(pos[n],x) for n,x in k.items()]
        for a,x in it:
            for b,y in it: G[a,b]+=x*y
    # V2 = complement of N and V1 inside R^A
    B=[]
    for j in range(m+1):
        for cl in (lambda n:n%44 not in weak and n%44 not in switch, lambda n:n%44 in weak):
            B.append([1.0 if n//44==j and cl(n) else 0.0 for n in modes])
    B.append([1.0 if n in (44*m+33,44*m+39) else 0 for n in modes]); B.append([n%2 for n in modes]); B.append([n/(44.0*(m+1)) for n in modes]); B.append([(n/(44.0*(m+1)))**2 for n in modes])
    nN=len(B)
    for z,y in [(1,[0]*(m+1))]+[(0,[1 if i==l else 0 for i in range(m+1)]) for l in range(m+1)]:
        v=vzy(m,z,y); B.append([float(v.get(n,0)) for n in modes])
    B=np.array(B,dtype=float); q,r=np.linalg.qr(B.T); rk=np.linalg.matrix_rank(B)
    U,s,Vt=np.linalg.svd(B); C=Vt[rk:].T
    w=np.linalg.eigvalsh(C.T@G@C)
    print("m=%2d |A|=%4d dim N+V1=%3d (expected %3d) lambda_min on V2 = %.3e  lambda_min*(m+1)^4 = %.3e  lambda_max=%.1f"%(m,len(modes),rk,(2*(m+1)+4)+(m+2),w[0],w[0]*(m+1)**4,w[-1]))
