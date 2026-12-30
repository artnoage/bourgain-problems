import re
s=open('t4_nls_energy.py').read(); s=s[:s.index("cases=[")]
exec(s)
import sys
c=[(1.5,4,3.0,0.5),(1.2,8,1.0,0.5),(6.0,7,0.6,0.3)][int(sys.argv[1])]
run(*c,T=0.08,dt=1e-4,every=40); run(*c,T=0.08,dt=5e-5,every=80); run(*c,T=0.08,dt=2.5e-5,every=160)
