# Numerical (60 digits) test of the chain of recursion steps rank 1 -> ... -> n of Section 6.5
# starting from the genuine paraboloid (Section 6.1), with random windows and random scales R (down to 1e-6).
import mpmath as mp, random
mp.mp.dps = 60
def E(n,j):
    m=mp.zeros(n,1); m[j]=1; return m
def norm(x): return mp.sqrt(sum(abs(t)**2 for t in x))
def opn(M):
    return mp.svd_r(M, compute_uv=False)[0]
def step(n, r, i, C, B, g, d0, R):
    """C list of length r, C[i]=1; g: list of r label vectors in v^perp; returns new data"""
    v=mp.matrix([C[j] if j<r else 0 for j in range(n)])
    g=list(g)+[g[i]+R*(B*d0)]
    N0=mp.eye(n)
    for j in range(r):
        row=E(n,j)+2*C[j]*g[j]
        for a in range(n): N0[j,a]=row[a]
    D=mp.eye(n); D[i,i]=R
    U=mp.inverse(N0)*D
    Bp=U.T*B*U
    H=[E(n,j) for j in range(r)]+[E(n,i)+2*(U.T*(B*d0))]
    # Z_0
    V=[E(n,j) for j in range(r,n)]
    hV=[H[r][j] for j in range(r,n)]
    # basis of Z_0 : orthogonal complement of hV in V  (via QR)
    dimV=n-r
    Zb=[]
    if dimV>1:
        M=mp.matrix(dimV,dimV)
        for a in range(dimV): M[a,0]=hV[a]
        # complete to a basis by Gram-Schmidt
        basis=[mp.matrix(hV)/norm(hV)]
        for a in range(dimV):
            w=E(dimV,a)
            for _ in range(2):
                for b in basis: w=w-(b.T*w)[0]*b
            if norm(w)>mp.mpf('0.1')/dimV:
                basis.append(w/norm(w))
            if len(basis)==dimV: break
        assert len(basis)==dimV
        for b in basis[1:]:
            x=mp.zeros(n,1)
            for a in range(dimV): x[r+a]=b[a]
            Zb.append(x)
    # B'-orthonormalise
    ZZ=[]
    for x in Zb:
        for _ in range(2):
            for y in ZZ: x=x-((y.T*Bp*x)[0])*y
        ZZ.append(x/mp.sqrt((x.T*Bp*x)[0]))
    rows=[h.T for h in H]+[(Bp*y).T for y in ZZ]
    A=mp.matrix(n,n)
    for a,row in enumerate(rows):
        for c in range(n): A[a,c]=row[c]
    Gam=mp.inverse(A)     # columns gamma_iota ; last ones must be ZZ
    P=R*(U*Gam)
    Bnew=Gam.T*Bp*Gam
    Cnew=[ (mp.mpf(1) if j==i else C[j]*R) for j in range(r)]+[mp.mpf(1)]
    return dict(P=P,B=Bnew,C=Cnew,g=g,Gam=Gam,U=U)

def low_high(B,v):
    n=B.rows
    # eigenvalues of B; smallest should be 0 with eigenvector v
    ev,Q=mp.eigsy(B)
    ev=sorted([ev[k] for k in range(n)])
    return ev

def test(n,seed,Rexp):
    rnd=random.Random(seed)
    U=lambda a,b: mp.mpf(rnd.uniform(a,b))
    kap=mp.mpf('0.02')
    B=mp.eye(n); B[0,0]=0
    C=[mp.mpf(1)]
    # composite transformation from the original frequency variables:  z^(1) = P1 z^(2) = ...
    Ptot=mp.eye(n)
    wscale=mp.mpf(1)
    out=[]
    # the waves: list of quadratic polynomials in current coordinates: (gradient constant N, gamma, const)
    waves=[(E(n,0), mp.zeros(n,1), mp.mpf(0))]   # w = N.z + 2 gamma.z + z^T B z + c
    for r in range(1,n):
        v=mp.matrix([C[j] if j<r else 0 for j in range(n)])
        # random labels in v^perp of size kappa: values g_iota = B z + gamma at random points z of size kappa
        def rand_label():
            z=mp.matrix([U(-1,1)*kap for _ in range(n)])
            return B*z
        idx=[j for j in range(r) if C[j]==1]
        i=rnd.choice(idx)
        g=[rand_label() for _ in range(r)]
        d0=mp.matrix([U(-1,1) for _ in range(n)])
        # force |d_V|>=0.5
        dv=mp.sqrt(sum(d0[j]**2 for j in range(r,n)))
        for j in range(r,n): d0[j]=d0[j]/dv
        R=mp.mpf(10)**(-U(Rexp[0],Rexp[1]))
        S=step(n,r,i,C,B,g,d0,R)
        P=S['P']; Bn=S['B']; Cn=S['C']; gl=S['g']
        vn=mp.matrix([Cn[j] if j<r+1 else 0 for j in range(n)])
        # new waves
        neww=[]
        for j in range(r+1):
            src=i if j==r else j
            N,gm,c=waves[src]
            # check gradient formula
            grad=(P.T*(N+2*gl[j]))/R**2
            err=norm(grad-E(n,j)/Cn[j])*Cn[j]
            assert err<mp.mpf(10)**(-30), err
            gnew=(P.T*(gm-gl[j]))/R**2
            assert abs((gnew.T*vn)[0])<mp.mpf(10)**(-30)*(1+norm(gnew))
            neww.append((E(n,j)/Cn[j], gnew, c/R**2))
        assert norm(Bn*vn)<mp.mpf(10)**(-30)
        for j in range(r+1,n):
            assert norm(Bn*E(n,j)-E(n,j))<mp.mpf(10)**(-30)
        ev=low_high(Bn,vn)
        out.append((r+1, [mp.nstr(c,3) for c in Cn], mp.nstr(ev[0],3), mp.nstr(ev[1],5), mp.nstr(ev[-1],5), mp.nstr(opn(S['Gam']),4), mp.nstr(opn(mp.inverse(S['Gam'])),4)))
        waves=neww; B=Bn; C=Cn
    return out
import sys
for n in (3,4,5,6):
    mn={}
    for seed in range(60):
        for Rexp in ((0.7,1.5),(2,6)):
            o=test(n,seed,Rexp)
            for (r,Cn,e0,e1,emax,ng,ngi) in o:
                a,b=mn.get(r,(1e9,0)); mn[r]=(min(a,float(e1)),max(b,float(emax)))
    print('n=',n,' rank: (smallest nonzero eigenvalue of B, largest eigenvalue) over 120 random chains:',{k:(round(a,5),round(b,2)) for k,(a,b) in mn.items()})
print(test(4,1,(2,6)))
