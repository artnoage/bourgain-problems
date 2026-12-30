# Sanity checks (floating point, 160 digits) of the exact identities and of the first-order formulas used in the proof.
import mpmath as mp, random
mp.mp.dps=160
rnd=lambda R=1: mp.mpc(random.uniform(-R,R),random.uniform(-R,R))
def mob(p,l,q): return lambda z: p-l/(z-q)
def lam(g,p,q): # recover lambda of a composed map numerically from g(z)-g(z')
    raise NotImplementedError
random.seed(1)
# 1. cross-ratio identity: 1+U V=(u-v)(uI-v0)/((u-v0)(uI-v))
err=0
for _ in range(200):
    u,v,uI,v0=[rnd(3) for _ in range(4)]
    U=(u-uI)/(u-v0); V=(v-v0)/(uI-v)
    err=max(err,abs(1+U*V-(u-v)*(uI-v0)/((u-v0)*(uI-v))))
print('cross ratio identity, max error',mp.nstr(err,5))
# 2. composition rule lambda_{gh}=lambda_g lambda_h (p_h-q_g)^{-2}, q_{gh}=q_h-lambda_h/(q_g-p_h)
err=0
for _ in range(200):
    pg,lg,qg,ph,lh,qh=[rnd(2) for _ in range(6)]
    g=mob(pg,lg,qg);h=mob(ph,lh,qh)
    L=lg*lh/(ph-qg)**2; Q=qh-lh/(qg-ph)
    z,w=rnd(2),rnd(2)
    lhs=g(h(z))-g(h(w)); rhs=L*(z-w)/((z-Q)*(w-Q))
    err=max(err,abs(lhs-rhs)/abs(rhs))
print('composition rule, max rel error',mp.nstr(err,5))
# 3. product formula for V o E, E=a0 b1 a1 ... bk ak, relative error O(tau)
def test(tau,s,k):
    def pt(): return rnd(1)
    m=0
    for _ in range(50):
        while True:
            p=[pt() for _ in range(2*k+1)]; q=[pt() for _ in range(2*k+1)]
            uI=rnd(3); z,w=pt(),pt()
            ok=min([abs(p[i+1]-q[i]) for i in range(2*k)]+[abs(uI-p[0]),abs(z-q[-1]),abs(w-q[-1])])>0.4
            if ok: break
        ph=[mp.e**(1j*random.uniform(0,6.28)) for _ in range(2*k+1)]
        l=[ (s if i==0 else tau)*ph[i] for i in range(2*k+1)]
        def E(x):
            for i in reversed(range(2*k+1)): x=p[i]-l[i]/(x-q[i])
            return x
        V=lambda v:(v-p[0])/(uI-v)
        # a_j=index 2j, b_j=index 2j-1
        sig=l[0]/(uI-p[0])*tau**k
        for j in range(1,k+1): sig*=l[2*j]
        Z=1
        for j in range(1,k+1):
            Z*=l[2*j-1]/tau/(p[2*j-1]-q[2*j-2])**2/(q[2*j-1]-p[2*j])**2
        mm=lambda z:-1/(z-q[-1])
        r=(V(E(z))-V(E(w)))/(sig*Z*(mm(z)-mm(w)))
        m=max(m,abs(r-1))
    return m
for tau in (mp.mpf('1e-3'),mp.mpf('1e-5'),mp.mpf('1e-7')):
    print('product formula k=3 tau=',mp.nstr(tau,3),' max |ratio-1|/tau =',mp.nstr(test(tau,tau**2,3)/tau,5))
# 4. tangent of C2=U^{-1}(l) at x0 has direction arg(yJ-x0)-arg l ; L* has direction arg(yJ-x0)+pi/2-arg l
err=0
for _ in range(100):
    x0,yJ=rnd(1),rnd(1)+3; phi=random.uniform(0,3.14); c=rnd(0.1)
    # l = c + e^{i phi} R ; U(y)=(y-yJ)/(y-x0) ; y=U^{-1}(w)=(x0 w - yJ)/(w-1)
    w=c+mp.e**(1j*phi)*mp.mpf(10)**20
    y=(x0*w-yJ)/(w-1)
    a=mp.arg(y-x0)-(mp.arg(yJ-x0)-phi)
    err=max(err,abs(mp.sin(a)))
print('tangent of C2 at x0, max |sin error|',mp.nstr(err,5))
