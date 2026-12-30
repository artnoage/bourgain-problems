"""
Mass identity behind the remark that the correction Psi cannot be avoided:
  ||Q+eta(0)||^2 - ||Q||^2 = ||v_+||^2 = (1/pi) int_0^infty (|h_+|^2+|h_-|^2) dk ,
q(f) = ||f||^2 - (1/pi) int |F f|^2  (second order), and 2 Re int Q Psi_2(f) = -q(f).
Uses eta(0) computed by pde.py.  Evidence only.
"""
import numpy as np
from pde import D, k, yy, dy, QQ, to_full, to_half
shape = {"+": (k ** 9) * np.exp(-1.2 * k ** 2) * (1 + 0.5j), "-": (k ** 9) * np.exp(-1.0 * k ** 2) * (0.6 - 0.8j)}
nrm = max(np.abs(shape[s]).max() for s in "+-")
shape = {s: shape[s] / nrm for s in "+-"}
def n2(f): return np.sum(np.abs(f)**2)*dy
for eps in (0.4,0.2,0.1):
    e0=np.load("eta0_%.2f.npy"%eps)
    h={s:eps*shape[s] for s in "+-"}
    lin=to_full(*D.G(h))
    vplus=sum(np.sum(np.abs(h[s])**2) for s in "+-")*D.dk/np.pi
    lhs=2*np.sum(QQ*e0.real)*dy+n2(e0)
    q=n2(lin)-vplus
    psi=e0-lin
    print("eps=%.2f  (mass(u0)-mass(Q))/eps^2=%.6f  ||v_+||^2/eps^2=%.6f  q(f)/eps^2=%.6f  2Re int Q Psi/eps^2=%.6f"%(eps,lhs/eps**2,vplus/eps**2,q/eps**2,2*np.sum(QQ*psi.real)*dy/eps**2))
