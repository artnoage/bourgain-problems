"""Configuration 31 of lp_sat.py, seed 2: value of the linear programme below the kink, for three scalings of the programme."""
import sys, math, os
import numpy as np
import lp_s2b as L
exec(compile('def partition_fam(conf, k, xs, rng, nsamp=1500):\n    """maximal family (relative to a random sample which contains the xs) of disjoint balls B(x_a,d(x_a)/20);\n       returns list of dicts a -> phi_a(x) for x in xs and the z_a"""\n    H = conf.H(k)\n    XH = np.array([conf.xh(z) for z in H])\n    DH = np.array([conf.pts[z][2] for z in H])\n\n    def dv(P):\n        P = np.atleast_2d(P)\n        n = np.abs(P[:, None, 1]-XH[None, :, 1]) + TH*np.abs(P[:, None, 0]-XH[None, :, 0])\n        return np.min(np.maximum(n, DH[None, :]), axis=1)\n    cand = []\n    for x in xs:\n        dx = dv(x)[0]\n        # uniform in the norm ball of radius .4 d(x), cut to the strip\n        r = 0.4*dx\n        u = rng.uniform(-1, 1, (nsamp, 2))\n        keep = np.abs(u).sum(1) <= 1\n        P = np.stack([x[0]+u[:, 0]*r/TH, x[1]+u[:, 1]*r], 1)[keep]\n        P = P[(P[:, 0] >= I0) & (P[:, 0] <= I1)]\n        cand.append(P)\n        cand.append(np.array([x]))\n    cand = np.concatenate(cand)\n    order = rng.permutation(len(cand))\n    cand = cand[order]\n    dc = dv(cand)\n    fam = []\n    famx = np.zeros((0, 2)); famd = np.zeros(0)\n    for x, dd in zip(cand, dc):\n        if dd <= 0:\n            continue\n        if len(famd):\n            nn = np.abs(famx[:, 1]-x[1]) + TH*np.abs(famx[:, 0]-x[0])\n            if np.any(nn <= (famd+dd)/20):\n                continue\n        famx = np.vstack([famx, x]); famd = np.append(famd, dd)\n    # z_a : first element of an enumeration of H with max(..) < 1.5 d(x_a)\n    enum = rng.permutation(len(H))\n    za = []\n    for x, dd in zip(famx, famd):\n        for h in enum:\n            if max(nrm(x-XH[h]), DH[h]) < 1.5*dd:\n                za.append(H[h]); break\n        else:\n            raise RuntimeError\n    phis = []\n    for x in xs:\n        nn = np.abs(famx[:, 1]-x[1]) + TH*np.abs(famx[:, 0]-x[0])\n        psi = np.minimum(1, np.maximum(0, 2-8*nn/famd))\n        assert psi.sum() >= 1-1e-12, psi.sum()\n        phis.append(psi/psi.sum())\n    return phis, za, famx, famd\n\n\n','x','exec'),L.__dict__)
seed=2; Abar=9.0; target=31
rng=np.random.default_rng(77000+seed)
steps=10.0**-np.arange(1,8)
for it in range(target+1):
    conf = L.Conf(rng)
    d0 = 10**rng.uniform(-2, -0.3); t0 = rng.uniform(-3.5, 3.5); y0 = rng.uniform(-3, 3)
    conf.strands.append(L.Strand(rng, y0, t0, True)); conf.pts.append((0, t0, 0.0))
    conf.strands.append(None); conf.pts.append((1, t0, 0.0))
    for _ in range(rng.integers(3, 30)):
        dd = d0*10**rng.uniform(0, 1.0) if rng.random() < .6 else d0*rng.uniform(1, 1.6)
        lam = rng.uniform(0, 1)
        y = y0+rng.choice([-1, 1])*lam*dd; t = min(max(t0+rng.choice([-1, 1])*(1-lam)*dd/L.TH, L.I0), L.I1)
        aff = rng.random() < .6
        conf.strands.append(L.Strand(rng, y, t, aff))
        conf.pts.append((len(conf.strands)-1, t, 0.0 if (aff and rng.random() < .6) else min(1.0, dd*10**rng.uniform(-2, 0.1))))
    conf.N[1] |= {0, 1}
    dirn = rng.choice([math.pi/2, -math.pi/2, rng.uniform(0, 2*math.pi)])
    slope = rng.uniform(-2*L.TH, 2*L.TH)
    d = min(max(L.nrm(conf.xh(0)-conf.xh(z)), conf.pts[z][2]) for z in range(2, len(conf.pts)))
    pos = [(t0+s*d*math.cos(dirn), y0+s*d*math.sin(dirn)) for s in steps]
    conf.strands[1] = conf.strands[0]
    phis, za, famx, famd = L.partition_fam(conf, 1, [conf.xh(0)]+[np.array(x) for x in pos], rng)
    sts=[]
    for (t1,y1) in pos:
        st = L.Strand(rng, y1, t1, True); st.ys = np.array([y1+slope*(L.I0-t1), y1+slope*(L.I1-t1)]); sts.append(st)

P=conf.xh(0); u=np.array([math.cos(dirn),math.sin(dirn)])
def psi(x):
    nn=np.abs(famx[:,1]-x[1])+L.TH*np.abs(famx[:,0]-x[0]); return np.minimum(1,np.maximum(0,2-8*nn/famd)), nn
p0,n0=psi(P)
rel=[a for a in range(len(famd)) if n0[a]<famd[a]/4*(1+1e-3)]
print('relevant centres (psi>0 or almost):')
for a in rel:
    print(a,'psi',p0[a],'2-8n/d(x_a)=',2-8*n0[a]/famd[a],'(y-y_a)/d',(P[1]-famx[a,1])/d,'TH(t-t_a)/d',L.TH*(P[0]-famx[a,0])/d,'z_a',za[a])
def phi(x):
    q,_=psi(x); q=q/q.sum(); o={}
    for a in np.nonzero(q)[0]: o[za[a]]=o.get(za[a],0)+q[a]
    return o
f0=phi(P)

real=L.linprog; SC=[1.0]
def scaled(c, A_ub, b_ub, bounds, method):
    r=real(c, A_ub=A_ub, b_ub=b_ub/SC[0], bounds=bounds, method=method)
    if r.status==0: r.fun=r.fun*SC[0]
    return r
L.linprog=scaled
for s_ in [1e-4,1e-5,1e-6,3e-7,1e-7,3e-8,1e-8,1e-9]:
    x=P+s_*d*u
    st=L.Strand(rng,x[1],x[0],True); st.ys=np.array([x[1]+slope*(L.I0-x[0]),x[1]+slope*(L.I1-x[0])]); conf.strands[1]=st; conf.pts[1]=(1,x[0],0.0)
    fx={0:phi(P),1:phi(conf.xh(1))}
    L.refs=lambda c,k,pl,r,fx=fx:{z:fx[z] for z in pl}
    out=[]
    for os_,sc in ((1e3,1.0),(1e6,1e2),(1e6,1e4)):
        L.OS=os_; SC[0]=sc
        r=L.lp_ratio(conf,0,1,Abar,L.TH,0.5,rng); out.append(r[0]/(Abar+1))
    print(f'R/d {s_:.0e}: value of the programme / (Abar+1) for three scalings:', ' '.join('%.4f'%v for v in out), flush=True)
