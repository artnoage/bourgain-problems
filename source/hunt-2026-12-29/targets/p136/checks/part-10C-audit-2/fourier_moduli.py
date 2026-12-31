"""Test for finding W3: for eps = 0 and data of size one the numbers |u_n|^2 are not constant.
i u_t = -u_xx + 2|u|^2 u on the circle of length 1, Strang splitting.
Exact at t = 0 for u_0 = a_0 + a_1 e^{2 pi i x} + a_{-1} e^{-2 pi i x}:  d/dt |u_0-th coefficient|^2 = 8 Im(a_1 a_{-1} conj(a_0)^2)."""
import numpy as np
N=64; x=np.arange(N)/N; k=np.fft.fftfreq(N,1/N)
a0,a1,am=1.0,1.0*np.exp(0.8j),1.0
u=a0+a1*np.exp(2j*np.pi*x)+am*np.exp(-2j*np.pi*x)
def run(u,T,dt):
    n=int(round(T/dt)); dt=T/n; e=np.exp(-1j*(2*np.pi*k)**2*dt/2); mx=0; c0=np.abs(np.fft.fft(u)[0]/N)**2
    for s in range(n):
        u=np.fft.ifft(np.fft.fft(u)*e); u=u*np.exp(-2j*dt*np.abs(u)**2); u=np.fft.ifft(np.fft.fft(u)*e)
        mx=max(mx,abs(np.abs(np.fft.fft(u)[0]/N)**2-c0))
    return u,mx,c0
v,_,c0=run(u,1e-5,1e-6)
print('derivative of |u_0|^2 at t=0: numerical',(np.abs(np.fft.fft(v)[0]/N)**2-c0)/1e-5,' formula',8*np.imag(a1*am*np.conj(a0)**2))
for dt in (1e-4,5e-5):
    w,mx,c0=run(u,2.0,dt); print('dt',dt,' |u_0(0)|^2 =',round(c0,6),' largest change of |u_0(t)|^2 for 0<=t<=2:',round(mx,5),' mass error',abs(np.mean(abs(w)**2)-np.mean(abs(u)**2)))
