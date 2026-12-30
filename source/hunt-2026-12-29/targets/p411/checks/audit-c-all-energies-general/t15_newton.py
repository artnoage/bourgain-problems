# Nonlinear hidden case: find v = sum_k [c_k 2cos(2 pi k x) + b_k 2 sin(2 pi k x)] with a_v(e) = 0 identically, b != 0 (not a translate of an even function).
# a(e) = (W(e)-W#(e))/(4 pi i),  W(e) = int (log m_+(e,x+iy) + 2 pi i z) dx  (upper),  W# the same on the lower side.
import numpy as np, sys
from t12_svd import curve
from t14_det import polybasis
def vfun(c,b,z):
    # c,b arrays index k=1..K
    s=np.zeros_like(z)
    for k in range(1,len(c)+1):
        if c[k-1]!=0: s=s+2*c[k-1]*np.cos(2*np.pi*k*z)
        if b[k-1]!=0: s=s+2*b[k-1]*np.sin(2*np.pi*k*z)
    return s
def WG(c,b,om,y,e,Nx,nit,sign):
    # returns W (or W#) and G_0 on the line Im z = sign*y
    x=np.arange(Nx)/Nx; z=x+1j*sign*y
    V=np.array([vfun(c,b,z+j*om) for j in range(-nit,nit+1)])
    W=np.zeros(len(e),complex); GG=np.zeros((len(e),Nx),complex)
    for idx in np.array_split(np.arange(len(e)),max(1,len(e)//80)):
        E=e[idx][:,None]
        mp=E-V[2*nit][None,:]; mm=E-V[0][None,:]
        for j in range(nit-1,0,-1):
            mp=E-V[nit+j][None,:]-1/mp; mm=E-V[nit-j][None,:]-1/mm
        m0=E-V[nit][None,:]-1/mp          # m_+ at site 0: product of transfer ratios
        GG[idx]=1/(m0-1/mm)
        q=m0*np.exp(sign*2j*np.pi*z)[None,:]  # winding removed
        lg=np.log(np.abs(q))+1j*np.unwrap(np.angle(q),axis=1)
        W[idx]=lg.mean(1)
    return W,GG,z
def a_and_jac(c,b,om,y,h,e,Nx,nit,dirs):
    Wu,Gu,zu=WG(c,b,om,y,e,Nx,nit,+1); Wl,Gl,zl=WG(c,b,om,y,e,Nx,nit,-1)
    a=(Wu-Wl)/(4j*np.pi)
    # leading term: m0 ~ -lam e^{-2 pi i z}(upper): log(-lam) branch; for real potentials a is real on the real axis up to a multiple of 1/2
    J=[]
    for (typ,k) in dirs:
        f=(np.sin if typ=='s' else np.cos)
        J.append(-((2*f(2*np.pi*k*zu)[None,:]*Gu).mean(1)-(2*f(2*np.pi*k*zl)[None,:]*Gl).mean(1))/(4j*np.pi))
    return a,np.array(J).T
def norm_branch(a):
    # a is determined mod 1/2 (branch of the logarithm, separately for each e); choose the value near 0
    return a-np.round(2*a.real)/2
if __name__=='__main__':
    lam=float(sys.argv[1]); h=float(sys.argv[2]); dy=float(sys.argv[3]); K=int(sys.argv[4]); om=float(sys.argv[5]); d0=float(sys.argv[6]); s=float(sys.argv[7])
    Nx=1024; nit=40; N=2*K
    e=curve(lam,om,h,N,int(40/(np.log(lam)+2*np.pi*h))+30)
    Q=polybasis(e,K); QQ=np.concatenate([Q.real,Q.imag])/np.sqrt(N)
    odd=np.arange(1,K+1,2); pidx=odd-1        # odd harmonics; a is even in e -> polynomials of even degree
    P=QQ[:,pidx]
    st=lambda f: np.concatenate([f.real,f.imag])/np.sqrt(N)
    c=np.zeros(K); b=np.zeros(K); c[0]=lam; c[2]=d0
    dirs=[('s',k) for k in odd]
    a,J=a_and_jac(c,b,om,h+dy,h,e,Nx,nit,dirs); a=norm_branch(a)
    print('even start: max|a|',np.abs(a).max())
    w=np.exp(-2*np.pi*h*odd)        # b_k = w_k * u_k
    M=P.T@np.array([st(J[:,i]*w[i]) for i in range(len(odd))]).T
    U,S,Vt=np.linalg.svd(M); u0=Vt[-1]; print('smallest singular values (times lam):',S[-3:]*lam*4*np.pi,'\nkernel vector u_k =',np.array2string(u0,precision=2))
    u=s*u0; d=d0
    for it in range(12):
        b[odd-1]=w*u; c[2]=d
        a,J=a_and_jac(c,b,om,h+dy,h,e,Nx,nit,dirs+[('c',3)]); a=norm_branch(a)
        r=np.concatenate([P.T@st(a),[u0@u-s]])
        full=np.abs(a).max()
        print(f'it {it}: d={d:.10f} |proj a|={np.abs(r[:-1]).max():.2e} max|a| on curve={full:.2e} amplitude err {r[-1]:.1e}')
        if np.abs(r).max()<1e-14: break
        MM=np.zeros((len(odd)+1,len(odd)+1))
        MM[:-1,:-1]=P.T@np.array([st(J[:,i]*w[i]) for i in range(len(odd))]).T
        MM[:-1,-1]=P.T@st(J[:,-1]); MM[-1,:-1]=u0
        dx=np.linalg.solve(MM,-r); u=u+dx[:-1]; d=d+dx[-1]
    print('u =',np.array2string(u,precision=3)); print('b =',np.array2string(b[odd-1],precision=6))
    np.savez(f'hid_{om}_{d0}_{s}_{K}.npz',c=c,b=b,om=om,lam=lam,h=h)
