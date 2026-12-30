"""
Test 2: (i) identity (7.21) with random trigonometric polynomials, exact in x and with analytic t-derivatives;
(ii) the operator identity rho*A*rho*(1-dxx) = rho A_1 rho + 2 rho A dx rho' - rho A rho'' ;
(iii) equation (7.19) and its analogue for (NLS^rho): drift(v)+control-drift(u) tested against the right side.
All functions are 2*pi periodic (L=1) with a fine grid.
"""
import numpy as np
rng = np.random.default_rng(2)
nx = 1024
x = 2*np.pi*np.arange(nx)/nx
dx = 2*np.pi/nx
q = np.fft.fftfreq(nx, d=1.0/nx)
F = np.fft.fft; iF = np.fft.ifft
mul = lambda s, f: iF(F(f)*s)
D = lambda f, j=1: mul((1j*q)**j, f)
def rnd(nmin, nmax, cplx=True):
    c = np.zeros(nx, complex)
    for n in range(-nmax, nmax+1):
        if abs(n) >= nmin:
            c[n % nx] = (rng.normal()+1j*rng.normal())/(1+abs(n))**0.5
    f = iF(c)*nx
    return f if cplx else f.real.astype(complex)

# ---- (i)
B0, B1 = rnd(0, 9), rnd(0, 9)                  # B(t)=B0+t B1, at t=0
f, g = rnd(5, 40), rnd(5, 40)
rf, rg = rnd(5, 40), rnd(5, 40)
ft = 1j*D(f, 2)+rf; gt = 1j*D(g, 2)+rg
with np.errstate(divide='ignore'):
    s = np.where(q != 0, 1.0/np.where(q == 0, 1, q)**2, 0)
I = lambda h: mul(s, h)
integ = lambda h: np.sum(h)*dx
cj = np.conj
J = integ(B0*cj(f)*cj(g))
dt_term = integ(B1*cj(I(f))*cj(g)+B0*cj(I(ft))*cj(g)+B0*cj(I(f))*cj(gt))
rhs = dt_term-integ(B1*cj(I(f))*cj(g))-1j*integ(D(B0)*(cj(I(f))*D(cj(g))-D(cj(I(f)))*cj(g)))-integ(B0*(cj(I(rf))*cj(g)+cj(I(f))*cj(rg)))
print("(7.21) residual:", abs(2j*J-rhs)/abs(J))

# ---- (ii)
for k in (1, 2, 3):
    A = lambda h: mul((1+q**2)**(-float(k)), h)
    A1 = lambda h: mul((1+q**2)**(1-float(k)), h)
    rho = 0.4+0.3*np.cos(x)+0.2*np.sin(3*x)
    r1 = D(rho+0j).real; r2 = D(rho+0j, 2).real
    h = rnd(0, 60)
    lhs = rho*A(rho*(h-D(h, 2)))
    rh = rho*A1(rho*h)+2*rho*A(D(r1*h))-rho*A(r2*h)
    print("(2) k=", k, np.max(abs(lhs-rh))/np.max(abs(lhs)))

# ---- (iii)
def bump(z):
    out = np.zeros_like(z); m = (z > 0) & (z < 1)
    out[m] = np.exp(-1/z[m])
    return out
def step(z):   # smooth: 0 for z<=0, 1 for z>=1
    a = np.where(z > 0, np.exp(-1/np.maximum(z, 1e-9)), 0.0); b = np.where(z < 1, np.exp(-1/np.maximum(1-z, 1e-9)), 0.0)
    return a/(a+b)
rhosym = lambda xi: 1-step((abs(xi)-1)*8)     # 1 on [-1,1], 0 outside [-9/8,9/8]
Ple = lambda N, h: mul(rhosym(q/N), h)
def Q(M, N1, h):
    return Ple(N1, h) if M == N1 else Ple(M, h)-Ple(M/2, h)
