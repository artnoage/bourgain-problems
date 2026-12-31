# Numerical tests of Section 44 (used in 45.3).  Two independent routes:
#  (A) potential u -> discriminant -> gaps -> actions I_n and H(u), J_2(u) directly
#  (B) finite-gap solver: actions I_n -> (c_n,delta_n,v,Gamma,r_n) from (44.8)-(44.12) -> V_3 and dV_3/dI_n
import numpy as np, sys, time

# ---------------------------------------------------------------- (B)
class FG:
    def __init__(s, E, q=8):
        s.E = np.array(sorted(E), float); s.S = np.concatenate([-s.E[::-1], s.E]); s.M = len(s.S); s.q = q
        s.x = np.cos((2*np.arange(1, q+1)-1)*np.pi/(2*q))          # Chebyshev nodes 1st kind: <f>=mean of f(nodes)
        # Gauss-Chebyshev 2nd kind weights at the 1st kind nodes for int sqrt(1-x^2) f dx : use sum w f, exact for degree <2q-2
        s.w2 = np.pi/q*(1-s.x**2)
    def solve(s, I, tol=1e-15, itmax=200):
        I = np.asarray(I, float); II = np.concatenate([I[::-1], I])
        n = s.S; M, q = s.M, s.q; x = s.x
        c = np.pi*n; d = np.sqrt(II/(2*np.pi*np.abs(n)))
        chi = np.ones((M, q))
        for it in range(itmax):
            sg = c[:, None]+d[:, None]*x[None, :]                  # nodes  M x q
            rho = d[:, None]*np.sqrt(1-x**2)[None, :]
            # weight for int_{g_k} v f ds = d_k^2 sum_i w2_i chi_i f_i
            wt = d[:, None]**2*s.w2[None, :]*chi
            sig = sg.ravel(); W = wt.ravel(); own = np.repeat(np.arange(M), q)
            # <1/(sigma-s)>_n = sign/ sqrt((sigma-c_n)^2-d_n^2)
            dc = sig[None, :]-c[:, None]                            # M x Mq
            same = own[None, :] == np.arange(M)[:, None]
            with np.errstate(all='ignore'): m1 = np.sign(dc)/np.sqrt(dc**2-d[:, None]**2)
            m1[same] = 0
            newc = np.pi*n-(m1@W)/np.pi                             # (44.8)
            K = np.zeros((M, q))
            for i in range(q):
                with np.errstate(all='ignore'): kk = m1/(sig[None, :]-sg[:, i][:, None])
                kk[same] = 0
                K[:, i] = kk@W
            newchi = 1+K/np.pi
            # I_n = 4/pi int v s ds
            Icur = 4/np.pi*d**2*((s.w2[None, :]*newchi*sg).sum(1))*np.sign(n)
            newd = d*np.sqrt(II/Icur)
            err = max(np.abs(newc-c).max(), np.abs(newchi-chi).max(), np.abs(newd/d-1).max())
            c, chi, d = newc, newchi, newd
            if err < tol: break
        s.c, s.d, s.chi = c, d, chi; s.it = it; s.err = err
        # Gamma: Gamma = -rho_n <(phi(s)-phi(t))/(s-t)>_n, phi=3 pi n v^2-G_(n) ; write Gamma=rho_n*ga
        sg = c[:, None]+d[:, None]*x[None, :]; sig = sg.ravel(); own = np.repeat(np.arange(M), q)
        v2 = (d[:, None]**2*(1-x**2)[None, :])*chi**2
        # divided-difference mean of v^2: use Chebyshev interpolation/differentiation of polynomials: f(x)=poly at nodes
        V = np.polynomial.chebyshev.chebvander(x, q-1); Vi = np.linalg.inv(V)
        # operator f-> <(f(s)-f(t))/(s-t)> for f=T_k(x): =U_{k-1}(t)
        U = np.zeros((q, q))
        th = np.arccos(x)
        for k in range(1, q): U[:, k] = np.sin(k*th)/np.sin(th)
        Dq = U@Vi                                                   # acts on nodal values, in x variable
        A0 = 3*np.pi*n[:, None]*(v2@Dq.T)/d[:, None]
        ga = -A0
        dc = sig[None, :]-c[:, None]; same = own[None, :] == np.arange(M)[:, None]
        with np.errstate(all='ignore'): m1 = np.sign(dc)/np.sqrt(dc**2-d[:, None]**2)
        m1[same] = 0
        for it in range(60):
            W = (d[:, None]**2*s.w2[None, :]*ga).ravel()
            K = np.zeros((M, q))
            for i in range(q):
                with np.errstate(all='ignore'): kk = m1/(sig[None, :]-sg[:, i][:, None])
                kk[same] = 0; K[:, i] = kk@W
            new = -A0+K/np.pi                                        # <(1/(sig-s)-1/(sig-t))/(s-t)> = <1/((sig-s)(sig-t))>
            e = np.abs(new-ga).max(); ga = new
            if e < 1e-16: break
        W = (d[:, None]**2*s.w2[None, :]*ga).ravel()
        Gn = (m1@W)/np.pi                                            # <G_(n)>_n
        r = -3*np.pi*n*v2.mean(1)+Gn                                 # (44.10)
        pos = n > 0
        s.r = r[pos]; s.dV3 = 8*(r+0.75*np.sign(n)*II)[pos]
        # accurate version of (44.12): r_n+3/4 I_n = <G_(n)>+ 3/pi int v (s-pi n chi) ds
        s.dV3b = 8*(Gn+3/np.pi*d**2*((s.w2[None, :]*chi*(sg-np.pi*n[:, None]*chi)).sum(1)))[pos]
        # int v^3 dlambda = int v^3 2 s ds, v^3 = rho^3 chi^3
        w4 = np.pi/q*(1-x**2)**2
        s.v3 = (2*d**4*((w4[None, :]*chi**3*sg).sum(1)))[pos]
        w6 = np.pi/q*(1-x**2)**3
        s.v5 = (2*d**6*((w6[None, :]*chi**5*sg).sum(1)))[pos]
        s.V3 = (3*I**2-16*s.E*s.v3).sum()
        s.lam0 = -(2/np.pi)*(d[:, None]**2*s.w2[None, :]*chi).sum()
        s.lm = s.lam0+(np.abs(c)-d)[pos]**2; s.lp = s.lam0+(np.abs(c)+d)[pos]**2
        return s

