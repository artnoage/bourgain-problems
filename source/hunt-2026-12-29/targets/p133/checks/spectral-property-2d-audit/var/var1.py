"""Variations of verify_sp2.py: other precision, step size, degree, end of the grid.  Nothing in the original file is changed; the
function sweep is re-created from its source with the step factors replaced."""
import sys, io, contextlib, inspect, time
sys.path.insert(0, '../run0')
from flint import fmpq, ctx, arb
import verify_sp2 as v

def variant(prec, hdiv, hdiv0, N, N0, R, delta=(fmpq(1,20),), gprec=400, gN=100, ghdiv=8):
    src = inspect.getsource(v.sweep)
    old = "h = vr/2 if r == 0 else min(vr/8, r.p//r.q+1-r)"
    assert src.count(old) == 1
    src = src.replace(old, f"h = vr/{hdiv0} if r == 0 else min(vr/{hdiv}, r.p//r.q+1-r)")
    ns = v.__dict__
    save = {k: ns[k] for k in ('sweep','R','DELTAS','integrate_Q','ground_state','main')}
    exec(src, ns)
    f = ns['sweep']
    ns['sweep'] = lambda beta, d, p: f(beta, d, p, N=N, N_first=N0)
    ns['R'] = fmpq(R)
    ns['DELTAS'] = delta
    s2 = inspect.getsource(v.integrate_Q).replace("h = vr/8", f"h = vr/{ghdiv}")
    exec(s2, ns)
    s3 = inspect.getsource(v.ground_state).replace("ctx.prec = 400", f"ctx.prec = {gprec}").replace("72, 100", f"72, {gN}")
    exec(s3, ns)
    s4 = inspect.getsource(v.main).replace("ctx.prec = 300", f"ctx.prec = {prec}")
    exec(s4, ns)
    v.CHECKS.clear(); v.FAILED.clear()
    t = time.time()
    out = io.StringIO()
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            st = ns['main']()
    except ArithmeticError as e:
        st = 'stopped: %s' % e
    for k, x in save.items(): ns[k] = x
    lines = [l for l in out.getvalue().splitlines() if '(phi,f)' in l or 'exactly' in l or 'lim' in l or 'W(oo)' in l or 'PASS' in l or 'FAIL' in l or 'Q > 0' in l]
    print(f"### prec={prec} h=vr/{hdiv} (first vr/{hdiv0}) N={N},{N0} R={R}; ground state prec={gprec} N={gN} h=vr/{ghdiv}: status {st}, {time.time()-t:.1f}s", flush=True)
    for l in lines: print('   ', l[:200])

variant(300, 8, 2, 56, 170, 24)
variant(500, 16, 4, 60, 120, 24, gprec=700, gN=120, ghdiv=16)
variant(200, 4, 2, 90, 170, 24, gprec=350, gN=150, ghdiv=4)
variant(400, 12, 3, 80, 150, 32)
variant(300, 8, 2, 56, 170, 16)
variant(300, 8, 2, 40, 120, 20)
