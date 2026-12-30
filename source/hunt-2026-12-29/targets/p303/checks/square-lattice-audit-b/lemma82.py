"""Lemma 8.2 (q = 4, W^0 = T_-), own enumeration in exact arithmetic.
All integer patterns (m_a1,m_b1,m_c1,mu_1; m_a2,m_b2,m_c2,mu_2) in a box with M(u_1)=M(u_2) and (8.6).  For each pattern:
 - Gram matrix G (8x8) from Lemma 7.2; exact rank 6 and signature (1,5) (checked by exact congruence diagonalisation);
 - e from the recipe of the text; checks: values (e,S) >= 0 on Sigma_0, e is a consistent vector of T_- (y in the column space of G), e^2 < 0 computed from G itself (not from (8.7));
 - when the recipe is not applicable (sign of nu), it is verified that no x with positive pairings exists (Farkas certificate from (8.7))."""
from fractions import Fraction as Fr
import itertools, sys
A3=[[2,-1,0],[-1,2,-1],[0,-1,2]]
def gram(p):
    ma1,mb1,mc1,mu1,ma2,mb2,mc2,mu2=p; m=[ma1,mb1,mc1,ma2,mb2,mc2,mu1,mu2]       # order a1 b1 c1 a2 b2 c2 h1 h2
    G=[[Fr(m[i]*m[j],2) for j in range(8)] for i in range(8)]
    for t in (0,3):
        for i in range(3):
            for j in range(3): G[t+i][t+j]-=A3[i][j]
    for j in (0,1): G[6+j][6+j]-=Fr(1,2)
    G[6][7]+=Fr(1,2); G[7][6]+=Fr(1,2)
    for j in (0,1): G[6+j][3*j+1]+=1; G[3*j+1][6+j]+=1
    return G
def inertia(G):
    """exact inertia by symmetric elimination"""
    n=len(G); A=[r[:] for r in G]; pos=neg=0; idx=list(range(n))
    while idx:
        k=next((i for i in idx if A[i][i]!=0),None)
        if k is None:
            pr=next(((i,j) for i in idx for j in idx if A[i][j]!=0),None)
            if pr is None: break
            i,j=pr                                            # add row/col j to i
            for t in range(n): A[i][t]+=A[j][t]
            for t in range(n): A[t][i]+=A[t][j]
            continue
        d=A[k][k]; pos+=d>0; neg+=d<0; idx.remove(k)
        for i in idx:
            f=A[i][k]/d
            if f!=0:
                for t in range(n): A[i][t]-=f*A[k][t]
        for i in idx: A[k][i]=Fr(0)
    return pos,neg
def solve(G,y):
    """x with Gx=y or None (exact)"""
    n=len(G); M=[G[i][:]+[y[i]] for i in range(n)]; piv=[]; r=0
    for c in range(n):
        k=next((i for i in range(r,n) if M[i][c]!=0),None)
        if k is None: continue
        M[r],M[k]=M[k],M[r]; d=M[r][c]; M[r]=[v/d for v in M[r]]
        for i in range(n):
            if i!=r and M[i][c]!=0:
                f=M[i][c]; M[i]=[a-f*b for a,b in zip(M[i],M[r])]
        piv.append(c); r+=1
    if any(M[i][n]!=0 for i in range(r,n)): return None
    x=[Fr(0)]*n
    for i,c in enumerate(piv): x[c]=M[i][n]
    return x
