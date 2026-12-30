"""Section B.4 'Small supports', r=2, b in [0,1/2]: size of zeta.B zeta' for zeta, zeta' in one ball U of radius rho0
on which |zeta_3| >= 4 rho0 (scaled to rho0 = 1). The text claims >= 4 rho0^2.
 (1) Bound from the method of the text (zeta_3 zeta_3' >= 16, x x' >= -2): 16 - 2b >= 15. The two points used in (1) do not
     lie in one admissible ball, because the centre of an admissible ball has |zeta_3| >= 5.
 (2) Minimum over admissible balls: 16. Proof: with u = sqrt(2b)(zeta_1-zeta_2)/sqrt2 the form is the scalar product of the
     vectors (u, zeta_3), which lie in a disc of radius 1 with centre c', |c'| >= 5; the minimum of v.v' over a disc of
     radius 1 with |c'| >= 2 is (|c'|-1)^2.
Numerical search below (floating point, no proof)."""
import numpy as np
rng=np.random.default_rng(3); worst=1e9
for _ in range(400):
    b=rng.choice([rng.uniform(0,.5),.5]); c=np.r_[rng.normal(size=2)*rng.choice([0,.3,3,50]),rng.choice([-1,1])*(5+rng.exponential(.2))]
    z=rng.normal(size=(20000,3)); z/=np.linalg.norm(z,axis=1)[:,None]
    y=rng.normal(size=(20000,3)); y/=np.linalg.norm(y,axis=1)[:,None]
    z=z+c; y=y+c
    v=b*(z[:,0]-z[:,1])*(y[:,0]-y[:,1])+z[:,2]*y[:,2]
    worst=min(worst,v.min())
print("random admissible balls: min of zeta.B zeta' / rho0^2 = %.3f (claim of the text: >= 4)"%worst)
c=np.array([0,0,5.])
for b in (0.,.1,.25,.5):
    B=np.array([[b,-b,0],[-b,b,0],[0,0,1.]]); m=1e9
    for _ in range(200):
        u=rng.normal(size=3); z=c+u/np.linalg.norm(u)
        for _ in range(300):
            g=B@z; y=c-g/np.linalg.norm(g); g=B@y; z=c-g/np.linalg.norm(g)
        m=min(m,z@B@y)
    print('lowest admissible ball, b=%.2f: alternating minimisation gives %.6f (exact minimum 16)'%(b,m))
z=np.array([2**-.5,-2**-.5,4]);y=np.array([-2**-.5,2**-.5,4]);b=.5
print('bound (1) for b=1/2 (points not in one admissible ball): %.6f'%(b*(z[0]-z[1])*(y[0]-y[1])+z[2]*y[2]))
