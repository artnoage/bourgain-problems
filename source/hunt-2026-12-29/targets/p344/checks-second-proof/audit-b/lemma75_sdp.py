# Lemma 7.5: for (v,B) with C_k small there is A, 0<A<=1, such that
#   sum_j w |xi_j|_A^2 - | sum_j w xi_j |_A^2 >= eps sum |xi_j|^2   for xi_j in E_j = N_j^perp,
# for the n+1 subspaces N_m = R e_m (m != k), N' = span(e_k, B e_l (l != k,l0)), N'' = span(e_k, B e_l0), weights w=(1-eta0)/(n-1).
# For fixed xi the form is LINEAR in A, so this is a semidefinite program: maximise eps.
import numpy as np, cvxpy as cp, itertools
rng=np.random.default_rng(1)
def nullspace(M,tol=1e-9):
    u,s,vt=np.linalg.svd(M)
    rk=(s>tol).sum()
    return vt[rk:].T, rk
def randB(n,v,b):
    # B symmetric, Bv=0, eigenvalues on v^perp in [b,1/b]
    Q,_=np.linalg.qr(np.column_stack([v/np.linalg.norm(v),rng.normal(size=(n,n-1))]))
    P=Q[:,1:]
    O,_=np.linalg.qr(rng.normal(size=(n-1,n-1)))
    ev=np.exp(rng.uniform(np.log(b),np.log(1/b),size=n-1))
    return P@O@np.diag(ev)@O.T@P.T
def eps_star(n,v,B,k,l0,eta0):
    w=(1-eta0)/(n-1)
    e=np.eye(n)
    Ns=[e[:,[m]] for m in range(n) if m!=k]
    N1=np.column_stack([e[:,k]]+[B[:,l] for l in range(n) if l not in (k,l0)])
    N2=np.column_stack([e[:,k],B[:,l0]])
    Es=[]; dims=[]
    for N in Ns+[N1,N2]:
        E,rk=nullspace(N.T); Es.append(E); dims.append(rk)
    A=cp.Variable((n,n),symmetric=True); eps=cp.Variable()
    M=len(Es); blocks=[[None]*M for _ in range(M)]
    tot=sum(E.shape[1] for E in Es)
    # big matrix: J^T (diag(w A) - w^2 A (all pairs)) J
    rows=[]
    for i in range(M):
        r=[]
        for j in range(M):
            if Es[i].shape[1]==0 or Es[j].shape[1]==0: continue
            blk=-(w*w)*(Es[i].T@A@Es[j])
            if i==j: blk=blk+w*(Es[i].T@A@Es[i])
            r.append(blk)
        if r: rows.append(r)
    F=cp.bmat(rows)
    F=(F+F.T)/2
    cons=[F>>eps*np.eye(tot),A<<np.eye(n),A>>0]
    pr=cp.Problem(cp.Maximize(eps),cons); pr.solve(solver=cp.CLARABEL)
    return eps.value,dims,np.linalg.eigvalsh(A.value)[0]
for n in (3,4,5):
    for eta0 in (0.05,):
        for Ck in (0.0,0.01,0.05,0.2,0.5,1.0):
            worst=9; wd=None; worstA=9
            for trial in range(40):
                v=np.zeros(n); k=0
                others=list(range(1,n)); ones=rng.choice(others,2,replace=False)
                for j in others: v[j]=rng.choice([0,rng.uniform(0,1),1.0])
                v[ones]=1; v[k]=Ck
                B=randB(n,v,0.2)
                l0=int(rng.choice([j for j in others if v[j]==1]))
                try:
                    ev,d,a=eps_star(n,v,B,k,l0,eta0)
                except Exception as ex:
                    print('solver problem',ex); continue
                if ev<worst: worst=ev; wd=(np.round(v,2),d); worstA=a
            print(f'n={n} eta0={eta0} C_k={Ck}: worst eps*={worst:.2e}  (min eig A there {worstA:.2e}) dims of N_j {wd[1]} v={wd[0]}')