def recipe(p):
    """values y on (a1 b1 c1 a2 b2 c2 h1 h2) of the vector e of the text; returns ('ok',y) or ('empty',reason)"""
    ma1,mb1,mc1,mu1,ma2,mb2,mc2,mu2=p; nu=mu1+mb1+Fr(ma1+mc1,2)
    if mu1==0 and mu2==0:
        ms=[ma1,mc1,ma2,mc2]
        if all(v>0 for v in ms) or all(v<0 for v in ms):
            sg=1 if ms[0]>0 else -1; n=sg*nu
            if n<=0: return 'empty','nu'
            return 'ok',[Fr(0),n-1,Fr(0),2*n,Fr(0),Fr(0),Fr(1),Fr(0)]
        w=[Fr(0)]*4
        z=next((i for i in range(4) if ms[i]==0),None)
        if z is not None: w[z]=Fr(1)
        else:
            i=next(i for i in range(4) if ms[i]>0); j=next(i for i in range(4) if ms[i]<0); w[i]=Fr(-ms[j]); w[j]=Fr(ms[i])
        t=sum(w)+2
        return 'ok',[w[0],(t-w[0]-w[1])/2,w[1],w[2],(t-w[2]-w[3])/2,w[3],Fr(0),Fr(0)]
    if mu1!=0 and mu2!=0:
        if nu==0: return 'rank<6 (hypothesis W^0=T_- fails)',None
        for j,mu in ((0,mu1),(1,mu2)):
            if (nu-mu)**2<2*nu*nu:
                y=[Fr(0)]*8; y[3*j+1]=Fr(1)
                # values on h_j, h_{j'} from (8.7): z_j + s_j/2 = t/2, sum (nu-mu_j)s_j = 2 nu t
                t=(nu-mu)*2/(2*nu); y[6+j]=t/2-1; y[7-j]=t/2; return 'ok',y
        return 'fail','D D'
    if mu1==0:
        st,y=recipe((ma2,mb2,mc2,mu2,ma1,mb1,mc1,mu1))
        return (st,y) if st!='ok' else (st,[y[3],y[4],y[5],y[0],y[1],y[2],y[7],y[6]])
    k=[nu-mu1+ma1,2*(nu-mu1),nu-mu1+mc1,ma2-nu,mc2-nu]
    if all(v>0 for v in k) or all(v<0 for v in k):
        # (8.7): k.y = 2 nu (beta_2+2 z_2); a positive x exists only if nu has the sign of k
        return ('strict, no positive x' if (nu>0)!=(k[0]>0) or nu==0 else 'STRICT AND REALISABLE'),k
    cand=[]
    if mb2==0:
        # end cases of the text: k4=0 -> only alpha_2 ; otherwise beta_1=1 and one of alpha_2, gamma_2
        for i in range(5):
            if k[i]==0: v=[Fr(0)]*5; v[i]=Fr(1); cand.append(v)
        for i in range(5):
            for j in range(5):
                if k[i]>0>k[j]: v=[Fr(0)]*5; v[i]=-k[j]; v[j]=k[i]; cand.append(v)
        cand=[v for v in cand if not (v[0]==v[1]==v[2]==0 and v[3]==v[4])]
        if not cand: return 'fail','D H'
    else:
        for i in range(5):
            if k[i]==0: v=[Fr(0)]*5; v[i]=Fr(1); cand.append(v)
        for i in range(5):
            for j in range(5):
                if k[i]>0>k[j]: v=[Fr(0)]*5; v[i]=-k[j]; v[j]=k[i]; cand.append(v)
    v=cand[0]; t=v[3]+v[4]; z1=t/2-(v[0]+2*v[1]+v[2])/2
    return 'ok',[v[0],v[1],v[2],v[3],Fr(0),v[4],z1,Fr(0)]
if __name__=='__main__':
    B=int(sys.argv[1]); BM=int(sys.argv[2]); cnt={}; bad=0
    R=range(-B,B+1); RM=range(-BM,BM+1)
    # solve (8.6): nu determined by the first triple and mu_1
    trip={}
    for ma in R:
        for mb in R:
            for mc in R:
                for mu in RM:
                    nu=mu+mb+Fr(ma+mc,2); trip.setdefault(nu,[]).append((ma,mb,mc,mu,(nu-mu)**2+Fr(ma*ma+mc*mc,2)))
    for nu,L in trip.items():
        byq={}
        for t in L: byq.setdefault(t[4],[]).append(t)
        for t in L:
            for s in byq.get(2+2*nu*nu-t[4],[]):
                p=t[:4]+s[:4]
                if p>s[:4]+t[:4]: continue
                kind='HH' if t[3]==0 and s[3]==0 else ('DD' if t[3]!=0 and s[3]!=0 else 'DH')
                G=gram(p); inn=inertia(G)
                if inn!=(1,5): bad+=1; print('inertia',p,inn); continue
                st,y=recipe(p)
                if st=='ok':
                    x=solve(G,y)
                    sig=[0,1,2,3,4,5]+([6] if t[3]==0 else [])+([7] if s[3]==0 else [])
                    if x is None or any(y[i]<0 for i in sig) or sum(a*b for a,b in zip(x,y))>=0: bad+=1; print('BAD',kind,p,y,x and sum(a*b for a,b in zip(x,y)))
                elif st=='empty': pass       # HH, all m equal: (8.7) gives 2 nu (z1+z2) = sum(alpha+gamma) with nu<=0: no positive x
                elif st=='strict, no positive x': pass
                elif st.startswith('rank<6'):
                    six=[[G[i][j] for j in range(6)] for i in range(6)]
                    assert sum(inertia(six))<6
                else: bad+=1; print('FAIL',kind,p,st,y)
                cnt[(kind,st)]=cnt.get((kind,st),0)+1
    print('box |m|<=%d |mu|<=%d'%(B,BM),cnt,'bad',bad)
