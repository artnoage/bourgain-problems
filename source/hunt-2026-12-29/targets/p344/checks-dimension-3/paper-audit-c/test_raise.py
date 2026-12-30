"""
Independent check of the change of variables in Sections B.7 and B.8.

We build an old system of rank r (r=1,2) from the DEFINITION (S2):
    (xi,eta) = T z + zeta,   g = g_* + L xi/D0,   w = (|xi|^2-eta)/D0^2,
where T is solved from the requirement that w has the form (3.6) with beta=1:
    w(z) = z_i + 2 g0.z + z^T B z + w0,  g = B z + g0,  B = L L^T.
Then we apply the change of variables z = P Z of the paper and test
  * grad_Z w_new = 2 g_new + e_iota/beta_iota,  with beta_i=beta_{r+1}=1, beta_l=R
  * g_new = B_new Z + const, B_new = L_new L_new^T, symmetric
  * (S2) for the new system
  * Gamma^T m_iota = sigma e_iota
  * form of L_new: rank 2 (exact) and (S1) for rank 3 with minors {1,2},{2,3}
"""
import numpy as np
rng = np.random.default_rng(12345)

def unit(v): return v/np.linalg.norm(v)

def old_L(r, b=None, ehat=None):
    if r == 1:
        return np.array([[0,0],[1,0],[0,1.0]])
    eperp = np.array([-ehat[1], ehat[0]])
    return np.array([-np.sqrt(b)*ehat, np.sqrt(b)*ehat, eperp])

def make_wave(L, i, D0, T, xi_c):
    """T is common. For the wave of index i we need, for all z,
       w(z)=(|xi|^2-eta)/D0^2 = z_i+2 g0.z+z^T B z+w0 and g=g_*+L xi/D0 = Bz+g0.
       With T=[Txi;teta]: xi=Txi z+zx, eta=teta.z+ze.
       g: L Txi/D0 = B = L L^T  => Txi = D0 L^T (L has rank 2).
       w: |Txi z + zx|^2/D0^2 = z^T L L^T z + 2 zx.Txi z/D0^2+|zx|^2/D0^2
          linear part: 2 Txi^T zx/D0^2 - teta/D0^2 = e_i + 2 g0
          => g0 = L zx/D0 - teta/(2 D0^2) - e_i/2.
       g_* = g0 - L zx/D0 = -teta/(2D0^2) - e_i/2.
    """
    teta = T[2]
    zx = xi_c
    ze = rng.normal()
    B = L@L.T
    g0 = L@zx/D0 - teta/(2*D0**2) - np.eye(3)[i]/2
    gstar = -teta/(2*D0**2) - np.eye(3)[i]/2
    w0 = (zx@zx - ze)/D0**2
    zeta = np.array([zx[0], zx[1], ze])
    g = lambda z: B@z+g0
    w = lambda z: z[i]+2*g0@z+z@B@z+w0
    return dict(i=i, g=g, w=w, zeta=zeta, gstar=gstar, g0=g0, w0=w0)

def check_wave_form(W, L, D0, T):
    for _ in range(5):
        z = rng.normal(size=3)
        x = T@z+W['zeta']
        xi, eta = x[:2], x[2]
        assert np.allclose(W['g'](z), W['gstar']+L@xi/D0)
        assert np.allclose(W['w'](z), (xi@xi-eta)/D0**2)

