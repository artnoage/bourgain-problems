from testA_loop import *
import sys
mod=Model(3,'saddle')
r0=mp.mpf('0.004'); d1=mp.mpf('0.05'); I=mp.mpc(0,1); pi=mp.pi
# second turn
I2=I_of_phi(mod,r0,4*pi,d1); I1=I_of_phi(mod,r0,2*pi,d1)
D=Delta(mod,r0*mp.exp(2*pi*I),mp.log(r0)+2*pi*I)
print('second turn: |diff|/2pi=',mp.nstr(mp.mnorm((I2-I1)/(2*pi),'f'),10),' |Delta|=',mp.nstr(mp.mnorm(D,'f'),10),' err=',mp.nstr(mp.mnorm((I2-I1)/(2*pi)-D,'f'),5)); sys.stdout.flush()
# (6.7)  Delta(conj t, conj L)^* = -Delta(t, L-2 pi i), independent t, L
t=mp.mpc('0.003','0.002'); L=mp.mpc('-6.1','2.3')
A=H(Delta(mod,mp.conj(t),mp.conj(L))); B=Delta(mod,t,L-2*pi*I)
print('(6.7): |A|=',mp.nstr(mp.mnorm(A,'f'),10),' |A+B|=',mp.nstr(mp.mnorm(A+B,'f'),5)); sys.stdout.flush()
# holomorphy of the continued I in L = log t : mean value property on a circle in L
L0=mp.mpc(mp.log(r0),2.5); rad=mp.mpf('0.25'); npt=16
def IL(L): return I_of_phi(mod,mp.exp(mp.re(L)),mp.im(L),d1)
S=mp.matrix(3,3); S1=mp.matrix(3,3)
for k in range(npt):
    w=mp.exp(2*pi*I*k/npt); v=IL(L0+rad*w); S+=v/npt; S1+=v*w/npt
c=IL(L0)
print('holomorphy: |mean-center|=',mp.nstr(mp.mnorm(S-c,'f'),5),'  anti-holomorphic coefficient=',mp.nstr(mp.mnorm(S1,'f'),5),' first derivative size=',mp.nstr(mp.mnorm(IL(L0+rad)-IL(L0-rad),'f')/2,5))
