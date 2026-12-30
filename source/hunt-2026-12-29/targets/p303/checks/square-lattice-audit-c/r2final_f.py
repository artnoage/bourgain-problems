import numpy as np
def roots_y(A,w,x,swap=False):
    B=A.transpose(1,0,2) if swap else A; z=np.sqrt(w+0j); P=B@np.array([1,w,w*w]); X=z*x; pw=np.array([X**0,X,X*X]); al=P[:,2]@pw; be=P[:,1]@pw; ga=P[:,0]@pw; D=np.sqrt(be*be-4*al*ga+0j); return np.array([(-be+D)/(2*al),(-be-D)/(2*al)])/z
