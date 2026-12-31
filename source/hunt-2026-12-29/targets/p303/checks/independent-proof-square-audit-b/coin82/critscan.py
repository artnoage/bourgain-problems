import numpy as np
from check_lemma42 import coin, assemble, bands, Z1, Z2
import foldcoin as f
def fold_np():
    Kp=np.array([[f.p,f.x+1j*f.y],[f.x-1j*f.y,f.q]],complex)
    k31=complex(*map(float,f.K31)); k32=complex(*map(float,f.K32))
    K=assemble(Kp,np.array([np.conj(k31),np.conj(k32)]),float(f.K33))
    return K, coin(K,float(f.A),float(f.B))
def all_crit(C,n=120):
    """all critical points, all energies (double precision Newton from a grid)"""
    g=(np.arange(n)+.31)*2*np.pi/n
    sols=[]
    K1,K2=np.meshgrid(g,g,indexing='ij')
    w,V=bands(K1,K2,C)
    V2=np.abs(V)**2; V2=V2/V2.sum(axis=-2,keepdims=True)
    g1=-(V2[...,0,:]-V2[...,1,:]); g2=-(V2[...,2,:]-V2[...,3,:])
    G=np.hypot(g1,g2)
    # local minima of |grad| on the grid by sorted phase are unreliable; take all points with small gradient
    idx=np.argwhere(G<.12)
    for (i,j,b) in idx:
        k=np.array([g[i],g[j]]); lam=w[i,j,b]; good=False
        for it in range(40):
            ww,VV=bands(k[0],k[1],C); m=np.argmin(np.abs(ww-lam)); lam=ww[m]; u=VV[:,m]; u=u/np.linalg.norm(u)
            grad=np.array([-(np.vdot(u,Z1*u)).real,-(np.vdot(u,Z2*u)).real])
            if np.linalg.norm(grad)<1e-13: good=True; break
            A=np.exp(1j*(k[0]*Z1+k[1]*Z2))[:,None]*C/lam; M=np.eye(4)-A+np.outer(u,u.conj()); du=[]
            for Z in (Z1,Z2):
                rhs=1j*Z*u; rhs=rhs-u*np.vdot(u,rhs); xx=np.linalg.solve(M,rhs); du.append(xx-u*np.vdot(u,xx))
            H=np.array([[-2*np.vdot(du[b2],Za*u).real for b2 in range(2)] for Za in (Z1,Z2)])
            try: step=np.linalg.solve(H,grad)
            except np.linalg.LinAlgError: break
            nn=np.linalg.norm(step)
            if nn>.2: step*=.2/nn
            k=k-step
        if good or np.linalg.norm(grad)<1e-9:
            k=np.mod(k,2*np.pi); E=-np.angle(lam)
            if not any(np.abs(np.angle(np.exp(1j*(kk-k)))).max()<1e-4 and abs(np.angle(np.exp(1j*(EE-E))))<1e-6 for kk,EE,_ in sols): sols.append((k,E,H))
    return sols
if __name__=="__main__":
    K,C=fold_np()
    print("unitary:",np.linalg.norm(C@C.conj().T-np.eye(4)))
    s=all_crit(C)
    # energies mod pi
    s.sort(key=lambda t:np.mod(t[1]+.3,np.pi))
    for k,E,H in s: print("k=",np.round(k,5)," E mod pi=",round(float(np.mod(E+.3,np.pi)-.3),6)," det H=",round(float(np.linalg.det(H)),6))