K = 200
Pi = lambda h: mul((abs(q) <= K).astype(float), h)
for p in (2, 3, 7):
    v = Pi(rnd(0, 180)); v = v/np.max(abs(v))*1.7
    u = rnd(0, 300); u = 0.9*u/np.max(abs(u)) + 0.8*v
    fp = lambda z: abs(z)**(p-1)*z
    w = v-u
    th, wq = np.polynomial.legendre.leggauss(60); th = (th+1)/2; wq = wq/2
    a = sum(wj*(p+1)/2*abs(u+t*w)**(p-1) for t, wj in zip(th, wq))
    b = sum(wj*(p-1)/2*np.where(abs(u+t*w) > 0, abs(u+t*w)**(p-3.0), 0)*(u+t*w)**2 for t, wj in zip(th, wq))
    G = fp(v)-fp(u)
    N1 = 8
    eta = 0.5*(1+np.cos(x)); eta = eta**2
    k = 2
    A = lambda h: mul((1+q**2)**(-float(k)), h)
    A1 = lambda h: mul((1+q**2)**(1-float(k)), h)
    # constant thermostat
    kap = 0.3
    bfl = Ple(N1, b)
    Xi = 1j*bfl*cj(Ple(4*N1, w))+kap*Ple(4*N1, A(G))
    dv = 1j*D(v, 2)-1j*Pi(fp(v))-kap*A(v-D(v, 2)+Pi(fp(v)))+Pi(eta*Xi)
    du = 1j*D(u, 2)-1j*fp(u)-kap*A(u-D(u, 2)+fp(u))
    for M in (8, 16, 32, 64):
        wM = Q(M, N1, w)
        lhs = Q(M, N1, dv-du)
        rhs = 1j*D(wM, 2)-1j*Q(M, N1, G)-kap*Q(M, N1, A1(w)+A(G))+Q(M, N1, eta*Xi)
        # decomposition used in (e)/(f)
        gM = Ple(4*N1, wM)
        QX = 1j*eta*bfl*cj(gM)+1j*(Q(M, N1, eta*bfl*cj(Ple(4*N1, w)))-eta*bfl*Q(M, N1, cj(Ple(4*N1, w)))) \
             + kap*eta*Ple(4*N1, Q(M, N1, A(G)))+kap*(Q(M, N1, eta*Ple(4*N1, A(G)))-eta*Q(M, N1, Ple(4*N1, A(G))))
        print("p", p, "J' M", M, np.max(abs(lhs-rhs))/np.max(abs(lhs)), np.max(abs(QX-Q(M, N1, eta*Xi)))/np.max(abs(QX)))
    # space dependent thermostat (rho = rho_L here)
    rho = 0.55+0.3*np.cos(x)+0.1*np.sin(3*x)
    th0 = step((abs(np.angle(np.exp(1j*x)))-0.3)/0.4)
    g = A(rho*G)
    L_ = lambda h: rho*A(rho*(h-D(h, 2)))
    hh = eta*Ple(4*N1, g)+1j/rho*th0*eta*bfl*cj(Ple(4*N1, w))   # = sqrt2 A^{1/2} h
    etaXi = rho*hh
    dv = 1j*D(v, 2)-1j*Pi(fp(v))-Pi(rho*A(rho*(v-D(v, 2)+Pi(fp(v)))))+Pi(rho*hh)
    du = 1j*D(u, 2)-1j*fp(u)-rho*A(rho*(u-D(u, 2)+fp(u)))
    for M in (8, 16, 32, 64):
        wM = Q(M, N1, w)
        lhs = Q(M, N1, dv-du)
        eM = Q(M, N1, rho*A(rho*(fp(v)-Pi(fp(v)))))
        rhs = 1j*D(wM, 2)-1j*Q(M, N1, G)-Q(M, N1, L_(w))-Q(M, N1, rho*A(rho*G))+Q(M, N1, etaXi)+eM
        b_terms = -1j*b*cj(wM)+1j*th0*eta*bfl*cj(wM)
        b_text = -1j*((1-eta)*b+eta*(b-bfl)+(1-th0)*eta*bfl)*cj(wM)
        print("p", p, "K' M", M, np.max(abs(lhs-rhs))/np.max(abs(lhs)), np.max(abs(b_terms-b_text)), "e_M", np.max(abs(eM)))
