# Numerical test of (57.6), (57.7) for p=3,4 (BO) and p=3 (KdV, period 2 pi, same weights), f(x,u)=a(x)u+b(x)u^2+c(x)u^3+d(x) (non polynomial part tested with sin u)
import numpy as np
rng=np.random.default_rng(3)
def grid(N): return 2*np.pi*np.arange(N)/N
def ks(N): return np.fft.fftfreq(N,1/N)
def dx(u,m=1): 
    N=len(u); return np.fft.ifft((1j*ks(N))**m*np.fft.fft(u))
def Pi(f):
    N=len(f); F=np.fft.fft(f); F[ks(N)<0]=0; return np.fft.ifft(F)
def mean(f): return np.mean(f)
def norm(f,p): return np.sqrt(np.mean(np.abs(dx(f,p))**2).real)
# KdV p=3: find a,b,c with J=int(1/2 u_3^2+a u u_2^2+b u^2 u_1^2+c u^5)
def dJk(u,v,co):
    a,b,c=co; D=lambda f,m: dx(f,m)
    return mean(D(u,3)*D(v,3)+a*(v*D(u,2)**2+2*u*D(u,2)*D(v,2))+b*(2*u*v*D(u,1)**2+2*u**2*D(u,1)*D(v,1))+5*c*u**4*v).real
def rnd(N,K,s):
    F=np.zeros(N,complex)
    for k in range(1,K+1):
        z=(rng.normal()+1j*rng.normal())*k**(-s); F[k]=z; F[-k]=np.conj(z)
    return np.fft.ifft(F).real*N
rows=[];rhs=[]
for t in range(6):
    u=rnd(128,3,1.0); u/=norm(u,0); v=(-dx(u,3)+6*u*dx(u)).real
    z=dJk(u,v,(0,0,0)); rows.append([dJk(u,v,(1,0,0))-z,dJk(u,v,(0,1,0))-z,dJk(u,v,(0,0,1))-z]); rhs.append(-z)
sol,res,rk,sv=np.linalg.lstsq(np.array(rows),np.array(rhs),rcond=None)
print('KdV p=3, coefficients a,b,c of u u_xx^2, u^2 u_x^2, u^5:',sol,' residual',res,' rank',rk)
co=tuple(np.round(sol,6))
def f(x,u): return np.cos(x)*u**3+(1+np.sin(2*x))*u**2+np.sin(u)*np.cos(x)+np.cos(3*x)
def Jbo(u,p):
    w=Pi(u)
    for j in range(p): w=-1j*dx(w)-Pi(u*w)
    return np.mean(np.abs(w)**2)
def dJbo(u,v,p):
    w=Pi(u); wd=Pi(v)
    for j in range(p):
        wd=-1j*dx(wd)-Pi(v*w)-Pi(u*wd); w=-1j*dx(w)-Pi(u*w)
    return 2*np.mean(wd*np.conj(w)).real
print(' K    ||u||_p   (57.7) KdV3   BO3     BO4   |  (57.6) KdV3  BO3  BO4   | uncorrected: dH^3-norm part with J replaced by ||u||_3^2/2 only, and by J+int u_xx^3')
for K in (8,16,32,64,128,256):
    N=16*K; x=grid(N); best=np.zeros(7); np_=0
    for t in range(12):
        s=rng.uniform(2.5,4.5)
        u=rnd(N,K,s)
        if t%2: # add a single high mode with H^{p-1} size 1
            u=u/norm(u,2)+np.cos(K*x+rng.uniform(0,6))/K**2*1.4
        u=u/norm(u,2)
        v=dx(f(x,u)).real; q=1+norm(u,3)**2
        r1=abs(dJk(u,v,co))/q; r2=abs(dJbo(u,v,3))/q
        Jk=mean(0.5*dx(u,3)**2+co[0]*u*dx(u,2)**2+co[1]*u**2*dx(u,1)**2+co[2]*u**5).real
        s1=abs(Jk-0.5*norm(u,3)**2)/(1+norm(u,3)); s2=abs(Jbo(u,3)-0.5*norm(u,3)**2)/(1+norm(u,3))
        u4=u/norm(u,3); v4=dx(f(x,u4)).real; q4=1+norm(u4,4)**2
        r3=abs(dJbo(u4,v4,4))/q4; s3=abs(Jbo(u4,4)-0.5*norm(u4,4)**2)/(1+norm(u4,4))
        bad=abs(dJk(u,v,co)+3*mean(dx(u,2)**2*dx(v,2)).real)/q
        best=np.maximum(best,[r1,r2,r3,s1,s2,s3,bad]); np_=max(np_,norm(u,3))
    print('%4d %9.2f  %9.3f %9.3f %9.3f | %8.3f %8.3f %8.3f | with + int u_xx^3: %9.3f'%((K,np_)+tuple(best)))
