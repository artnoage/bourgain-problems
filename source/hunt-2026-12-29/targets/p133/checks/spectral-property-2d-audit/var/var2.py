"""Variations of verify_sp2_second.py (precision F, degrees, grid, end point) by textual substitution into a copy."""
import sys, io, contextlib, time, types
src = open('../run0/verify_sp2_second.py').read()
def variant(**ch):
    s = src
    rep = {'F = 320': f"F = {ch.get('F',320)}", 'K = 80 ': f"K = {ch.get('K',80)} ", 'KL = 48 ': f"KL = {ch.get('KL',48)} ", 'KG = 64 ': f"KG = {ch.get('KG',64)} ",
           'GRID = ((2, 4), (10**9, 3))': f"GRID = {ch.get('GRID','((2, 4), (10**9, 3))')}", 'R = 24\n': f"R = {ch.get('R',24)}\n"}
    for a,b in rep.items():
        assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
    m = types.ModuleType('second'); out=io.StringIO(); t=time.time()
    exec(compile(s,'second','exec'), m.__dict__)
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            st = m.main()
    except ArithmeticError as e: st='stopped: %s'%e
    print('###', ch, 'status', st, f'{time.time()-t:.1f}s')
    for l in out.getvalue().splitlines():
        if '[' in l or 'PASS' in l or 'FAIL' in l: print('   ', l[:230])
    sys.stdout.flush()
variant()
variant(F=500, K=100, KL=60, KG=80, GRID='((2, 5), (10**9, 4))')
variant(F=400, K=90, KL=56, KG=70, R=28)
variant(F=260, K=70, KL=44, KG=60, GRID='((3, 4), (10**9, 3))', R=20)
