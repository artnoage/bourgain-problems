# Reproduce the numerical observation in Remark (3) of 25.1:
# lambda=20, omega golden, phi=1/2, f=14 delta_0, theta1=0.1234, box |n1|,|n2|<=30
import numpy as np, scipy.linalg as sl
lam=20.0; om=(np.sqrt(5)-1)/2; u=14.0; th1=0.1234; phi=0.5; L=30
n=np.arange(-L,L+1); m=len(n)
v1=lam*np.cos(2*np.pi*(th1+n*om)); v2=lam*np.cos(2*np.pi*(th1+phi+n*om))
D=np.diag(np.ones(m-1),1)+np.diag(np.ones(m-1),-1)
H=np.kron(D+np.diag(v1),np.eye(m))+np.kron(np.eye(m),D+np.diag(v2))
N1,N2=np.meshgrid(n,n,indexing='ij'); N1=N1.ravel(); N2=N2.ravel()
H[np.arange(m*m),np.arange(m*m)]+=u*(N1==N2)
E,V=sl.eigh(H,overwrite_a=True,check_finite=False,driver='evd')
P=V**2
m1=(P*N1[:,None]).sum(0); m2=(P*N2[:,None]).sum(0)
sd=np.sqrt((P*((N1[:,None]-m1)**2+(N2[:,None]-m2)**2)).sum(0))
sdmax=np.sqrt(np.maximum((P*(N1[:,None]-m1)**2).sum(0),(P*(N2[:,None]-m2)**2).sum(0)))
ipr=(P**2).sum(0)
thr=2*u/(lam**2*np.sin(np.pi*om)**2)
print("threshold",thr)
far=np.abs(E-u)>=0.1
print("|E-14|>=0.1: number",far.sum()," max euclid sd",sd[far].max()," max coord sd",sdmax[far].max())
idx=np.argsort(-sdmax*far)[:10]
for i in idx: print("  E-u=%.4f sd=%.3f sdc=%.3f 1/ipr=%.2f center=(%.1f,%.1f)"%(E[i]-u,sd[i],sdmax[i],1/ipr[i],m1[i],m2[i]))
near=np.where(np.abs(E-u)<0.1)[0]
print("|E-14|<0.1: number",len(near))
for i in near: print("  E-u=%+.5f sd=%.3f sdc=%.3f 1/ipr=%.2f center=(%.1f,%.1f) diagweight=%.3f"%(E[i]-u,sd[i],sdmax[i],1/ipr[i],m1[i],m2[i],P[N1==N2,i].sum()))
