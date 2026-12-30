# limit of the bush ratio for p=6: R_6(j) -> 6*c1, c1 = int int |int_0^1 e^{i(x s+t s^2)} ds|^6 dx dt = (2 pi)^2 int int h^2, h = density of (s1+s2+s3, s1^2+s2^2+s3^2), s uniform in [0,1]^3
import numpy as np
n=600                                  # grid in a=sum, r=radius in the plane sum=a ; h = angle(a,r)/(2 sqrt 3)
a=(np.arange(n)+.5)*3/n
e1=np.array([1,-1,0])/2**.5; e2=np.array([1,1,-2])/6**.5
ph=(np.arange(2000)+.5)*2*np.pi/2000
D=np.cos(ph)[:,None]*e1+np.sin(ph)[:,None]*e2
rmax=(2/3)**.5+1e-9; m=1500; r=(np.arange(m)+.5)*rmax/m
tot=0; one=0
for A in a:
    P=A/3+r[:,None,None]*D[None]
    ang=np.all((P>=0)&(P<=1),axis=2).mean(1)*2*np.pi
    h=ang/(2*3**.5)
    one+=np.sum(h*2*r)*(rmax/m)*(3/n); tot+=np.sum(h*h*2*r)*(rmax/m)*(3/n)
print('mass (should be 1):',one,' c1 =',(2*np.pi)**2*tot,' limit 6*c1 =',6*(2*np.pi)**2*tot)
