# Model for p=1 (d=4: S^1 and S^2 linked in S^4) and p=2 (d=6: S^2 and S^3 linked in S^6):
# free product of G0 (acts on H^{p+1}, limit set in the p-sphere C) and G1 (acts on H^{p+2}, limit set in the (p+1)-sphere Sig).
# u inside a G1-block, v inside a G0-block: windows whose bilinear phase is (almost) zero. We test the conclusions of Section 5:
#  (5.2), Lemma 5.4 (a),(b),(c), Prop 5.5(a),(b), type N of Prop 5.8, Lemma 5.11, and formula (4.3).
import sys, random, itertools
from mpmath import mp, mpf, matrix, sqrt, cosh, sinh, eye, zeros, norm, qr, svd_r, cos, sin
mp.dps=90
random.seed(7)
p=int(sys.argv[1]) if len(sys.argv)>1 else 2
d=2*p+2
def rnd(): return mpf(random.gauss(0,1))
def dot(a,b): return sum(a[i]*b[i] for i in range(len(a)))
def nrm(a): return sqrt(dot(a,a))
def orth(rows):   # Gram-Schmidt, list of vectors
    out=[]
    for r in rows:
        r=list(r)
        for _ in range(2):
            for o in out:
                c=dot(r,o); r=[x-c*y for x,y in zip(r,o)]
        n=nrm(r)
        if n>mpf(10)**(-60): out.append([x/n for x in r])
    return out
def randSO(n):
    M=orth([[rnd() for _ in range(n)] for _ in range(n)])
    return matrix(M)
def lor(rowsblock, idx, n):   # embed
    M=eye(n)
    for a,i in enumerate(idx):
        for b,j in enumerate(idx): M[i,j]=rowsblock[a,b]
    return M
def loxo(k,tau):  # random loxodromic of SO(1,k), as (k+1)x(k+1) matrix: K1 * boost(tau) * K2
    K1=lor(randSO(k),list(range(1,k+1)),k+1); K2=lor(randSO(k),list(range(1,k+1)),k+1)
    B=eye(k+1); B[0,0]=cosh(tau); B[1,1]=cosh(tau); B[0,1]=sinh(tau); B[1,0]=sinh(tau)
    return K1*B*K2
n=d+2
# coordinates: 0 ; 1..p+1 (P0, p-sphere) ; p+2..2p+3 (P1, (p+1)-sphere)
P0=list(range(1,p+2)); P1=list(range(p+2,2*p+4)); assert len(P0)+len(P1)==d+1
tau=mpf(9)
A=[lor(loxo(p+1,tau),[0]+P0,n) for _ in range(3)]
Bm=[lor(loxo(p+2,tau),[0]+P1,n) for _ in range(3)]
def linv(M):
    G=eye(n); 
    for i in range(1,n): G[i,i]=-1
    return G*M.T*G
Q=lor(randSO(d+1),list(range(1,d+2)),n)
# v(x)=(x,|x|^2,1) -> Lorentz (s+t, 2h, s-t)
L=zeros(n)
L[0,d]=1; L[0,d+1]=1
for i in range(d): L[1+i,i]=2
L[d+1,d]=1; L[d+1,d+1]=-1
Li=L**-1
def tilde(M): return Li*Q.T*M*Q*L
gens={}
for i in range(3):
    gens[('A',i,1)]=tilde(A[i]); gens[('A',i,-1)]=tilde(linv(A[i]))
    gens[('B',i,1)]=tilde(Bm[i]); gens[('B',i,-1)]=tilde(linv(Bm[i]))
def vv(x): return matrix(list(x)+[dot(x,x),mpf(1)])
def act(M,x): w=M*vv(x); return [w[i]/w[d+1] for i in range(d)]
class El:
    def __init__(s,word):
        s.w=word; M=eye(n)
        for g in word: M=M*gens[g]
        s.M=M
        Mi=eye(n)
        for g in reversed(word): Mi=Mi*gens[(g[0],g[1],-g[2])]
        s.Mi=Mi
        o=zeros(n,1); o[d]=1
        w=M*o; s.p=[w[i]/w[d+1] for i in range(d)]
        w=Mi*o; s.q=[w[i]/w[d+1] for i in range(d)]
        s.O=zeros(d); s.lam=None
        for j in range(d):
            h=[mpf(0)]*d; h[j]=mpf(1)
            im=act(M,[a+b for a,b in zip(s.q,h)]); df=[a-b for a,b in zip(im,s.p)]
            l=nrm(df); s.lam=l
            for i in range(d): s.O[i,j]=df[i]/l
def J(v): q=dot(v,v); return [x/q for x in v]
def sub(a,b): return [x-y for x,y in zip(a,b)]
def Oap(O,v): 
    r=O*matrix(v); return [r[i] for i in range(d)]
def OTap(O,v):
    r=O.T*matrix(v); return [r[i] for i in range(d)]
