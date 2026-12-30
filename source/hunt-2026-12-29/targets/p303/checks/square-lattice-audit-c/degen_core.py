"""Attack on 9.2: coins C_b exp(i eps H) near coins with V = infinity (flat band = non-minimal fibre, or reducible surface). 9.2 says: V -> oo forces (x_-,h_j) -> 0 for some N-phase or (x_+,h) -> 0 for some G-phase.
prints V, the four normalised pairings z1,z2 (type N), g1,g2 (type G), the angular positions of the N- and G-phases."""
import sys
import numpy as np
from lib import *
from flowlib import struct, periods, slots, xvec, Qf
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0); S=np.ones((4,4))/2-np.eye(4)
def u(n): return haar(rng,n)
def blk(p):
    M=np.zeros((4,4),complex); a,b=u(2),u(2); q=[i for i in range(4) if i not in p]
    M[np.ix_(p,p)]=a; M[np.ix_(q,q)]=b; return M
def flat():      # coin with a flat band: C = D1 G D2-type orbit of the Grover coin and of real reflections with C phi_k = phi_k for a line of k
    ph=np.exp(1j*rng.uniform(0,6.28,4)); return np.diag(ph)@S@np.diag(ph.conj())
cases=[('Grover (conjugated)',flat),('block (E,W)+(N,S)',lambda:blk([0,1])),('block (E,N)+(W,S)',lambda:blk([0,2])),('1+3 block',lambda:np.block([[u(1),np.zeros((1,3))],[np.zeros((3,1)),u(3)]]))]
