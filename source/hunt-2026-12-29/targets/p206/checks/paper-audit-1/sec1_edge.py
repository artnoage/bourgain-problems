# edge cases: |h| = 1 and |q| -> 1 outside C, b touching pi, I adjacent to C (v = c0)
import numpy as np
from sec1_reduction import *
def edge(M=60000,K=4):
    y=np.arange(M+1)/M; q=np.zeros(M+1); h=np.zeros(M+1); b=np.full(M+1,np.nan)
    par=dict(v=0.2,u1=0.95,c0=0.2,c1=0.3,c2=0.5,c3=0.6)     # I=(-0.05,0.2), v=c0
    m=(y>=.2)&(y<=.3); b[m]=-np.pi/2*(1-(y[m]-.2)/.1)
    m=(y>=.3)&(y<=.5); s=(y[m]-.3)/.2; b[m]=np.interp(s,[0,.4,.5,.6,1],[0,np.pi,np.pi,0,np.pi/2])
    m=(y>=.2)&(y<=.5); q[m]=np.cos(b[m]); m=(y>=.3)&(y<=.5); h[m]=.5*np.sin(b[m]); m=(y>=.5)&(y<=.6); h[m]=.5
    m=(y>=.6)&(y<=.7); h[m]=np.interp(y[m],[.6,.63,.67,.7],[.5,1,-1,0])     # h reaches +1 and -1
    m=(y>=.7)&(y<=.8); q[m]=.999999*np.sin(np.pi*(y[m]-.7)/.1); m=(y>=.8)&(y<=.9); q[m]=-.999999*np.sin(np.pi*(y[m]-.8)/.1)
    q[np.abs(q)<1e-14]=0; h[np.abs(h)<1e-14]=0
    p,ns=sheets_thm12(y,q,h,b,par,K)
    f=np.concatenate([p[l,:-1]+q[:-1] for l in range(K)]); g=np.concatenate([p[l,:-1]-q[:-1] for l in range(K)])
    print('edge K',K,'unit',max(np.abs(np.abs(p+q)-1).max(),np.abs(np.abs(p-q)-1).max()),'mean',np.abs(p.sum(0)-4j*h).max(),'jump',np.abs(np.diff(p,axis=1)).max(),'wf,wg',wind(f)[0],wind(g)[0],'maxstep',wind(f)[1],wind(g)[1])
for K in (4,6,10):
    for M in (60000,240000): edge(M,K)
