import numpy as np
p,c0,b=0.137,0.4,(1,0.8,-0.5)
v=lambda x: c0+sum(bb*np.sin(2*np.pi*(k+1)*(x-p)) for k,bb in enumerate(b))
g=np.linspace(0,1,200001); vals=v(g)-c0; idx=np.nonzero(np.sign(vals[:-1])*np.sign(vals[1:])<0)[0]
roots=[]
for i in idx:
    a,bb=g[i],g[i+1]
    for _ in range(80):
        m=(a+bb)/2
        if (v(a)-c0)*(v(m)-c0)<=0: bb=m
        else: a=m
    roots.append((a+bb)/2)
Y=(np.arange(0,1,1/2003)+1.7e-4)%1
for x in roots:
    om=(2*p-2*x)%1
    A=v(x+Y)-v(x); B=v(x+om-Y)-v(x); ok=(abs(A)>1e-2)&(abs(B)>1e-2)
    print("x*=%.6f omega=%.6f  max|1/f+1/g|=%.1e"%(x,om,np.max(np.abs(1/A+1/B)[ok])))
# a non-polynomial example with a non-affine Moebius map: v = w/(1+a w), w odd about p
a_=0.3; w=lambda x: v(x)-c0; v3=lambda x: w(x)/(1+a_*w(x))
print("min of 1+a w:",(1+a_*w(g)).min())
for x in roots[:3]:
    om=(2*p-2*x)%1
    A=v3(x+Y)-v3(x); B=v3(x+om-Y)-v3(x); ok=(abs(A)>1e-2)&(abs(B)>1e-2); r=(1/A+1/B)[ok]
    print("non-affine example: x*=%.6f omega=%.6f  value %.6f spread %.1e (expected 2a=%.2f)"%(x,om,r.mean(),r.max()-r.min(),2*a_))
