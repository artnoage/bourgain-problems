"""Variations of verify_unique.py: precision, degree, step, first interval length, end point."""
import sys, io, contextlib, time, types
sys.path.insert(0,'../run0')
src = open('../run0/verify_unique.py').read()
import verify_sp2
def variant(prec=100, N=26, hdiv=4, start=160, send=4):
    s=src
    rep={'ctx.prec = 100':f'ctx.prec = {prec}','N = 26':f'N = {N}','h = min(vr/4, S_END-r)':f'h = min(vr/{hdiv}, S_END-r)','START = fmpq(1, 160)':f'START = fmpq(1, {start})','S_END = fmpq(4)':f'S_END = fmpq({send})'}
    for a,b in rep.items():
        assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
    verify_sp2.CHECKS.clear(); verify_sp2.FAILED.clear()
    m=types.ModuleType('u'); out=io.StringIO(); t=time.time()
    exec(compile(s,'u','exec'),m.__dict__)
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()): st=m.main()
    except ArithmeticError as e: st='stopped: %s'%e
    print('###',dict(prec=prec,N=N,hdiv=hdiv,start=start,send=send),'status',st,f'{time.time()-t:.1f}s')
    for l in out.getvalue().splitlines()[1:]: print('   ',l[:200])
    sys.stdout.flush()
variant(prec=200, N=40, hdiv=8, start=320)
variant(prec=64, N=20, hdiv=4, start=200)