# ---------------------------------------------------------------- (A)
def transfer(u_fun, lam, nst=400):
    """monodromy of -y''+u y=lam y on [0,1], Taylor/Gauss 6th-order Magnus; lam array"""
    lam = np.asarray(lam, float); h = 1.0/nst
    y = np.zeros(lam.shape+(2, 2)); y[..., 0, 0] = 1; y[..., 1, 1] = 1
    # RKN-type: use classical 8th-order via Gauss-Legendre collocation would be heavier; use Magnus 6 with 3 Gauss nodes
    a = np.sqrt(15)/10; nodes = np.array([.5-a, .5, .5+a])
    A = np.zeros(lam.shape+(3, 2, 2)); A[..., 0, 1] = 1
    for i in range(nst):
        for g in range(3): A[..., g, 1, 0] = u_fun((i+nodes[g])*h)-lam
        A1, A2, A3 = A[..., 0, :, :], A[..., 1, :, :], A[..., 2, :, :]
        al1 = h*A2; al2 = np.sqrt(15)*h/3*(A3-A1); al3 = 10*h/3*(A3-2*A2+A1)
        cm = lambda X, Y: X@Y-Y@X
        C1 = cm(al1, al2); C2 = -cm(al1, 2*al3+C1)/60
        Om = al1+al3/12+cm(-20*al1-al3+C1, al2+C2)/240
        # exp of traceless 2x2
        det = Om[..., 0, 0]*Om[..., 1, 1]-Om[..., 0, 1]*Om[..., 1, 0]
        s2 = -det
        rt = np.sqrt(np.abs(s2)+0j)*np.where(s2 < 0, 1j, 1)
        ch = np.cosh(rt).real; sh = np.where(np.abs(rt) > 1e-9, (np.sinh(rt)/np.where(rt == 0, 1, rt)).real, 1+s2/6)
        Ex = ch[..., None, None]*np.eye(2)+sh[..., None, None]*Om
        y = Ex@y
    return y[..., 0, 0]+y[..., 1, 1]

