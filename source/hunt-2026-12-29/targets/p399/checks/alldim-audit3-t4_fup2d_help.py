import numpy as np
def dist_set(C,xs,h):
    n=len(xs); ind=np.zeros((n,n),bool); dx=xs[1]-xs[0]
    for (a,b,r) in C:
        i0=max(0,int((a-r-2*h-xs[0])/dx)); i1=min(n,int((a+r+2*h-xs[0])/dx)+2); j0=max(0,int((b-r-2*h-xs[0])/dx)); j1=min(n,int((b+r+2*h-xs[0])/dx)+2)
        X=xs[i0:i1,None]-a; Y=xs[None,j0:j1]-b
        ind[i0:i1,j0:j1]|=np.abs(np.hypot(X,Y)-r)<=h
    return ind