def run(r, i, small):
    D0 = np.exp(rng.uniform(0,3))
    if r == 1:
        L = old_L(1); b=None
        assert i == 0
    else:
        b = rng.uniform(0.02,0.5); th = rng.uniform(0,2*np.pi); ehat=np.array([np.cos(th),np.sin(th)])
        L = old_L(2,b,ehat)
    B = L@L.T
    Txi = D0*L.T
    # choose teta such that the g_* are small-ish; note g_*=-teta/(2D0^2)-e_i/2 must be small for the wave i.
    # For r=2 both waves (index 1 and 2) use the SAME T; then g_{*1}-g_{*2} = (e_2-e_1)/2, not small.
    # Hence T can only be common if g_* differ by that; the frequencies compensate (g small on the spectra).
    teta = -D0**2*(np.eye(3)[i]) + 0*rng.normal(size=3)
    if r == 1:
        # first component of g_* has to be 0
        teta = -D0**2*np.eye(3)[0] + 2*D0**2*np.array([0,*(small*rng.normal(size=2))])
    else:
        teta = rng.normal(size=3)*D0**2
        sm = -D0**2*(1+small*rng.normal())-(teta[0]+teta[1]); teta[0]+=sm/2; teta[1]+=sm/2
    T = np.vstack([Txi, teta])
    if abs(np.linalg.det(T)) < 1e-6: return
    waves = {}
    inds = [0] if r==1 else [0,1]
    for k in inds:
        waves[k] = make_wave(L,k,D0,T,rng.normal(size=2))
        check_wave_form(waves[k],L,D0,T)
    W = waves[i]
    # choose reference frequencies: z_i with small label g_i. Need g(z)=Bz+g0 small: only possible in range of B up to const.
    R = small*rng.uniform(0.3,1)
    # labels are B z + g0; choose z minimizing |g|
    zref = -np.linalg.pinv(B)@W['g0'] + small*rng.normal(size=3)
    gi = W['g'](zref)
    res = np.linalg.norm(gi)
    d0 = rng.normal(size=3); d0[2] = np.sign(d0[2])*(0.5+abs(d0[2]))
    zp = zref + R*d0
    gr1 = W['g'](zp)
    assert np.allclose(gr1-gi, R*B@d0)
    if r==2:
        l = 1-i
        Wl = waves[l]
        zl = -np.linalg.pinv(B)@Wl['g0'] + small*rng.normal(size=3)
        gl = Wl['g'](zl)
    E = np.eye(3)
    n = [E[k]+2*(gi if k==i else gl) for k in inds]
    N = np.array(n+[E[k] for k in range(r,3)])
    if abs(np.linalg.det(N))<1e-3: return
    Dg = np.eye(3); Dg[i,i]=R
    U = np.linalg.inv(N)@Dg
    m = [E[k] for k in range(r)]+[E[i]+2*U.T@B@d0]
    # Gamma
    if r==1:
        dp = d0[1:]; nd=np.linalg.norm(dp); eh=dp/nd; ep=np.array([-eh[1],eh[0]])
        cd = min(0.5, nd*rng.uniform(0.3,1)); sig = np.sqrt(2)*cd
        Gam = np.column_stack([sig*np.r_[1,-eh/(2*nd)], sig*np.r_[0,eh/(2*nd)], np.r_[0,ep]])
    else:
        sig = rng.uniform(0.05,0.9)
        M = np.array(m)
        Gam = sig*np.linalg.inv(M)
    for k in range(r+1):
        assert np.allclose(Gam.T@m[k], sig*E[k]), (r,k,Gam.T@m[k])
    P = R*sig*U@Gam
    fam = [(i, W, gi, i, 1.0), (r, W, gr1, i, 1.0)]
    if r==2: fam.append((l, Wl, gl, l, R))
    Lnew = Gam.T@U.T@L
    D0new = D0*R*sig
    Bnew = Lnew@Lnew.T
    maxerr=0
    for (iota, WW, gref, iota0, beta) in fam:
        gnew = lambda Z: P.T@(WW['g'](P@Z)-gref)/(R*sig)**2
        wnew = lambda Z: WW['w'](P@Z)/(R*sig)**2
        # affine part
        c0 = gnew(np.zeros(3))
        for _ in range(4):
            Z = rng.normal(size=3)
            assert np.allclose(gnew(Z), Bnew@Z+c0, atol=1e-7*(1+np.abs(c0).max()))
            # form (3.6)
            lhs = wnew(Z)
            rhs = Z[iota]/beta+2*c0@Z+Z@Bnew@Z+wnew(np.zeros(3))
            maxerr=max(maxerr,abs(lhs-rhs)/(1+abs(lhs)))
            # (S2)
            x = T@P@Z+WW['zeta']; xi,eta=x[:2],x[2]
            gs = Gam.T@U.T@(WW['gstar']-gref)/(R*sig)
            assert np.allclose(gnew(Z), gs+Lnew@xi/D0new, atol=1e-6*(1+np.abs(c0).max()))
            assert np.isclose(wnew(Z), (xi@xi-eta)/D0new**2, rtol=1e-6, atol=1e-6)
    if r==1:
        bb = sig**2/(4*nd**2)
        assert np.allclose(Lnew, np.array([-np.sqrt(bb)*eh, np.sqrt(bb)*eh, ep]))
        return ('r1', maxerr, bb)
    else:
        L1 = Lnew/sig
        perm=[i,l,2]
        L1p = L1[perm]
        m12 = np.linalg.det(L1p[[0,1]]); m23=np.linalg.det(L1p[[1,2]]); m13=np.linalg.det(L1p[[0,2]])
        m33 = m[2][2]
        return ('r2', maxerr, res, abs(m12)*abs(m33)/np.sqrt(b), abs(m23)*abs(m33)/np.sqrt(b), abs(m13))

out=[]
for t in range(3000):
    out.append(run(1,0,1e-3)); out.append(run(2,rng.integers(0,2),1e-3))
o1=[o for o in out if o and o[0]=='r1']; o2=[o for o in out if o and o[0]=='r2']
print('rank 1->2: tests',len(o1),'max rel err in form (3.6):',max(o[1] for o in o1),' max b:',max(o[2] for o in o1))
print('rank 2->3: tests',len(o2),'max rel err in form (3.6):',max(o[1] for o in o2))
good=[o for o in o2 if o[2]<5e-3]
print('   those with small reference labels:',len(good))
if good:
    print('   minors{i,l}*|m33|/sqrt b in',min(o[3] for o in good),max(o[3] for o in good))
    print('   minors{l,3}*|m33|/sqrt b in',min(o[4] for o in good),max(o[4] for o in good))
    print('   |minor{i,3}| max',max(o[5] for o in good),'(expected O(kappa_2))')
