#!/usr/bin/env python3
"""Driver for num_time.c: frequencies measured in a time integration of the Neumann problem (even functions)
against d/dI_j ( Z_4 + Z_6 ) at the measured mean actions.   Expected error O(eps^3).  Not a proof."""
import subprocess, sys
from concurrent.futures import ThreadPoolExecutor
def pred(I,b,f2,mode0_right=True,dbl0=True):
    K=len(I)-1; m=sum(I); w=[0.]*(K+1)
    S4=I[0]**2+0.5*sum(x*x for x in I[1:]); S6=I[0]**3+0.25*sum(x**3 for x in I[1:])
    for j in range(K+1):
        s=2*b*m
        s+= -b*I[0]*(1 if dbl0 else 0.5) if j==0 else -b/2*I[j]
        # (3.19) and (N.3), b^2-part
        if j>=1:
            for l in range(1,K+1):
                if l!=j:
                    G=1/(j-l)**2+1/(j+l)**2
                    s+= -b*b/8*(I[l]**2+2*I[j]*I[l])*G
            s+= -3*b*b/32*I[j]**2/j**2
            s+= -b*b/2*I[0]**2/j**2 - b*b/2*I[0]*I[j]/j**2
        else:
            s+= sum(-b*b*I[0]*I[l]/l**2 - b*b/4*I[l]**2/l**2 for l in range(1,K+1))
        # f2-part
        d4=2*I[0] if j==0 else I[j]; d6=3*I[0]**2 if j==0 else 0.75*I[j]**2
        s+= f2*(6*m*m-3*S4-3*m*d4+4/3*d6)
        for a in range(1,K+1):
            for l in range(a+1,K+1):
                if a+l<=K:
                    if j==a: s+=3*f2*I[l]*I[a+l]
                    if j==l: s+=3*f2*I[a]*I[a+l]
                    if j==a+l: s+=3*f2*I[a]*I[l]
            if 2*a<=K:
                if j==a: s+=1.5*f2*I[a]*I[2*a]
                if j==2*a: s+=0.75*f2*I[a]**2
        w[j]=s
    return w
def run(eps,b,f2,c,h=0.004):
    T=300/eps
    out=subprocess.run(["./num_time",str(eps),str(b),str(f2),str(T),str(h),str(len(c)-1)]+[str(x) for x in c],capture_output=True,text=True).stdout
    om=[];I=[];dev=[]
    for l in out.split("\n"):
        if l:
            p=l.split(); om.append(float(p[1])); I.append(float(p[2])); dev.append(float(p[3]))
    return om,I,dev
cases=[]
c1=[1.0,0.83,0.47,0.31,0.19,0.12]
c2=[0.7,1.0,0.35,0.55,0.2,0.28]
for c in (c1,c2):
    for (b,f2) in ((1.,0.),(-1.,0.),(1.,0.05),(1.,-0.05)):
        for eps in (0.02,0.01,0.005):
            cases.append((eps,b,f2,c))
with ThreadPoolExecutor(8) as ex: res=list(ex.map(lambda t: run(*t),cases))
for (eps,b,f2,c),(om,I,dev) in zip(cases,res):
    p=pred(I,b,f2)
    print("eps=%g b=%g f2=%g c=%s"%(eps,b,f2,c))
    print("   (omega_j-j^2-prediction)/eps^3 :",["%.2f"%((o-q)/eps**3) for o,q in zip(om,p)])
    print("   second order part of the prediction /eps^2 :",["%.3f"%((q-(2*b*sum(I)-(b*I[0] if j==0 else b/2*I[j])))/eps**2) for j,q in enumerate(p)])
    k=[0,5,3,4]
    s=om[0]+om[5]-om[3]-om[4]; sp=p[0]+p[5]-p[3]-p[4]
    lin=-b*I[0]-b/2*(I[5]-I[3]-I[4])
    p1=pred(I,b,f2,dbl0=False); s1=p1[0]+p1[5]-p1[3]-p1[4]
    print("   quadruple 0^2+5^2=3^2+4^2: measured %.6g, predicted %.6g (first order %.6g); with -(b/4)I_0^2 in (N.4) it would be %.6g"%(s,sp,lin,s1))
