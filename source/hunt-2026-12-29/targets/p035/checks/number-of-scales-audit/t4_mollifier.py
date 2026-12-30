# Second derivation of Theorem 4: f(x,s) = s^lam/lam! * (g * G_s)(x), G_s = Gaussian of variance s^2 (instead of a compactly supported kernel).
# Test functions g(x) = |x|^j/j! or sgn(x)x^j/j! (g^{(j)} = +-1 with a jump): f is homogeneous of degree lam+j=k, so all derivatives of order k are
# homogeneous of degree 0: boundedness on the half circle is exactly the claim.  Symbolic derivatives, values with mpmath.
import sympy as sp, mpmath as mp
x=sp.symbols('x',real=True); s=sp.symbols('s',positive=True)
def conv(j):
    # u_j = g_j * G_s, g_j^{(j)} = sgn ;  u_0 = erf(x/(s sqrt2)); u_j' = u_{j-1}; u_j homogeneous of degree j
    phi=sp.exp(-x**2/(2*s**2))/sp.sqrt(2*sp.pi)
    u=[sp.erf(x/(s*sp.sqrt(2)))]
    # recursion:  j*u_j = x*u_{j-1} + s^2*u_{j-2}  (heat polynomials), with u_{-1} = 2*phi/s
    um1=2*phi/s
    prev2,prev1=um1,u[0]
    for i in range(1,j+1):
        cur=(x*prev1+s**2*prev2)/i
        prev2,prev1=prev1,cur
    return sp.simplify(prev1)
for k in range(1,5):
    for j in range(1,k+1):
        lam=k-j; u=conv(j)
        # check the recursion: u_j' = u_{j-1}
        assert sp.simplify(sp.diff(u,x)-conv(j-1))==0
        f=s**lam/sp.factorial(lam)*u
        worst=0
        for l in range(k+1):
            D=sp.lambdify((x,s),sp.diff(f,x,k-l,s,l) if k-l>0 and l>0 else (sp.diff(f,x,k) if l==0 else sp.diff(f,s,k)),'mpmath')
            for i in range(1,400):
                th=mp.pi*i/400
                v=abs(D(mp.cos(th),mp.sin(th))); worst=max(worst,v)
        # trace: d_s^lam f -> g as s->0
        T=sp.lambdify((x,s),sp.diff(f,s,lam) if lam>0 else f,'mpmath')
        g=lambda t: (mp.sign(t)*t**j/mp.factorial(j))
        err=max(abs(T(mp.mpf(t),mp.mpf('1e-6'))-g(mp.mpf(t))) for t in (-1,-0.3,0.2,0.7))
        print("k=%d j=%d: sup of |k-th derivatives| on the half circle = %s, trace error at s=1e-6: %s"%(k,j,mp.nstr(worst,5),mp.nstr(err,3)))
