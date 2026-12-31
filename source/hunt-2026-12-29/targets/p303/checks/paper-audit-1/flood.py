# own flood fill in (r0,r1,r2,delta), 0<=delta<=pi.  The type of a point is read off ONLY from the number of unimodular roots of
# Disc_3(w)/w^3 (degree 6), i.e. from the number of critical orbits; f and h=1/r1+1/r2-1/r0 describe T_3.
import numpy as np, sys, time
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
def disc_coeffs(r0,r1,r2,dl):
    """coefficients (degree 0..6, ascending) of Disc_3(w)/w^3 for arrays"""
    n=r0.size; E=np.exp(1j*dl); m=16
    W=np.exp(2j*np.pi*np.arange(m)/m)[None,:]
    r0,r1,r2,E=[a[:,None] for a in (r0,r1,r2,E)]
    # q_w(x)=(x al - w et)^2+4 w x be ga ; al=1-r1 x, et=E(x-r1), be=E r0 x-r2, ga=r0-E r2 x
    # x al - w et = -r1 x^2+(1-wE)x + wE r1
    p2=-r1+0*W; p1=1-W*E; p0=W*E*r1
    a=p2*p2; b=2*p2*p1-4*W*E*r0*E*r2; c=p1*p1+2*p2*p0+4*W*(E*r0*r0+E*r2*r2); d=2*p1*p0-4*W*r0*r2; e=p0*p0
    D=(256*a**3*e**3-192*a**2*b*d*e**2-128*a**2*c**2*e**2+144*a**2*c*d**2*e-27*a**2*d**4+144*a*b**2*c*e**2-6*a*b**2*d**2*e
       -80*a*b*c**2*d*e+18*a*b*c*d**3+16*a*c**4*e-4*a*c**3*d**2-27*b**4*e**2+18*b**3*c*d*e-4*b**3*d**3-4*b**2*c**3*e+b**2*c**2*d**2)
    co=np.fft.fft(D,axis=1)/m      # coefficient of w^k at index k
    return co[:,3:10], np.abs(co[:,[0,1,2,10,11,12]]).max(1)
def uni_roots(r0,r1,r2,dl):
    co,_=disc_coeffs(r0,r1,r2,dl)
    A=np.zeros((r0.size,6,6),complex); idx=np.arange(5)
    A[:,idx+1,idx]=1
    A[:,:,5]=-co[:,:6]/co[:,6:7]
    return np.linalg.eigvals(A)
def count(r0,r1,r2,dl,tol=1e-6):
    z=uni_roots(r0,r1,r2,dl)
    return (np.abs(np.abs(z)-1)<tol).sum(1)
def fJh(r0,r1,r2,dl):
    f=r0**2*r1**2+r0**2*r2**2+r1**2*r2**2-2*r0*r1*r2*np.cos(dl)
    R=r0**2+r1**2+r2**2
    return f,(1-R)**2-4*f,1/r1+1/r2-1/r0
def classify(r0,r1,r2,dl):
    out=np.empty(r0.size,int)
    B=200000
    for i in range(0,r0.size,B):
        s=slice(i,i+B); out[s]=count(r0[s],r1[s],r2[s],dl[s])
    return out
if __name__=="__main__":
    n=int(sys.argv[1]); nd=int(sys.argv[2]); t=time.time()
    rng=np.random.default_rng(int(sys.argv[3]) if len(sys.argv)>3 else 1)
    off=rng.uniform(0.2,0.8,4)
    g=[(np.arange(n)+off[i])/n for i in range(3)]; gd=(np.arange(nd)+off[3])*np.pi/nd
    I=np.array(np.meshgrid(*[np.arange(n)]*3,np.arange(nd),indexing='ij')).reshape(4,-1)
    r0,r1,r2,dl=g[0][I[0]],g[1][I[1]],g[2][I[2]],gd[I[3]]
    f,J,h=fJh(r0,r1,r2,dl)
    ok=(r0<r1)&(r1<r2)&(J>0)
    I=I[:,ok]; r0,r1,r2,dl,f,J,h=[a[ok] for a in (r0,r1,r2,dl,f,J,h)]
    print('points in O_3:',r0.size)
    ty=classify(r0,r1,r2,dl)
    print('numbers of unimodular roots:',dict(zip(*np.unique(ty,return_counts=True))))
    key=I[0]*n*n*nd+I[1]*n*nd+I[2]*nd+I[3]
    pos=-np.ones(n*n*n*nd,int); pos[key]=np.arange(key.size)
    edges=[]
    for step,ax,m in ((n*n*nd,0,n),(n*nd,1,n),(nd,2,n),(1,3,nd)):
        has=I[ax]+1<m
        j=np.full(key.size,-1); j[has]=pos[key[has]+step]
        i=np.where(j>=0)[0]; j=j[i]
        same=(ty[i]==ty[j])&((np.sign(f[i])==np.sign(f[j]))|((h[i]<0)&(h[j]<0)))
        i,j=i[same],j[same]
        # test 3 intermediate points
        good=np.ones(i.size,bool)
        for s in (.25,.5,.75):
            q=[(1-s)*a[i]+s*a[j] for a in (r0,r1,r2,dl)]
            ff,JJ,hh=fJh(*q)
            good&=(JJ>0)&(classify(*q)==ty[i])&((np.sign(ff)==np.sign(f[i]))|(hh<0))
        edges.append((i[good],j[good]))
    i=np.concatenate([e[0] for e in edges]); j=np.concatenate([e[1] for e in edges])
    nc,lab=connected_components(coo_matrix((np.ones(i.size),(i,j)),shape=(key.size,)*2),directed=False)
    size=np.bincount(lab); order=np.argsort(-size)
    rs=np.array([1/3,2/3,2/3])
    print('components:',nc,' time %.1f'%(time.time()-t))
    print('  size   type(#orbits)  sign f            h>0 share  dist to r_*   J^2 there   delta range')
    for c in order[:40]:
        m=lab==c
        dist=np.sqrt((r0[m]-rs[0])**2+(r1[m]-rs[1])**2+(r2[m]-rs[2])**2); k=np.argmin(dist)
        print('%7d   %s   f>0 share %.3f   h>0 share %.3f   %.4f  %.2e   [%.3f,%.3f]'%(size[c],np.unique(ty[m]),(f[m]>0).mean(),(h[m]>0).mean(),dist[k],J[m][k],dl[m].min(),dl[m].max()))
    print('number of components of size >=1,2,5,20,100:',[int((size>=s).sum()) for s in (1,2,5,20,100)])
