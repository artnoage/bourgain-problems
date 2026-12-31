# spectral radius of the untwisted operator L_{sigma+ib} (sigma=delta) and with sign cocycle, b in [0,120]
import numpy as np, sys
import ps
from ps import G,I,bar,J,mob,delta
def setup(n):
    k=np.arange(n); ch=np.cos((2*k+1)*np.pi/(2*n)); bw=(-1.)**k*np.sin((2*k+1)*np.pi/(2*n))
    nodes=[0.5*(a+b)+0.5*(b-a)*ch for a,b in I]
    P={}
    for j in range(4):
        for i in range(4):
            if i==bar(j): continue
            y=mob(G[i],nodes[j]); d=y[:,None]-nodes[i][None,:]
            R=bw/d; P[i,j]=R/R.sum(1,keepdims=True)
    return nodes,P
def Lm(s,n,nodes,P,theta=0):
    M=np.zeros((4*n,4*n),complex)
    for j in range(4):
        x=nodes[j]
        for i in range(4):
            if i==bar(j): continue
            e=np.sign(G[i][1,0]*x+G[i][1,1])**theta
            M[j*n:(j+1)*n,i*n:(i+1)*n]=(J(G[i],x)**s*e)[:,None]*P[i,j]
    return M
