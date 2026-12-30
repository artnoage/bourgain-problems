# test of the identities used in the second derivation of Section 8 on a Schottky group in Isom(H^4)
#   P_s(1-L_s)F = P_s((1-Psi)F)   and   L^2 kernel formula; double precision.
import numpy as np, itertools, math
rng=np.random.default_rng(5)
def J(v): return v/np.sum(v*v,axis=-1,keepdims=True)
def refl(v): return np.eye(4)-2*np.outer(v,v)/v.dot(v)
def randO3():
    q,_=np.linalg.qr(rng.normal(size=(3,3))); O=np.eye(4); O[:3,:3]=q; return O
class M:
    __slots__=('p','q','l','O')
    def __init__(s,p,q,l,O): s.p,s.q,s.l,s.O=p,q,l,O
    def __call__(s,z): return s.p+s.l*(J(z-s.q)@s.O.T)
    def jac(s,z): return s.l/np.sum((z-s.q)**2,axis=-1)
    def inv(s): return M(s.q,s.p,s.l,s.O.T)
    def __mul__(s,h):
        e=h.p-s.q
        return M(s(h.p),h.inv()(s.q),s.l*h.l/e.dot(e),s.O@refl(e)@h.O)
rho=0.33
c=[np.array(v,float) for v in ([.8,0,.1,0],[-.7,.2,0,0],[0,.8,-.3,0],[.1,-.6,.5,0])]
g1=M(c[0],c[1],rho**2,randO3()); g2=M(c[2],c[3],rho**2,randO3())   # one or both may reverse orientation
print("det O:",[round(np.linalg.det(g.O)) for g in (g1,g2)])
gens={1:g1,-1:g1.inv(),2:g2,-2:g2.inv()}
# all reduced words up to length L
def words(L):
    lev=[((a,),gens[a]) for a in gens]; out=list(lev)
    for _ in range(L-1):
        new=[]
        for w,g in lev:
            for a in gens:
                if a!=-w[-1]: new.append((w+(a,),g*gens[a]))
        out+=new; lev=new
    return out
W=words(7)
print("elements:",len(W))
lam=np.array([g.l for _,g in W]); P=np.array([g.p for _,g in W]); Q=np.array([g.q for _,g in W])
O=np.array([g.O for _,g in W])
# exponent of convergence, rough (Bowen/McMullen type by level sums)
def lev_sum(s):
    a=[sum(g.l**s for w,g in W if len(w)==n) for n in (6,7)]
    return a[1]/a[0]
lo,hi=0.05,3
for _ in range(60):
    mid=(lo+hi)/2
    if lev_sum(mid)>1: lo=mid
    else: hi=mid
delta=(lo+hi)/2; print("delta about",round(delta,4))
r=0.004; C1=12.0
idx=[i for i in range(len(W)) if r/C1<=lam[i]<=C1*r]
S=[]
for i in sorted(idx,key=lambda i:-lam[i]):
    if all(np.linalg.norm(P[i]-P[j])>=r for j in S): S.append(i)
print("letters:",len(S))
# cut-off functions on the closed half space R^4_+
def bump(t,a,b):  # 1 for t<=a, 0 for t>=b
    x=np.clip((t-a)/(b-a),0,1)
    f=lambda u: np.where(u>0,np.exp(-1/np.maximum(u,1e-300)),0)
    return f(1-x)/(f(1-x)+f(x))
PS=P[S]
def psis(z):   # values psi_a(z), z shape (n,4)
    d=np.linalg.norm(z[:,None,:]-PS[None],axis=2)/r
    ph=bump(d,C1+2,C1+3); Phi=ph.sum(1)
    h=np.where(Phi>=.5,1/np.maximum(Phi,.5),2.0)    # any bounded h with h(t)=1/t for t>=1/2
    return ph*h[:,None]
s=2.6+3.0j
F=lambda z: np.cos(3*z[...,0]+z[...,1])+1j*z[...,2]/(1+np.sum(z*z,axis=-1))+z[...,3]
SM=[W[i][1] for i in S]
def Ls(F,z):
    z=np.atleast_2d(z); out=np.zeros(len(z),complex)
    for k,a in enumerate(SM):
        az=a(z); near=np.linalg.norm(az-a.p,axis=1)<(C1+3)*r
        if near.any():
            pa=psis(az[near])[:,k]
            out[near]+=a.jac(z[near])**s*pa*F(az[near])
    return out
z0=np.array([[.05,.1,.02,.35]])
# gamma z0 for all gamma (identity included)
jac=np.concatenate([[1.0],lam/np.sum((z0-Q)**2,axis=1)])
v=(z0-Q); v=v/np.sum(v*v,axis=1,keepdims=True)
gz=np.concatenate([z0,P+lam[:,None]*np.einsum('nij,nj->ni',O,v)])
Psi=np.concatenate([psis(gz[i:i+2000]).sum(1) for i in range(0,len(gz),2000)])
lhs=np.sum(jac**s*(F(gz)-np.concatenate([Ls(F,gz[i:i+2000]) for i in range(0,len(gz),2000)])))
rhs_terms=jac**s*(1-Psi)*F(gz)
rhs=np.sum(rhs_terms)
print("P_s(1-L_s)F =",lhs); print("finite sum  =",rhs, " number of nonzero terms:",int(np.sum(np.abs(1-Psi)>1e-12)))
print("P_sF itself =",np.sum(jac**s*F(gz)),"  tail size ~",np.sum(jac[-4*3**6:]**s.real))