def potential_test(coef, nmax=14, nst=400):
    """coef: dict k-> (a_k,b_k) with u=sum a cos 2 pi k x+b sin 2 pi k x"""
    x = np.arange(4096)/4096
    f = lambda x: sum(a*np.cos(2*np.pi*k*x)+b*np.sin(2*np.pi*k*x) for k, (a, b) in coef.items())
    f1 = lambda x: sum(2*np.pi*k*(-a*np.sin(2*np.pi*k*x)+b*np.cos(2*np.pi*k*x)) for k, (a, b) in coef.items())
    f2 = lambda x: sum(-(2*np.pi*k)**2*(a*np.cos(2*np.pi*k*x)+b*np.sin(2*np.pi*k*x)) for k, (a, b) in coef.items())
    u, ux, uxx = f(x), f1(x), f2(x)
    H = np.mean(ux**2/2+u**3); J2 = np.mean(uxx**2/2+5*u*ux**2+2.5*u**4); L2 = np.mean(u**2)
    # gap edges by the Hill determinant (matrix of -d^2+u on period 2: modes e^{i pi k x})
    Nf = 160
    ks = np.arange(-Nf, Nf+1); Hm = np.diag((np.pi*ks)**2.0).astype(complex)
    for k, (a, b) in coef.items():
        cc = (a-1j*b)/2                                      # u = sum cc e^{2 pi i k x}+cc
        idx = 2*k
        Hm += np.diag(np.full(len(ks)-idx, cc), -idx)+np.diag(np.full(len(ks)-idx, np.conj(cc)), idx)
    ev = np.linalg.eigvalsh(Hm); lam0 = ev[0]
    lm = ev[1:2*nmax+1:2]; lp = ev[2:2*nmax+2:2]
    # I_n = (2/pi) int v dlambda, 2 cosh v=|Delta|; v=sqrt((lp-l)(l-lm)) * smooth -> Gauss-Chebyshev 2nd kind
    q = 24; j = np.arange(1, q+1); xx = np.cos(j*np.pi/(q+1)); ww = np.pi/(q+1)*np.sin(j*np.pi/(q+1))**2
    I = np.zeros(nmax); v3 = np.zeros(nmax)
    for n in range(nmax):
        c, d = (lm[n]+lp[n])/2, (lp[n]-lm[n])/2
        if d < 1e-10: continue
        D = np.abs(transfer(f, c+d*xx, nst))/2
        v = np.arccosh(np.maximum(D, 1))
        g = v/np.sqrt(1-xx**2)
        I[n] = 2/np.pi*d*(ww*g).sum(); v3[n] = d*(ww*(1-xx**2)*g**3).sum()
    return dict(H=H, J2=J2, L2=L2, I=I, v3=v3, lam0=lam0, lm=lm, lp=lp)

if __name__ == "__main__":
    print("== (A) against (B): potentials with a few harmonics")
    tests = [{1: (0.8, 0.3)}, {1: (2.0, 0.0), 2: (-1.0, 1.5)}, {1: (1.0, -.5), 2: (2.0, .3), 3: (3.0, -2.0)}, {2: (6.0, 1.0), 3: (-4.0, 5.0)}, {1: (5., 2.), 3: (9., -3.), 4: (2., 8.)}]
    for co in tests:
        R = potential_test(co)
        I = R['I']; ns = np.arange(1, len(I)+1); keep = I > 1e-13
        S = FG(ns[keep], q=16).solve(I[keep])
        nk, Ik = ns[keep], I[keep]
        Hlin = ((2*np.pi*nk)**3*Ik).sum(); Hq = Hlin-3*(Ik**2).sum()
        J2lin = ((2*np.pi*nk)**5*Ik).sum()+2.5*R['L2']**2
        J2ex = J2lin-640/3*np.pi**2*(nk**3*S.v3).sum()+64*(nk*S.v5).sum()
        J2ap = J2lin-40*np.pi**2*(nk**2*Ik**2).sum()
        # finite differences for (44.5)
        fd = []
        for i in range(min(4, len(Ik))):
            h = 1e-3*Ik[i]; vals = []
            for sgn in (1, -1):
                J = Ik.copy(); J[i] += sgn*h; vals.append(FG(nk, q=16).solve(J).V3)
            fd.append((vals[0]-vals[1])/(2*h))
        print(" u:", co)
        print("   int u^2: direct %.10f  4pi sum nI_n %.10f" % (R['L2'], 4*np.pi*(nk*Ik).sum()))
        print("   max |gap edges (Hill matrix) - gap edges (finite-gap solver)| = %.1e,  lam0 %.9f / %.9f" % (max(np.abs(S.lm-R['lm'][keep]).max(), np.abs(S.lp-R['lp'][keep]).max()), R['lam0'], S.lam0))
        print("   H(u)-lin-quad: direct %.8e   V_3 from (W4) %.8e" % (R['H']-Hq, S.V3))
        print("   J_2: direct %.8f  (44.28) %.8f   (44.26) without O(): %.6f" % (R['J2'], J2ex, J2ap))
        print("   dV_3/dI_n  (44.5):", np.array2string(S.dV3[:4], precision=8), " finite differences:", np.array2string(np.array(fd), precision=8))
