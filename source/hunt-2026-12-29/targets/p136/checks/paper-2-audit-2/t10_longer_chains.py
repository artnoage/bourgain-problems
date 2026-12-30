"""Toy chain of t7_toychain.py for longer chains (m=4..7, N=8..64 corners) with sqrt(mu)*2^m fixed:
   does the deviation at the corners stay bounded when the number of corners grows?  EVIDENCE ONLY."""
from t7_toychain import run
for R in (10.0,5.0):
    for m in (4,5,6,7):
        mu=(R/2**m)**2
        r,X,q,ys=run(m,mu)
        print('sqrt(mu)2^m=%.1f m=%d N=%d mu=%.5f pts=%d conv=%s |g|=%.1e max|y(xi_i)|=%.4f z monotone %s J38: %.3f -> %.3f (%.0fs)'%(
            R,m,r['N'],mu,r['pts'],r['ok'],r['g'],r['maxy'],r['mono'],r['J38'][0],r['J38'][1],r['t']),flush=True)