def refl(v,u): c=2*dot(v,u)/dot(v,v); return [a-c*b for a,b in zip(u,v)]
def proj(B,v): # B orthonormal list
    out=[mpf(0)]*len(v)
    for b in B:
        c=dot(b,v); out=[x+c*y for x,y in zip(out,b)]
    return out
def incl(U,W):  # || P_{W^perp} P_U ||, U,W orthonormal lists
    M=matrix([sub(u,proj(W,u)) for u in U]); s=svd_r(M,compute_uv=False); return max(s[i] for i in range(len(s)))
def ov(U,W): # ||P_W P_U||
    M=matrix([[dot(u,w) for w in W] for u in U]); s=svd_r(M,compute_uv=False); return max(s[i] for i in range(len(s)))
def comp(U,m=d): # orthogonal complement
    B=[list(u) for u in U]; k=len(B); 
    for j in range(m):
        e=[mpf(0)]*m; e[j]=mpf(1); r=e
        for _ in range(2): r=sub(r,proj(B,r))
        if nrm(r)>mpf('1e-3'): 
            c=nrm(r); B.append([x/c for x in r])
        if len(B)==m: break
    # may miss directions for badly placed axes; complete with random vectors
    while len(B)<m:
        r=[rnd() for _ in range(m)]
        for _ in range(3): r=sub(r,proj(B,r))
        c=nrm(r); B.append([x/c for x in r])
    return B[k:]
def redword(typ,k,last=None,avoid_first=None):
    w=[]
    while len(w)<k:
        g=(typ,random.randrange(3),random.choice((1,-1)))
        if w and w[-1][0]==g[0] and w[-1][1]==g[1] and w[-1][2]==-g[2]: continue
        w.append(g)
    return w
f=lambda x: mp.nstr(x,3)
def sphere_dir(cols, y):
    """cols: spanning vectors (in v-space) of a sphere subspace L; tangent plane at y in R^d (y on the sphere)."""
    # tangent vectors: h with D_y h in L ; L cap F(y,R^d) = {w in L: B(w,v(y))=0}; h = first part minus multiple of y
    BL=orth(cols); k=len(BL)
    vy=vv(y)
    def Bf(a,b): return -2*sum(a[i]*b[i] for i in range(d))+a[d]*b[d+1]+a[d+1]*b[d]
    c=[Bf(b,vy) for b in BL]
    # kernel of c in R^k
    cn=nrm(c); K=comp([[x/cn for x in c]],k)
    hs=[]
    for kk in K:
        w=[sum(kk[a]*BL[a][i] for a in range(k)) for i in range(d+2)]
        hs.append([w[i]-w[d+1]*y[i] for i in range(d)])   # subtract multiple of v(y): last coordinate 1
    # remove the direction v(y) itself
    out=[]
    for h in hs:
        r=h
        for _ in range(2):
            for o_ in out: r=[a-dot(h if _==0 else r,o_)*b for a,b in zip(r,o_)]
        if nrm(r)>mpf(10)**(-40): c=nrm(r); out.append([x/c for x in r])
    return out
