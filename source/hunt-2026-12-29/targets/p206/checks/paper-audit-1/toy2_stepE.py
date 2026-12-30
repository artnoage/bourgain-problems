"""Toy II, Step E: exact removal of the flux phi_0 (Lemma 3.4 on every 27-fibre; finite groups, so no partition of unity is needed), and the
properties (S1),(S3),(S6) of the new state for the new pairs."""
import sys; import numpy as np
import sec3_flux_disc as D
kk=int(sys.argv[1]); pattern=sys.argv[2]
sys.argv=['x',str(kk),pattern]
from toy2_stage import *
z=np.load(f'toy2_{kk}_{pattern}.npz'); phi0=z['phi0']                         # [t,aQ,aH,w]
n0=T//P; zfrac=Zz.mean()
# point (t,a=N1 t,aQ,aH,w): is it on a gadget sheet with rho>2 eps2 ?  (then mu=0 for v_G in Z)
gidx=np.full((T,2,2,q),-1); 
for G,(j,ty,z1,z2) in enumerate(gad):
    UG=(sheet(j,z1)|sheet(j,z2))&(Rh>2*e2); gidx[UG[np.arange(T),ai]]=G
win13=gidx>=0; F0z=zeroF[:,None,None,None]&np.ones_like(win13)
assert not (win13&F0z).any() and np.abs(phi0[F0z]).max()<1e-12
phi0=np.where(F0z,0,phi0)
cells=np.where(win13,np.array([gg_[0] for gg_ in gad])[gidx],0)
lam2=0; tot=0; worst=0; van=0; sumphi=0; coef00=0; Aall=[]; big=0; Jset=set()
# classes: v_{G}(cell 13) in Z?, v_{G'}(cell 40) in Z?   weights z^e (1-z)^(1-e)
flux=phi0.copy()
scale=np.sqrt(np.abs(phi0).max()/(1-zfrac))
an=np.minimum(np.arange(P),P-np.arange(P)); neg0=an<=s; neg1=np.zeros(P,bool); neg1[(2*np.arange(-s,s+1))%P]=True; neg2=(an>0)&(an<=2*s)
FP=np.exp(-2j*np.pi*np.outer(np.arange(P),np.arange(P))/P)/P
A00=0.
for e13 in (0,1):
    for e40 in (0,1):
        wt=(zfrac if e13 else 1-zfrac)*(zfrac if e40 else 1-zfrac)
        m=np.ones_like(phi0); m[F0z]=0
        for cj,e in ((13,e13),(40,e40)): m[cells==cj]=0. if e else 1/(1-zfrac)
        fro=F0z|((cells==13)&(e13==1))|((cells==40)&(e40==1))
        phi=-phi0*m; flux+=wt*phi; sumphi+=wt*phi.mean()
        Ph=phi.reshape(P,n0,-1).reshape(P,-1); Fr=fro.reshape(P,-1)            # rows j: t0+j/P
        key=(Fr*(1<<np.arange(P))[:,None]).sum(0)
        for kv in np.unique(key):
            cols=np.where(key==kv)[0]; J_=[j for j in range(P) if kv>>j&1]; Jset.add(tuple(J_)); B0,B1,AM,a1,a2=D.transport(tuple(J_))
            p=Ph[:,cols]; bar=p.mean(0); psi=p-bar*a1[:,None]*a2[:,None]
            A0,A1=AM[0]@psi,AM[1]@psi; prs=[(bar*a1[:,None]/scale,scale*a2[:,None]*np.ones(len(cols)),neg2),(A0/scale,scale*B0[:,None]*np.ones(len(cols)),neg0),(A1/scale,scale*B1[:,None]*np.ones(len(cols)),neg1)]
            tot=max(tot,np.abs(sum(a*b for a,b,_ in prs)-p).max())
            for i,(a,b,ng) in enumerate(prs):
                ah,bh=FP@a,FP@b
                if i==0:
                    A00+=wt*(ah[0].real.sum())*P/(T*4*q); assert np.abs(bh[0]-scale).max()<1e-9; bh=bh.copy(); bh[0]=0     # B: residue 0 is the constant lambda -> only frequency (0,0)
                worst=max(worst,np.abs(ah[ng]).max(),np.abs(bh[~ng]).max()); 
                if J_: van=max(van,np.abs(a[J_]).max(),np.abs(b[J_]).max())
                big=max(big,np.abs(a).max(),np.abs(b).max())
print(f'Step E ({kk},{pattern}): |sum A B - phi| = %.1e, largest forbidden coefficient mod P = %.1e, on the frozen points %.1e, sup|A|,|B| = %.2f, |J| up to %d (2s=%d), number of sets J %d'%(tot,worst,van,big,max(map(len,Jset)),2*s,len(Jset)))
print('   int phi = %.1e, coefficient of the g^2-pair A at (0,0) = %.1e, NEW FLUX avg_{K_+}(x_+ y_+): sup = %.1e'%(sumphi,A00,np.abs(flux).max()))
