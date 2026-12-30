"""P7b (illustration, NOT proof): size dependence of the largest participation numbers."""
import numpy as np, importlib.util, sys
def one(N,l1,l2,th1,th2,w,uname,u):
    sys.argv=['p7',str(N)]
    sp=importlib.util.spec_from_file_location('p7','p7_diag.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    return m.run(l1,l2,th1,th2,m.W[w],uname,u)
for (l1,l2) in ((1.5,1.5),(1.5,2.0)):
    for wn in ('golden','w2'):
        for (a,b,name) in ((0.137,0.411,'generic'),(0.137,0.637,'th2=th1+1/2')):
            for un,u in (('diag',0.05),('fib',0.05)):
                for N in (14,20,28):
                    o=one(N,l1,l2,a,b,wn,un,u)
                    print("lam=(%.1f,%.1f) %-6s %-12s U=%-5s u=%.2f N=%2d |"%(l1,l2,wn,name,un,u,N)," | ".join("%4d %6.1f %5.1f"%t for t in o),flush=True)
