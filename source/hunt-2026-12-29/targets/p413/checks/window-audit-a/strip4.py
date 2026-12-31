from strip3 import *
import numpy as np
# (a) eta != 0, cosine, separated f(0)
f={0:2.5,1:1.2,-1:1.2}
thr=2.6/np.sin(np.pi*gold)**2
for ratio_eta in (0.05,0.5,1.5,3.0):
    etap=ratio_eta*thr/np.pi      # threshold for eta' is thr/pi (2 pi d |v_d| = pi)
    print("eta'/(threshold thr/pi)=",ratio_eta)
    run(40.,f,etap/40.**2,gold,0.1234,800,4,(-2,-0.5,-0.1,0.1,0.5,2))
# (b) other potential with odd harmonics
w=lambda t:(np.cos(2*np.pi*t)+0.4*np.cos(6*np.pi*t))/1.4
dw=lambda t:(-2*np.pi*np.sin(2*np.pi*t)-0.4*6*np.pi*np.sin(6*np.pi*t))/1.4
print("v=(cos2pi x+0.4cos6pi x)/1.4")
run(40.,f,0.0,gold,0.1234,800,4,(-2,-0.5,-0.1,-0.03,-0.01,0.01,0.03,0.1,0.5,2),vv=w,dvv=dw,vd=0.2/1.4,d=3)
