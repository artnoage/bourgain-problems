# same as blocks2d.py, only the orthogonal direction, fewer points across the thickness, larger w
import numpy as np, math, functools
print = functools.partial(print, flush=True)
src=open('blocks2d.py').read().split("n = 40")[0].replace("N = int(2 ** w * 4 * os); M = 2 * os","N = int(2 ** w * 6); M = 2")
exec(src)
n=60
for lag in [0,1,2,3]:
    i=20; v=[block(n,i,w,2.**-(i-lag),np.inf,math.pi/2,0.) for w in range(1,10)]
    print('C1 radius 2^%d a, C2 line, w=1..9:'%lag,[round(x,4) for x in v],'slopes',[round(math.log2(v[k]/v[k+1]),3) for k in range(len(v)-1)])
for lag in [0,2]:
    i=20; v=[block(n,i,w,np.inf,2.**-(n-i-w)*2**lag,math.pi/2,0.) for w in range(1,10)]
    print('C1 line, C2 radius 2^%d b\', w=1..9:'%lag,[round(x,4) for x in v],'slopes',[round(math.log2(v[k]/v[k+1]),3) for k in range(len(v)-1)])
