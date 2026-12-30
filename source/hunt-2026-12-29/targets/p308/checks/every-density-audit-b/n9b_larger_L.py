"""n9_end_to_end.py for other values of L and P/sigma (command line: L P1 P2 P3).  Two changes against n9: (1) L and the list of the periods; (2) where the computed Im X is <= 0
(round-off, exteriors with very small losses) the boundary value from above is used instead of mu := 0.  Everything else is executed from the source of n9."""
import sys
L_ = int(sys.argv[1]); PS = tuple(int(x) for x in sys.argv[2:])
src = open('n9_end_to_end.py').read()
def sub(a, b):
    global src
    assert src.count(a) >= 1, a
    src = src.replace(a, b)
sub("L, k, nu, a, u = 12, 3, 0.8, -0.2, -0.4", "L, k, nu, a, u = %d, 3, 0.8, -0.2, -0.4" % L_)
sub("X = xi_c / f.sig; gs", "xi_c = xi_c.real + 1j * np.maximum(xi_c.imag, 1e-9 * f.sig); X = xi_c / f.sig; gs")
sub("for ps in (3, 12, 50)", "for ps in %r" % (PS,))
sub("Pool(5)", "Pool(8)")
exec(compile(src, 'n9_modified', 'exec'))
