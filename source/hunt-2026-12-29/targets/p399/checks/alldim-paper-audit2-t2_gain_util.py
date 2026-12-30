import numpy as np
def refl(w): w = w/np.linalg.norm(w); return np.eye(2)-2*np.outer(w, w)
def rot(v, t): c, s = np.cos(t), np.sin(t); return np.array([c*v[0]-s*v[1], s*v[0]+c*v[1]])
def DS(c0, r, y): return abs((y-c0)@(y-c0)-r*r)/r
