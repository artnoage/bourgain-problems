"""Interface to Section 6: (6.3), flat energies e_{a,p-a}=0, (6.4), identity (6.8), slopes g_a = E'(x_a)."""
import numpy as np
from scipy.linalg import eigh_tridiagonal
om=(np.sqrt(5)-1)/2; dist=lambda x:abs(x-np.round(x))
def eig(x,lam,L):
    n=np.arange(-L,L+1); w,v=eigh_tridiagonal(2*lam*np.cos(2*np.pi*(x+n*om)),np.ones(2*L)); return n,w,v
def modes(x,lam,L,A):
    """psi_a^x, |a|<=A : label by N(E)=1-2||x+a om||"""
    n,w,v=eig(x,lam,L); ids=(np.arange(len(w))+.5)/len(w); out={}
    com=(n[:,None]*v**2).sum(0)
    for a in range(-A,A+1):
        tgt=1-2*dist(x+a*om)
        c=np.where(abs(ids-tgt)<8/len(w))[0]
        k=c[np.argmin(abs(com[c]-a))]
        out[a]=(w[k],v[:,k])
    return n,out
for lam,phi,p in ((1.5,0.0,0),(1.5,0.137,3),(3.0,0.71,-2)):
    ts=((0.5-phi-p*om)/2)%1
    L=200;A=12
    n,P=modes(ts,lam,L,A+abs(p)); n,Q=modes((phi+ts)%1,lam,L,A+abs(p))
    flat=max(abs(P[a][0]+Q[p-a][0]) for a in range(-A,A+1) if abs(p-a)<=A+abs(p))
    # reflection phi_{p-a}=+-R psi_a, (R psi)(n)=(-1)^n psi(p-n)
    refl=0
    for a in range(-A,A+1):
        if abs(p-a)>A+abs(p): continue
        psi=P[a][1]; r=np.zeros_like(psi)
        for i,m in enumerate(n):
            j=p-m+L
            if 0<=j<len(n): r[i]=(-1)**(m%2)*psi[j]
        refl=max(refl,1-abs((r*Q[p-a][1]).sum()))
    # (6.8)
    s=0.013+0.002j
    c=lambda t:2*lam*np.cos(2*np.pi*(t+n*om))
    V1=c(ts+s/2)-c(ts); V2=c(phi+ts+s/2)-c(phi+ts)
    al=[a for a in range(-A,A+1) if abs(p-a)<=A+abs(p)]
    D=np.zeros((len(al),len(al)),complex)
    for i,a in enumerate(al):
        for j,b in enumerate(al):
            o1=(P[a][1]*P[b][1]).sum(); o2=(Q[p-a][1]*Q[p-b][1]).sum()
            D[i,j]=(P[a][1]*V1*P[b][1]).sum()*o2+o1*(Q[p-a][1]*V2*Q[p-b][1]).sum()
    g=np.array([(P[a][1]**2*(-4*np.pi*lam*np.sin(2*np.pi*(ts+n*om)))).sum() for a in al])
    err=abs(D-np.diag(np.sin(np.pi*s)/np.pi*g)).max()
    # (6.4)
    rat=min(abs(P[a][0]+Q[cc][0])*(1+abs(a-p/2)+abs(cc-p/2))**2.02 for a in P for cc in Q if a+cc!=p)
    c0=min((1+abs(j))**1.01*dist(phi-.5-j*om) for j in range(-3000,3001))
    print("lam",lam,"phi",phi,"p",p,"c0=%.3f"%c0,"| max|e_{a,p-a}|=%.1e"%flat,"| reflection defect %.1e"%refl,"| (6.8) error %.1e"%err,"| min|g_a| %.3f"%abs(g).min(),"| min |e_ac|*(..)^2.02=%.3f, /c0^2=%.2f"%(rat,rat/c0**2))
