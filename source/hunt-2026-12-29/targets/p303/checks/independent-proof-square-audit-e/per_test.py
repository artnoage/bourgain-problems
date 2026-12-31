"""validation of the period integrals: a_j(0,0)=d_j u_j u_j^*, alpha_j against (6.3) in Case I (audit e)"""
from periods import *
import sys
def mx(D): return max(abs(complex(D[i,j])) for i in range(D.nrows()) for j in range(D.ncols()))
def adjm(M): return M.transpose().conjugate()
names = sys.argv[1:] or ["SS+","SS-","EE+","EE-","B>","B<","C+","C-"]
for name in names:
    E = exact_data(name)
    Ct = coin_curve(name)
    v0 = E["d"]["v0"]
    k2s = 2*(arb(v0.denominator)/arb(v0.numerator)).atan()
    U = [E["u1"], E["u2"]]
    # exact basis F of U^perp in the form (*,1,*,0),(*,0,*,1)
    ker = kernel([[x.conj() for x in w] for w in U])
    F = []
    A = [[k[1] for k in ker],[k[3] for k in ker]]
    Ai = inv(A)
    for c in range(2):
        F.append([sum((ker[m][i]*Ai[m][c] for m in range(2)), G(0)) for i in range(4)])
    assert F[0][1]==1 and F[0][3]==0 and F[1][1]==0 and F[1][3]==1
    Fb = amat(T(F))
    print("=====", name)
    for j,(kj,u,Hm) in enumerate(((arb(0),E["u1"],E["H1"]),(k2s,E["u2"],E["H2"]))):
        P = Periods(Ct, kj, r=0.12 if E["typ"]!="C0" else 0.12, N=80)
        a00 = P.a(acb(0),acb(0))
        dj = A2(E["pid"][j])/acb(PI)
        ref = amat(outer(u,u))*dj
        # derivative in s
        TT = P.taylor(rho=1e-3, n=8, deg=2) if E["typ"]=="C0" else None
        if TT is None:
            h = arb("1e-3"); n=8
            w=[(J*2*PI*m/n).exp() for m in range(n)]
            D=acb_mat(4,4)
            for m in range(n):
                D += P.a(h*w[m],acb(0))*(w[(-m)%n]/h/n)
            a10 = midm(D)
        else:
            a10 = TT[(1,0)]
        al = adjm(Fb)*a10*Fb
        # (6.3)
        Td = Tmat(None,None) if j==0 else (Tmat(None,v0) if E["typ"]=="C0" else Tmat(E["d"]["X0"],v0))
        Hh, ys = hess(E["C"], Td, u)
        dt = Hh[0][0]*Hh[1][1]-Hh[0][1]**2
        Hi = [[Hh[1][1]/dt,-Hh[0][1]/dt],[-Hh[0][1]/dt,Hh[0][0]/dt]]
        yy = [[dot(f,y) for f in F] for y in ys]
        S = zeros(2,2)
        for a in range(2):
            for b in range(2):
                S = add(S, scal(G(Hi[a][b]), outer(yy[a],yy[b])))
        al2 = amat(S)*dj
        print("  j=%d |a_j(0,0)-d_j u u^*| = %.1e ; |alpha_j(period)-alpha_j(6.3)| = %.1e ; |alpha_j| = %.4g" % (j+1, mx(a00-ref), mx(al-al2), mx(al2)))
    sys.stdout.flush()
