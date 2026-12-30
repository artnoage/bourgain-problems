"""Lemma 3.1: rho real, |rho|<=sqrt3, orbit averages 0 and 1, no frequencies in (2Z)^2; decay of coefficients (smoothness)."""
import numpy as np
n=512; b=np.arange(n)/n; B1,B2=np.meshgrid(b,b,indexing='ij')
c1,c2,s1,s2=np.cos(2*np.pi*B1),np.cos(2*np.pi*B2),np.sin(2*np.pi*B1),np.sin(2*np.pi*B2)
den=c1**2+c2**2+(s1*s2)**2; rho=(c1+c2+s1*s2)/np.sqrt(den)
sh=[np.roll(np.roll(rho,i*n//2,0),j*n//2,1) for i in (0,1) for j in (0,1)]
print('min denominator^2 = %.4f, sup|rho| = %.6f (sqrt3=%.6f)'%(den.min(),np.abs(rho).max(),np.sqrt(3)))
print('orbit average of rho: %.1e, of rho^2 - 1: %.1e'%(np.abs(sum(sh)/4).max(),np.abs(sum(x*x for x in sh)/4-1).max()))
F=np.fft.fft2(rho)/n**2; k=np.fft.fftfreq(n,1/n).astype(int); K1,K2=np.meshgrid(k,k,indexing='ij')
ev=(K1%2==0)&(K2%2==0); print('largest coefficient with k in (2Z)^2: %.1e; largest overall %.3f; at |k|>=60: %.1e'%(np.abs(F[ev]).max(),np.abs(F).max(),np.abs(F[np.maximum(abs(K1),abs(K2))>=60]).max()))
# exact minimum of the denominator: with X=c1^2,Y=c2^2: X+Y+(1-X)(1-Y)=1+XY >= 1
print('identity den = 1+c1^2 c2^2:', np.abs(den-1-(c1*c2)**2).max())
