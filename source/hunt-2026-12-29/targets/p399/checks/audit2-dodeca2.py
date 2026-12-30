# comparison of the norm for X=Lambda(h) with the norm for the full squares, same cut-off
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from dodeca import *
side=.55*D
for q in [12,25,50,75,100,140]:
    h=D/q/2; orb=orbit(h*.8); x,n1=X_cells(P,side,h,orb); y,n2=X_cells(Q,side,h,orb)
    n=int(side/h); g=(np.arange(n)-n/2+.5)*h; sq=(g[None,:]+1j*g[:,None]).ravel()
    s=norm_op(x,y,h); f=norm_op(P+sq,Q+sq,h)
    print('D/h=%d  X: %.4f (cells %.3f of square)  full squares: %.4f  ratio %.4f'%(2*q,s,len(x)/n1,f,s/f)); sys.stdout.flush()
