import numpy as np
from numpy.polynomial import chebyshev as Ch
D=np.load("ps.npz"); delta=float(D["delta"]); mu=D["mu"]; h0=D["h0"]; X=D["X"]; lab=D["lab"]
g = {0: np.array([[2, 3], [1, 2]], float), 1: np.array([[6, 35], [1, 6]], float)}
g[2] = np.linalg.inv(g[0]); g[3] = np.linalg.inv(g[1])
bar = lambda i: (i+2) % 4
mob = lambda M, x: (M[0, 0]*x+M[0, 1])/(M[1, 0]*x+M[1, 1])
J = lambda M, x: (M[1, 0]*x+M[1, 1])**-2.0
def h0f(x,i):  # x in I_i
    m = lab!=i
    return np.array([np.dot(mu[m], abs(t-X[m])**(-2*delta)) for t in x])
kap=0
for i in range(4):
    for j in range(4):
        if j==bar(i): continue
        m = lab==j; x=X[m]
        kap += np.dot(mu[m], -np.log(J(g[i],x))*h0f(mob(g[i],x),i)*J(g[i],x)**delta)
print("kappa_* =", kap)
# second way: -lambda'(delta) mu(h0)
import importlib, sys, io, contextlib
n=24; nodes = np.cos(np.pi*(np.arange(n)+.5)/n); I = {0: (1, 3), 1: (5, 7), 2: (-3, -1), 3: (-7, -5)}
def pts(j): lo, hi = I[j]; return (lo+hi)/2+(hi-lo)/2*nodes
def bary(j, x):
    lo, hi = I[j]; t = (np.asarray(x)-(lo+hi)/2)/((hi-lo)/2)
    return Ch.chebvander(t, n-1)@np.linalg.inv(Ch.chebvander(nodes, n-1))
def Lmat(s):
    A = np.zeros((4*n, 4*n))
    for j in range(4):
        x = pts(j)
        for i in range(4):
            if i == bar(j): continue
            A[j*n:(j+1)*n, i*n:(i+1)*n] += (J(g[i], x)**s)[:, None]*bary(i, mob(g[i], x))
    return A
top=lambda s: np.max(np.linalg.eigvals(Lmat(s)).real)
e=1e-4; lp=(top(delta+e)-top(delta-e))/(2*e)
print("-lambda'(delta)*mu(h0) =", -lp*np.dot(mu,h0), " mu(h0)=",np.dot(mu,h0))
