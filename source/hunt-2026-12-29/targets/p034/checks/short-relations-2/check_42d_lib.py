import subprocess, numpy as np, itertools, math
rng=np.random.default_rng(7)
def dp(lo,hi,LM,q):
    r=subprocess.run(['./relcount',str(lo),str(hi),str(LM)],input=' '.join(repr(float(x)) for x in q),capture_output=True,text=True,check=True).stdout
    return {(int(a),int(b)):float(c) for a,b,c in (l.split() for l in r.splitlines())}