# span of the two spheres in v-space
def lorvec_to_v(z): w=Li*Q.T*matrix(z); return [w[i] for i in range(d+2)]
def basisvec(i): z=[mpf(0)]*n; z[i]=mpf(1); return z
SPH_p=[lorvec_to_v(basisvec(i)) for i in [0]+P0]     # p-sphere C, dim p+2
SPH_p1=[lorvec_to_v(basisvec(i)) for i in [0]+P1]    # (p+1)-sphere Sig, dim p+3
def run(kB,kA,trial):
    mB=redword('B',kB); mA=redword('A',kA); m=El(mB+mA)
    # left data: l with last letters in B ; y arbitrary. y_u=l^{-1}(y)
    def left():
        while True:
            l=redword('A',1)+redword('B',3)
            if l[-1][1]==mB[0][1] and l[-1][2]==-mB[0][2]: continue
            break
        y=act(El(redword('A',2)+redword('B',2)).M,[rnd() for _ in range(d)])
        return y,El(l)
    def right():
        while True:
            R=redword('A',3)+redword('B',1)+redword('A',1)
            if R[0][1]==mA[-1][1] and R[0][2]==-mA[-1][2]: continue
            break
        return El(R)
    Ls=[left() for _ in range(p+4)]; Rs=[right() for _ in range(p+4)]
    yu=[act(l.Mi,y) for y,l in Ls]; xv=[R.p for R in Rs]
    a=[sub(J(sub(yu[j],m.p)),J(sub(yu[0],m.p))) for j in range(1,len(yu))]
    b=[sub(J(sub(xv[j],m.q)),J(sub(xv[0],m.q))) for j in range(1,len(xv))]
    mx=max(abs(dot(x,Oap(m.O,z)))/(nrm(x)*nrm(z)) for x in a for z in b)
    # rank of the chords
    sa=svd_r(matrix([[t/nrm(x) for t in x] for x in a]),compute_uv=False); sb=svd_r(matrix([[t/nrm(x) for t in x] for x in b]),compute_uv=False)
    V=orth(a[:p+1]); N=comp(V)                 # value at x_u ~ p_m
    Rf=orth(b[:p])
    print(f'p={p} |m|=({kB},{kA}) lam_m={f(m.lam)}  max cos(a,O_m b)={f(mx)};  sing.values chords a:',[f(sa[i]) for i in range(min(len(sa),p+3))],' chords b:',[f(sb[i]) for i in range(min(len(sb),p+2))])
    print('   Lemma 5.4(b)/5.5(b): O_m[R] in N=V^perp up to',f(incl([Oap(m.O,r) for r in Rf],N)))
    # planes along the orbit of the path (y0;l0,m,R0): letters
    y0,l0=Ls[0]; R0=Rs[0]; word=l0.w+m.w+R0.w; u=len(l0.w); v=u+len(m.w)
    ys=[y0]; 
    for g in word: ys.append(act(gens[(g[0],g[1],-g[2])],ys[-1]))
    xs=[None]*(len(word)); 
    xs[len(word)-1]=El(word[-1:]).p
    for i in range(len(word)-2,-1,-1): xs[i]=act(gens[word[i]],xs[i+1])
    # transport of N from x_u: N^x_{i+1}=o(e,x_{i+1})^{-1} N^x_i, o(e,x)=O_e R_{x-q_e}
    Nx={u:N}
    for i in range(u,len(word)-1):
        e=El([word[i]]); Nx[i+1]=orth([refl(sub(xs[i+1],e.q),OTap(e.O,h)) for h in Nx[i]])
    for i in range(u-1,-1,-1):
        e=El([word[i]]); Nx[i]=orth([Oap(e.O,refl(sub(xs[i+1],e.q),h)) for h in Nx[i+1]])
    Ny={i:orth([refl(sub(xs[i],ys[i]),h) for h in Nx[i]]) for i in Nx}
    c=u+kB
    out=[]
    for i in range(0,len(word)-1):
        # nearest sphere statements: distance of v(y_i),v(x_i) from Sig and C
        def dist(z,S): 
            BB=orth(S); w=list(vv(z)); return nrm(sub(w,proj(BB,w)))
        s1=max(dist(ys[i],SPH_p1),dist(xs[i],SPH_p1)); s0=max(dist(ys[i],SPH_p),dist(xs[i],SPH_p))
        res=''
        # directions of S(y_i,x_i;N_i) compared with Sig / C : test y_i,x_i in Sig^[..] and dir_i(Sig)=N or N^perp
        if s1<mpf('1e-6'):
            yy=ys[i]; T=sphere_dir(SPH_p1+[],yy) if False else None
            T=dir_at(SPH_p1,yy)
            res+=f' Sig: |P_N dir(Sig)|={f(ov(T,Ny[i]))}, dist to N^perp={f(incl(T,comp(Ny[i])))}'
        if s0<mpf('1e-6'):
            T=dir_at(SPH_p,ys[i]); res+=f' C: dist(dir C in N)={f(incl(T,Ny[i]))}, |P_N dir C|={f(ov(T,Ny[i]))}'
        out.append(f'   i={i}{" (u)" if i==u else ""}{" (c)" if i==c else ""}{" (v)" if i==v else ""} e_i+1={word[i][0]} d(Sig)={f(s1)} d(C)={f(s0)}'+res)
    print('\n'.join(out))
    # (4.3): N_u^x = O_m N_v
    print('   (4.3) d(N_u^x,O_m N_v)=',f(incl(orth([Oap(m.O,h) for h in Ny[v]]),Nx[u])))
    return m
def dir_at(S,y):
    # tangent plane at (approximately) y of the sphere S: orthogonal projection of kernel of B(.,v(y)) , modulo v(y)
    BL=orth(S); k=len(BL); vy=list(vv(y)); 
    # nearest point of L to v(y)
    def Bf(a,b): return -2*sum(a[i]*b[i] for i in range(d))+a[d]*b[d+1]+a[d+1]*b[d]
    c=[Bf(b,vy) for b in BL]; cn=nrm(c); K=comp([[x/cn for x in c]],k)
    hs=[]
    for kk in K:
        w=[sum(kk[a]*BL[a][i] for a in range(k)) for i in range(d+2)]
        hs.append([w[i]-w[d+1]*y[i] for i in range(d)])
    # hs has k-1 vectors spanning dim k-2 (v(y) direction gives 0): take the k-2 main singular directions
    H=matrix(hs); U_,S_,V_=svd_r(H); r=k-2
    return [[V_[i,j] for j in range(d)] for i in range(r)]
for (kB,kA) in ((3,3),(5,5)):
    run(kB,kA,0)
