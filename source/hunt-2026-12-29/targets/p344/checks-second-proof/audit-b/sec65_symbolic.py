# Exact symbolic check of Section 6.5 of SECOND-PROOF-ALL-DIMENSIONS.md
# (n,r) = (3,1),(3,2),(4,2),(4,3); index i with C_i = 1, all other C_k symbolic, R symbolic.
import sympy as sp, itertools, sys, time, random
sp.init_printing(False)

def run(n, r, i, symbolic=True, seed=0):
    """i is 0-based index of the wave with C_i=1"""
    rnd = random.Random(seed)
    t0=time.time()
    R = sp.Symbol('R', positive=True)
    Csym = [sp.Symbol(f'C{j+1}', positive=True) for j in range(r)]
    C = [sp.Integer(1) if j==i else Csym[j] for j in range(r)]
    v = sp.Matrix([C[j] if j<r else 0 for j in range(n)])
    ks = [j for j in range(r) if j!=i]
    def E(j):
        m = sp.zeros(n,1); m[j]=1; return m
    # basis of v^perp inside span(e_1..e_r):  u_k = e_k - C_k e_i
    u = {k: E(k)-C[k]*E(i) for k in ks}
    assert all(sp.simplify((v.T*u[k])[0])==0 for k in ks)
    cnt=[0]
    def par(name):
        cnt[0]+=1
        if symbolic: return sp.Symbol(name, real=True)
        return sp.Rational(rnd.randint(-9,9), rnd.randint(1,9))
    # B = sum S_kk' u_k u_k'^T + identity on V
    B = sp.zeros(n,n)
    for a,k in enumerate(ks):
        for b,k2 in enumerate(ks):
            if b<a: continue
            s = par(f's{k+1}{k2+1}')
            if not symbolic and a==b: s = abs(s)+20
            if a==b: B += s*u[k]*u[k].T
            else: B += s*(u[k]*u[k2].T+u[k2]*u[k].T)
    for j in range(r,n): B += E(j)*E(j).T
    assert sp.simplify(B*v)==sp.zeros(n,1)
    # labels / values g_iota in v^perp
    def perp(name):
        g = sp.zeros(n,1)
        for k in ks: g += par(f'{name}_{k+1}')*u[k]
        for j in range(r,n): g += par(f'{name}_{j+1}')*E(j)
        return g
    g = {j: perp(f'g{j+1}') for j in range(r)}
    d0 = sp.Matrix([par(f'd{j+1}') for j in range(n)])
    g[r] = g[i] + R*B*d0           # g_{r+1}
    nn = {j: E(j)+2*C[j]*g[j] for j in range(r)}
    N0 = sp.zeros(n,n)
    for j in range(r): N0[j,:] = nn[j].T
    for j in range(r,n): N0[j,j]=1
    Diag = sp.eye(n); Diag[i,i]=R
    N0inv = N0.inv().applyfunc(sp.cancel)
    U = (N0inv*Diag).applyfunc(sp.cancel)
    Bp = (U.T*B*U).applyfunc(sp.cancel)
    H = {j:E(j) for j in range(r)}
    H[r] = (E(i)+2*U.T*B*d0).applyfunc(sp.cancel)
    # Z_0 = {x in V: H_{r+1}.x = 0}
    dimZ0 = n-r-1
    if dimZ0==0: Z0=[]
    else:
        # basis of Z_0 in V: with coefficients h_j = H_{r+1}.e_j, j>r : take y_j = h_{r} e_j - h_j e_r , (j>r+1) (0-based r)
        h=[H[r][j] for j in range(n)]
        Z0=[ (h[r]*E(j)-h[j]*E(r)) for j in range(r+1,n)]
    # Gram-Schmidt with respect to B' (only needed for dim<=1 here)
    assert dimZ0<=1
    gam=[None]*n
    if dimZ0==1:
        y=Z0[0]; nor2=sp.cancel((y.T*Bp*y)[0])
        # keep y un-normalised: use formal symbol nrm with nrm^2 = nor2
        nrm=sp.Symbol('nrm', positive=True)
        gam[n-1]=y/nrm
    # gamma_iota, iota<=r+1: H_iota'.gamma = delta, gamma^T B' y = 0
    rows=[H[j].T for j in range(r+1)]
    if dimZ0==1: rows.append((Bp*Z0[0]).T.applyfunc(sp.cancel))
    A=sp.Matrix.vstack(*rows).applyfunc(sp.cancel)
    Ainv=A.inv().applyfunc(sp.cancel)
    for j in range(r+1): gam[j]=Ainv[:,j]
    Gam=sp.Matrix.hstack(*gam)
    P=(R*U*Gam).applyfunc(sp.cancel)
    def simp(M):
        M=M.applyfunc(sp.together)
        if dimZ0==1:
            M=M.applyfunc(lambda e: sp.cancel(sp.expand(e).subs(nrm**2,nor2)))
            # remaining even powers of nrm
            def red(e):
                e=sp.together(e)
                num,den=sp.fraction(e)
                num=sp.expand(num); den=sp.expand(den)
                def r1(p):
                    p=sp.Poly(p,nrm)
                    res=0
                    for (k,),c in p.terms():
                        res+= c*nor2**(k//2)*nrm**(k%2)
                    return res
                return sp.cancel(sp.together(r1(num)/r1(den)))
            M=M.applyfunc(red)
        else:
            M=M.applyfunc(sp.cancel)
        return M
    res={}
    vnew=sp.zeros(n,1)
    Cnew={}
    for j in range(r):
        Cnew[j]= sp.Integer(1) if j==i else C[j]*R
    Cnew[r]=sp.Integer(1)
    for j in range(r+1): vnew[j]=Cnew[j]
    Bnew=simp(Gam.T*Bp*Gam)
    res['P v_new = R^2 v'] = simp(P*vnew-R**2*v)==sp.zeros(n,1)
    res['B_new v_new = 0'] = simp(Bnew*vnew)==sp.zeros(n,1)
    for j in range(r+1,n):
        res[f'B_new e_{j+1} = e_{j+1}'] = simp(Bnew*E(j)-E(j))==sp.zeros(n,1)
    # gradient of w_new at the reference value of g : P^T (e/C + 2 g_iota)/R^2 = e_iota/Cnew
    for j in range(r+1):
        src = i if j==r else j
        grad = simp(P.T*(E(src)/C[src]+2*g[j])/R**2 - E(j)/Cnew[j])
        res[f'gradient index {j+1}'] = grad==sp.zeros(n,1)
    # full polynomial identity: w(PZ)/R^2 - [Z_iota/Cnew + 2 gamma_new.Z + Z^T Bnew Z] constant in Z
    Z=sp.Matrix(sp.symbols(f'Z1:{n+1}', real=True))
    gamma0={j:perp(f'q{j+1}') for j in range(r)}   # gamma^omega in v^perp (S3)
    for j in range(r+1):
        src = i if j==r else j
        gm = gamma0[src]
        z=P*Z
        # coefficients of the linear and quadratic part
        lin_old = (P.T*(E(src)/C[src]+2*gm))/R**2
        gamma_new = P.T*(gm-g[j])/R**2
        lin_new = E(j)/Cnew[j]+2*gamma_new
        res[f'linear part of w_new, index {j+1}'] = simp(lin_old-lin_new)==sp.zeros(n,1)
        res[f'(S3) gamma_new.v_new=0, index {j+1}'] = simp(gamma_new.T*vnew)==sp.zeros(1,1)
    res['quadratic part of w_new'] = simp(P.T*B*P/R**2-Bnew)==sp.zeros(n,n)
    print(f'n={n} r={r} i={i+1} symbolic={symbolic} seed={seed} time={time.time()-t0:.1f}s')
    ok=all(res.values())
    for k,val in res.items(): print('   ',k,':',val)
    print('   ALL OK' if ok else '   *** FAILURE ***')
    return ok

if __name__=='__main__':
    ok=True
    ok&=run(3,1,0,True)
    ok&=run(3,2,0,True)
    ok&=run(3,2,1,True)
    for seed in range(4):
        ok&=run(4,2,seed%2,False,seed)
        ok&=run(4,3,seed%3,False,seed)
    print('OVERALL', ok)
